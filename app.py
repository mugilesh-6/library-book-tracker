from flask import Flask, request, redirect, session
from markupsafe import escape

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
        error = "<p style='color:red'>Wrong username or password</p>"

    return f"""
    <html>
    <head><title>Login</title></head>
    <body style='font-family:Arial; margin:40px'>
      <h1>Library Login</h1>
      {error}
      <form method='post'>
        <p><input name='username' placeholder='Username' required></p>
        <p><input name='password' type='password' placeholder='Password' required></p>
        <button type='submit'>Login</button>
      </form>
      <p><small>Demo login: admin / 123</small></p>
    </body>
    </html>
    """


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


@app.route("/", methods=["GET", "POST"])
def home():
    # Send to login page if not logged in
    if "user" not in session:
        return redirect("/login")

    # Add a new book
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        if title:
            books.append({"title": title, "author": author, "issued": False})
        return redirect("/")

    # Build the book list
    items = ""
    for i, book in enumerate(books):
        status = "Issued" if book["issued"] else "Available"
        action = "Return" if book["issued"] else "Issue"
        title = escape(book["title"])
        author = escape(book["author"]) if book["author"] else "Unknown"
        items += f"<li>{title} by {author} - <b>{status}</b> [<a href='/toggle/{i}'>{action}</a>]</li>"

    if not items:
        items = "<li>No books yet.</li>"

    return f"""
    <html>
    <head><title>Library Book Tracker</title></head>
    <body style='font-family:Arial; margin:40px'>
      <h1>Library Book Tracker</h1>
      <p>Welcome, {escape(session['user'])} | <a href='/logout'>Logout</a></p>

      <form method='post'>
        <input name='title' placeholder='Book title' required>
        <input name='author' placeholder='Author' required>
        <button type='submit'>Add Book</button>
      </form>

      <h2>Books</h2>
      <ul>{items}</ul>
    </body>
    </html>
    """


@app.route("/toggle/<int:index>")
def toggle(index):
    if "user" not in session:
        return redirect("/login")
    if 0 <= index < len(books):
        books[index]["issued"] = not books[index]["issued"]
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
