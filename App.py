from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <head>
        <title>Test Flask Web App</title>
      </head>
      <body>
        <h1>Welcome to your Python web app!</h1>
        <p>This is a one-page Flask app for testing.</p>
      </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
