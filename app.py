"""Fictional, local-only QA training application. Never use real customer data."""
import argparse, json, sqlite3
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from contextlib import closing

ROOT = Path(__file__).resolve().parent
def init_db(path):
    if Path(path).exists(): Path(path).unlink()
    with closing(sqlite3.connect(path)) as db:
        db.executescript("""
        CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
        age INTEGER NOT NULL, consent INTEGER NOT NULL);
        CREATE TABLE transfers(id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id),
        amount_cents INTEGER NOT NULL, reference TEXT NOT NULL UNIQUE, status TEXT NOT NULL);
        CREATE TABLE audit_log(id INTEGER PRIMARY KEY, transfer_id INTEGER NOT NULL REFERENCES transfers(id),
        action TEXT NOT NULL, actor TEXT NOT NULL);
        INSERT INTO customers VALUES(1,'Alex Example','alex@example.test',30,1);
        INSERT INTO transfers VALUES(1,1,12500,'DEMO-001','PENDING');
        INSERT INTO audit_log VALUES(1,1,'CREATED','system');
        """)
        db.commit()
def reject(message, status=400): return status, {"error": message}
def amount_valid(cents):
    return isinstance(cents, int) and not isinstance(cents, bool) and 1 <= cents <= 1000000
def rows(db, sql, args=()):
    return [dict(row) for row in db.execute(sql,args)]
def dispatch(db, method, route, data, training):
    if method == "GET":
        if route == "/api/customers":
            return 200, {"customers": rows(db, "SELECT id,name,age,consent FROM customers ORDER BY id")}
        if route == "/api/transfers":
            return 200, {"transfers": rows(db, "SELECT * FROM transfers ORDER BY id")}
        if route == "/api/audit":
            return 200, {"events": rows(db, "SELECT * FROM audit_log ORDER BY id")}
        return reject("Not found",404)
    if route == "/api/customers":
        name = str(data.get("name","")).strip()
        email = str(data.get("email","")).strip()
        age = data.get("age")
        if not name or len(name)>50: return reject("Name must be 1–50 characters")
        if not email or "@" not in email or not email.lower().endswith(".test"): return reject("Use a synthetic .test email")
        if not isinstance(age,int) or isinstance(age,bool) or not 18<=age<=120: return reject("Age must be 18–120")
        if data.get("consent") is not True: return reject("Consent required")
        # Training build deliberately compares case-sensitively; corrected build normalizes.
        lookup = "SELECT id FROM customers WHERE email=?" if training else "SELECT id FROM customers WHERE lower(email)=lower(?)"
        if db.execute(lookup,(email,)).fetchone(): return reject("Email already registered",409)
        cur = db.execute("INSERT INTO customers(name,email,age,consent) VALUES(?,?,?,1)",(name,email,age))
        db.commit()
        return 201, {"id":cur.lastrowid,"name":name}
    if route == "/api/transfers":
        cid, cents = data.get("customer_id"),data.get("amount_cents")
        ref = str(data.get("reference","")).strip()
        if not isinstance(cid,int) or not db.execute("SELECT id FROM customers WHERE id=?",(cid,)).fetchone(): return reject("Unknown customer")
        if not amount_valid(cents): return reject("Amount must be 1–1,000,000 cents")
        if not ref: return reject("Reference required")
        if db.execute("SELECT id FROM transfers WHERE reference=?",(ref,)).fetchone(): return reject("Duplicate reference",409)
        cur = db.execute("INSERT INTO transfers(customer_id,amount_cents,reference,status) VALUES(?,?,?,'PENDING')",(cid,cents,ref))
        tid=cur.lastrowid
        db.execute("INSERT INTO audit_log(transfer_id,action,actor) VALUES(?,'CREATED','system')",(tid,))
        db.commit()
        return 201, {"id":tid,"status":"PENDING"}
    if route == "/api/review":
        tid, role, decision = data.get("id"),data.get("role"),data.get("decision")
        # This is a simulated role selector, not an authentication implementation.
        if role != "reviewer": return reject("Reviewer role required",403)
        if decision not in ("APPROVED","REJECTED"): return reject("Invalid decision")
        record=db.execute("SELECT status FROM transfers WHERE id=?",(tid,)).fetchone()
        if not record: return reject("Unknown transfer",404)
        if record["status"] != "PENDING": return reject("Transfer already reviewed",409)
        db.execute("UPDATE transfers SET status=? WHERE id=?",(decision,tid))
        # Training defect: rejection audit event is omitted.
        if not (training and decision=="REJECTED"):
            db.execute("INSERT INTO audit_log(transfer_id,action,actor) VALUES(?,?,?)",(tid,decision,role))
        db.commit()
        return 200, {"id":tid,"status":decision}
    return reject("Not found",404)

def create_server(db_path, training=True, port=8000):
    db_path = str(db_path)
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def reply(self, status, content, content_type):
            self.send_response(status); self.send_header("Content-Type",content_type)
            self.send_header("Content-Length",str(len(content))); self.end_headers(); self.wfile.write(content)
        def handle_request(self,method):
            route = urlsplit(self.path).path
            if method=="GET" and route=="/":
                return self.reply(200,(ROOT/"index.html").read_bytes(),"text/html; charset=utf-8")
            data={}
            if method=="POST":
                try:
                    length=int(self.headers.get("Content-Length","0"))
                    if length>20000: raise ValueError()
                    data=json.loads(self.rfile.read(length))
                    if not isinstance(data,dict): raise ValueError()
                except (ValueError, TypeError):
                    return self.reply(400,b'{"error":"Invalid request"}',"application/json")
            with closing(sqlite3.connect(db_path)) as db:
                db.row_factory=sqlite3.Row
                db.execute("PRAGMA foreign_keys=ON")
                status,result=dispatch(db,method,route,data,training)
            self.reply(status,json.dumps(result).encode(),"application/json")
        def do_GET(self): self.handle_request("GET")
        def do_POST(self): self.handle_request("POST")
    return ThreadingHTTPServer(("127.0.0.1",port),Handler)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixed",action="store_true",help="Run corrected build for retesting")
    p.add_argument("--reset",action="store_true",help="Reset synthetic database; removes previous practice records")
    p.add_argument("--port",type=int,default=8000)
    args=p.parse_args()
    path=ROOT/"training.db"
    if args.reset or not path.exists(): init_db(path)
    server=create_server(path,not args.fixed,args.port)
    print(f"Open http://127.0.0.1:{args.port} | {'corrected' if args.fixed else 'training'} build",flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
