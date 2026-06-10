# Training only - do not deploy.
from flask import Flask, request
import logging

app = Flask(__name__)


@app.route("/search")
def search():
    # VULNERABLE (training): user input reflected into HTML -> reflected XSS.
    # CodeQL flags py/reflected-xss. Fix: escape output (e.g. markupsafe.escape).
    q = request.args.get("q", "")
    return "<h1>Results for " + q + "</h1>"


@app.route("/login", methods=["POST"])
def login():
    # VULNERABLE (training): logging a password in clear text.
    # CodeQL flags py/clear-text-logging-sensitive-data. Fix: never log secrets.
    password = request.form.get("password", "")
    logging.info("password=" + password)
    return "ok"


if __name__ == "__main__":
    app.run()
