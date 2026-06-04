from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/branches")
def branches():
    return render_template("branches.html")

@app.route("/trainings")
def trainings():
    return render_template("trainings.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)