from flask import Flask, render_template
from gmail_prioritizer import get_priority_emails

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/gmail")
def gmail():
    emails = get_priority_emails()
    return render_template("gmail.html", emails=emails)

if __name__ == "__main__":
    app.run(debug=True)