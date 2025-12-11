from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/api")
def api():
    f = open("data.json", "r")
    data = json.load(f)
    f.close()

    return jsonify(data)

app.run(debug=True)
