from flask import Flask, render_template, request, jsonify
from checklist import build_checklist

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/check", methods=["POST"])
def api_check():
    data = request.get_json(force=True)
    return jsonify(build_checklist(data))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
