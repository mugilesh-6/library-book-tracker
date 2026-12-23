from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)
books = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        if title:
            books.append({"title": title, "author": author, "issued": False})
        return redirect("/")

    if books:
        rows = ""
        for i, book in enumerate(books):
            status = "Issued" if book["issued"] else "Available"
            btn_text = "Return" if book["issued"] else "Issue"
            author = escape(book["author"]) if book["author"] else "-"
            rows += f"""
            <tr>
              <td>{escape(book['title'])}</td>
              <td>{author}</td>
              <td>{status}</td>
              <td>
                <form method='post' action='/toggle/{i}' style='margin:0'>
                  <button type='submit'>{btn_text}</button>
                </form>
              </td>
            </tr>
            """
    else:
        rows = "<tr><td colspan='4'>No books added yet.</td></tr>"

    return f"""
    <html>
    <head><title>Library Book Tracker</title></head>
    <body style='font-family:Arial; margin:40px'>
      <h1>Library Book Tracker</h1>
      <form method='post'>
        <input name='title' placeholder='Book title' required>
        <input name='author' placeholder='Author name'>
        <button type='submit'>Add Book</button>
      </form>
      <h2>Book List</h2>
      <table border='1' cellpadding='8' cellspacing='0'>
        <tr><th>Title</th><th>Author</th><th>Status</th><th>Action</th></tr>
        {rows}
      </table>
    </body>
    </html>
    """


@app.route("/toggle/<int:index>", methods=["POST"])
def toggle(index):
    if 0 <= index < len(books):
        books[index]["issued"] = not books[index]["issued"]
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
