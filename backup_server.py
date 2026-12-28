import os, time, glob, hmac
from flask import Flask, request, abort

app = Flask(__name__)
TOKEN = os.environ["BACKUP_TOKEN"]
os.makedirs("store", exist_ok=True)

@app.route("/backup", methods=["GET", "PUT"])
def backup():
    if not hmac.compare_digest(request.headers.get("X-Token", "").encode(), TOKEN.encode()):
        abort(403)
    if request.method == "PUT":
        with open(f"store/{time.time_ns()}.json", "wb") as f:
            f.write(request.get_data())
        for old in sorted(glob.glob("store/*.json"))[:-30]:
            os.remove(old)
        return "ok"
    files = sorted(glob.glob("store/*.json"))
    if not files:
        abort(404)
    with open(files[-1], "rb") as f:
        return f.read()

app.run(host="0.0.0.0", port=9091)
