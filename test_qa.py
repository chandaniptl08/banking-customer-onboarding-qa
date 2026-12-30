"""Starter acceptance/functional, integration and regression checks. Add your own tests."""
import os, unittest, tempfile, threading, json, sqlite3
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from app import init_db, create_server, amount_valid

class BankTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.path=Path(self.temp.name)/"test.db"
        init_db(self.path)
        self.server=create_server(self.path,os.environ.get("QA_BUILD")!="fixed",0)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
        self.base=f"http://127.0.0.1:{self.server.server_port}/api/"
    def tearDown(self):
        self.server.shutdown(); self.thread.join(); self.server.server_close(); self.temp.cleanup()
    def request(self,route,body=None):
        req=Request(self.base+route,data=None if body is None else json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        try:
            with urlopen(req) as r: return r.status,json.load(r)
        except HTTPError as e:
            return e.code,json.load(e)
    def query(self,sql,args=()):
        with sqlite3.connect(self.path) as db: return db.execute(sql,args).fetchall()
    def customer(self,**updates):
        return dict(name="Taylor Demo",email="taylor@example.test",age=25,consent=True,**{}) | updates
    def transfer(self,**updates):
        return dict(customer_id=1,amount_cents=5000,reference="DEMO-002") | updates
    def test_onb_01_valid_customer(self):
        status,result=self.request("customers",self.customer())
        self.assertEqual(status,201)
        self.assertEqual(self.query("SELECT email FROM customers WHERE id=?",(result["id"],)),[("taylor@example.test",)])
    def test_onb_02_age_boundaries(self):
        for age,status in [(17,400),(18,201),(120,201),(121,400)]:
            with self.subTest(age=age): self.assertEqual(self.request("customers",self.customer(age=age,email=f"age{age}@example.test"))[0],status)
    def test_onb_03_missing_consent(self):
        self.assertEqual(self.request("customers",self.customer(consent=False))[0],400)
        self.assertEqual(self.query("SELECT COUNT(*) FROM customers"),[(1,)])
    def test_onb_04_duplicate_case(self):
        self.assertEqual(self.request("customers",self.customer(email="ALEX@example.test"))[0],409)
    def test_onb_05_missing_name(self):
        self.assertEqual(self.request("customers",self.customer(name="  "))[0],400)
    def test_onb_06_customer_view_omits_email(self):
        status,result=self.request("customers")
        self.assertEqual(status,200)
        self.assertNotIn("email",result["customers"][0])
    def test_tx_01_create_and_audit(self):
        status,result=self.request("transfers",self.transfer())
        self.assertEqual(status,201)
        tid=result["id"]
        self.assertEqual(self.query("SELECT customer_id,amount_cents,status FROM transfers WHERE id=?",(tid,)),[(1,5000,"PENDING")])
        self.assertEqual(self.query("SELECT action FROM audit_log WHERE transfer_id=?",(tid,)),[("CREATED",)])
    def test_tx_02_invalid_customer(self):
        self.assertEqual(self.request("transfers",self.transfer(customer_id=999))[0],400)
    def test_tx_03_amount_boundaries(self):
        for i,(amount,status) in enumerate([(0,400),(1,201),(1000000,201),(1000001,400)]):
            with self.subTest(amount=amount): self.assertEqual(self.request("transfers",self.transfer(amount_cents=amount,reference=f"BOUND-{i}"))[0],status)
    def test_tx_04_duplicate_reference(self):
        self.assertEqual(self.request("transfers",self.transfer(reference="DEMO-001"))[0],409)
    def test_tx_05_viewer_denied(self):
        self.assertEqual(self.request("review",dict(id=1,role="viewer",decision="APPROVED"))[0],403)
        self.assertEqual(self.query("SELECT status FROM transfers WHERE id=1"),[("PENDING",)])
    def test_tx_06_approval_audit(self):
        self.assertEqual(self.request("review",dict(id=1,role="reviewer",decision="APPROVED"))[0],200)
        self.assertEqual(self.query("SELECT action FROM audit_log WHERE transfer_id=1 ORDER BY id"),[("CREATED",),("APPROVED",)])
    def test_tx_07_rejection_audit(self):
        self.assertEqual(self.request("review",dict(id=1,role="reviewer",decision="REJECTED"))[0],200)
        self.assertEqual(self.query("SELECT action FROM audit_log WHERE transfer_id=1 ORDER BY id"),[("CREATED",),("REJECTED",)])
    def test_tx_08_double_review_denied(self):
        self.request("review",dict(id=1,role="reviewer",decision="APPROVED"))
        self.assertEqual(self.request("review",dict(id=1,role="reviewer",decision="REJECTED"))[0],409)

class UnitTests(unittest.TestCase):
    def test_amount_validator(self):
        for value, expected in [(0,False),(1,True),(1000000,True),(1000001,False),("1",False),(True,False)]:
            with self.subTest(value=value): self.assertEqual(amount_valid(value),expected)

if __name__=="__main__": unittest.main(verbosity=2)
