from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["UPLOAD_FOLDER"] = "static/uploads"
app.config["SECRET_KEY"] = "2701"

db = SQLAlchemy(app)


class Memory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    filename = db.Column(db.String(200))


@app.route("/")
def index():
    memories = Memory.query.all()
    return render_template("index.html", memories=memories)


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        if request.form["pin"] == "2701":
            return render_template("admin.html")
        else:
            return "Wrong PIN"

    return render_template("login.html")


@app.route("/upload", methods=["POST"])
def upload():
    title = request.form["title"]
    file = request.files["image"]

    if file:
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        memory = Memory(title=title, filename=file.filename)
        db.session.add(memory)
        db.session.commit()

    return redirect(url_for("admin"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
