from flask import Flask

app = Flask(__name__)

VERSION = "1.0.0"


@app.route("/")
def index():
    return {
        "aplicacion": "Examen DevSecOps",
        "autor": "Ruben Soto Ramos",
        "version": VERSION
    }


@app.route("/health")
def health():
    return {"status": "ok"}, 200
