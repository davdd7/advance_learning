from flask import Flask, render_template
from typing import List

from models import init_db, get_all_books,get_book_with_author, get_books_count, DATA

app: Flask = Flask(__name__)


def _get_html_table_for_books(books: List[dict]) -> str:
    table = """
<table>
    <thead>
    <tr>
        <th>ID</td>
        <th>Title</td>
        <th>Author</td>
    </tr>
    </thead>
    <tbody>
        {books_rows}
    </tbody>
</table>
"""
    rows: str = ''
    for book in books:
        rows += '<tr><td>{id}</tb><td>{title}</tb><td>{author}</tb></tr>'.format(
            id=book['id'], title=book['title'], author=book['author'],
        )
    return table.format(books_rows=rows)


@app.route('/books')
def all_books() -> str:
    return render_template(
        'index.html',
        books=get_all_books(),
        number=get_books_count()
    )

@app.route('/books/<author_name>')
def find_author_book(author_name) -> str:

    return render_template(
        'index.html',
        books=get_book_with_author(author=author_name),
        number=get_books_count()
    )


@app.route('/books/form')
def get_books_form() -> str:
    return render_template('add_book.html')


if __name__ == '__main__':
    init_db(DATA)
    app.run(debug=True)
