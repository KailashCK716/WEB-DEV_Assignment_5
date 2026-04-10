import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DATABASE = "blog.db"

# Create DB safely
def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL
            )
        ''')

# Home Page
@app.route('/')
def index():
    with sqlite3.connect(DATABASE) as conn:
        conn.row_factory = sqlite3.Row
        posts = conn.execute("SELECT * FROM posts").fetchall()
    return render_template("index.html", posts=posts)

# Create Post
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        with sqlite3.connect(DATABASE) as conn:
            conn.execute(
                "INSERT INTO posts (title, content) VALUES (?, ?)",
                (title, content)
            )

        return redirect('/')

    return render_template("create.html")

# Run app
if __name__ == "__main__":
    init_db()   # ✅ IMPORTANT
    app.run(debug=True)