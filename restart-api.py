from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)
TOKEN = "xxxxxxxxxxxxx"

@app.route("/restart-myst", methods=["POST"])
def restart():
    if request.headers.get("X-Token") != TOKEN:
        return jsonify({"ok": False, "error": "unauthorized"}), 401
    r = subprocess.run(["sudo", "/usr/local/bin/restart-myst.sh"], capture_output=True, text=True)
    if r.returncode == 0:
        return jsonify({"ok": True})
    return jsonify({"ok": False, "error": r.stderr}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

