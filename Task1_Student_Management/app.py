
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Student Management System!"

@app.route("/about")
def about():
    return "This is my first CodSoft internship project."

if __name__ == "__main__":
    app.run(debug=True)

