from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Debug Info
print("Current Folder:", os.getcwd())
print("Templates Exists:", os.path.exists("templates"))
print("Index Exists:", os.path.exists("templates/index.html"))

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Add Book
@app.route("/add_book", methods=["GET", "POST"])
def add_book():

    if request.method == "POST":

        title = request.form["title"]
        author = request.form["author"]

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO books(title, author) VALUES(?, ?)",
            (title, author)
        )

        conn.commit()
        conn.close()

        return redirect("/books")

    return render_template("add_book.html")


# View Books
@app.route("/books")
def books():

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    conn.close()

    return render_template(
        "view_books.html",
        books=books
    )


# Issue Book
@app.route("/issue/<int:id>")
def issue_book(id):

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE books SET status='Issued' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return render_template("issue_book.html")


# Delete Book
@app.route("/delete/<int:id>")
def delete_book(id):

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/books")


if __name__ == "__main__":
    app.run(debug=True, port=5002)