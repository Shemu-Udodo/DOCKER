from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <head><title>Docker Cloning Practice</title></head>
      <body style="font-family: Arial; text-align: center; margin-top: 80px;">
        <h1>Hello from Docker!</h1>
        <p>This Python application was cloned from GitHub and run in a Docker container.</p>
      </body>
    </html>
    """

@app.route("/about")
def about():
    return "Docker Cloning Practice: GitHub + Git + Docker."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
