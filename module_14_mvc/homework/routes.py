from flask import Flask, render_template, request, redirect, url_for
from typing import List

from werkzeug import Response

from models import init_db, get_all_books, DATA, add_new_book_to_db, books_count
from forms import NewBookForm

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
        count=books_count()
    )


@app.route('/books/form', methods=['GET', 'POST'])
def get_books_form() -> str:
    if request.method == 'POST':
        book_name, author, *_ = request.values.values()
        add_new_book_to_db((book_name, author))
    return render_template('add_book.html')


@app.route('/books/form_wtf', methods=['GET', 'POST'])
def get_books_form_wtf() -> Response | str:
    form = NewBookForm()

    if form.validate_on_submit():

        book_name = form.name.data
        author = form.author.data

        add_new_book_to_db((book_name, author))

        return redirect(url_for('get_books_form_wtf'))
    return render_template('add_book_wtf.html', form=form)


if __name__ == '__main__':
    init_db(DATA)
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
