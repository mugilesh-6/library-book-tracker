from flask import Flask, request, redirect, session, render_template

app = Flask(__name__)
app.secret_key = "library123"  # Needed for login session (change in real apps)

# Simple login details (for learning/demo)
USERNAME = "admin"
PASSWORD = "123"

books = []


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        user = request.form.get("username", "")
        pwd = request.form.get("password", "")
        if user == USERNAME and pwd == PASSWORD:
            session["user"] = user
            return redirect("/")
        error = "Wrong username or password"

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


@app.route("/", methods=["GET", "POST"])
def home():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        if title:
            books.append({"title": title, "author": author, "issued": False})
        return redirect("/")

    return render_template("home.html", user=session["user"], books=books)


@app.route("/toggle/<int:index>")
def toggle(index):
    if "user" not in session:
        return redirect("/login")
    if 0 <= index < len(books):
        books[index]["issued"] = not books[index]["issued"]
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
