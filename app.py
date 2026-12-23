from flask import Flask, request, redirect, session
from markupsafe import escape

app = Flask(__name__)
app.secret_key = "library123"  # Needed for login session (change in real apps)

# Simple login details (for learning/demo)
USERNAME = "admin"
PASSWORD = "123"

books = []

# Simple shared CSS for both pages
STYLE = """
<style>
  body {
    font-family: Arial, sans-serif;
    background: #f4f6f8;
    margin: 0;
    padding: 40px 16px;
  }
  .card {
    max-width: 520px;
    margin: auto;
    background: white;
    padding: 24px;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  }
  h1, h2 {
    margin-top: 0;
    color: #222;
  }
  .top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    color: #555;
  }
  input {
    width: 100%;
    padding: 10px;
    margin-bottom: 10px;
    border: 1px solid #ccc;
    border-radius: 4px;
    box-sizing: border-box;
  }
  button {
    background: #2563eb;
    color: white;
    border: none;
    padding: 10px 16px;
    border-radius: 4px;
    cursor: pointer;
  }
  button:hover {
    background: #1d4ed8;
  }
  ul {
    list-style: none;
    padding: 0;
  }
  li {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px;
    margin-bottom: 8px;
    background: #f9fafb;
    border: 1px solid #e5e7eb;
    border-radius: 4px;
  }
  .available { color: green; font-weight: bold; }
  .issued { color: #d97706; font-weight: bold; }
  .action-btn {
    text-decoration: none;
    padding: 4px 10px;
    border-radius: 4px;
    background: #e5e7eb;
    color: #111;
    font-size: 14px;
  }
  .error { color: #dc2626; }
  .logout { color: #dc2626; text-decoration: none; }
  .hint { color: #666; font-size: 13px; margin-top: 12px; }
</style>
"""


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        user = request.form.get("username", "")
        pwd = request.form.get("password", "")
        if user == USERNAME and pwd == PASSWORD:
            session["user"] = user
            return redirect("/")
        error = "<p class='error'>Wrong username or password</p>"

    return f"""
    <html>
    <head><title>Login</title>{STYLE}</head>
    <body>
      <div class='card'>
        <h1>Library Login</h1>
        {error}
        <form method='post'>
          <input name='username' placeholder='Username' required>
          <input name='password' type='password' placeholder='Password' required>
          <button type='submit'>Login</button>
        </form>
        <p class='hint'>Demo login: admin / 123</p>
      </div>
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
        status_class = "issued" if book["issued"] else "available"
        action = "Return" if book["issued"] else "Issue"
        title = escape(book["title"])
        author = escape(book["author"]) if book["author"] else "Unknown"
        items += (
            f"<li>"
            f"<span><b>{title}</b> by {author} "
            f"<span class='{status_class}'>({status})</span></span>"
            f"<a class='action-btn' href='/toggle/{i}'>{action}</a>"
            f"</li>"
        )

    if not items:
        items = "<li>No books yet.</li>"

    return f"""
    <html>
    <head><title>Library Book Tracker</title>{STYLE}</head>
    <body>
      <div class='card'>
        <div class='top-bar'>
          <span>Welcome, {escape(session['user'])}</span>
          <a class='logout' href='/logout'>Logout</a>
        </div>
        <h1>Library Book Tracker</h1>

        <form method='post'>
          <input name='title' placeholder='Book title' required>
          <input name='author' placeholder='Author' required>
          <button type='submit'>Add Book</button>
        </form>

        <h2>Books</h2>
        <ul>{items}</ul>
      </div>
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
