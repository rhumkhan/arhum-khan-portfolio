"""Muhammad Arhum Khan's personal portfolio, built with Flask."""

from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.route("/")
def home():
    """Render the portfolio homepage."""
    return render_template("index.html")


@app.route("/health")
def health():
    """Health endpoint used to verify the deployed application."""
    return jsonify(status="ok", application="muhammad-arhum-khan-portfolio")


if __name__ == "__main__":
    # Use Flask's development server locally; Azure uses the Gunicorn startup command.
    app.run(host="127.0.0.1", port=5000, debug=True)
