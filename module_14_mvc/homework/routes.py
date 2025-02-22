from flask import Flask, render_template, request, redirect, url_for, Response
from typing import List

from models import (init_db, get_all_books, DATA,
                    add_new_book_to_db, books_count, find_books_with_author,
                    get_book_with_id, add_popularity_point)
from forms import NewBookForm, AuthorFind
from module_14_mvc.homework.models import check_book_popularity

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
        count=books_count(),
        text='Total books in library'
    )

@app.route('/books/author', methods=['GET', 'POST'])
def get_books_with_author() -> Response | str:
    form = AuthorFind()

    if form.validate_on_submit():

        author = form.name.data

        return redirect(url_for('show_books', author=author))
    return render_template('find_author_books.html',form=form)


@app.route('/books/author/results')
def show_books():
    author = request.args.get('author')
    books = find_books_with_author(author)
    count = books_count()
    return render_template('index.html',
                           books=books,
                           count=count,
                           text='Total books in library')

@app.route('/books/form', methods=['GET', 'POST'])
def get_books_form() -> str:
    if request.method == 'POST':
        book_name, author, *_ = request.values.values()
        add_new_book_to_db((book_name, author))
    return render_template('add_book.html')

@app.route('/books/<book_id>')
def get_book_info_with_id(book_id):
    add_popularity_point(book_id)
    books = get_book_with_id(book_id)
    print(books)
    count = check_book_popularity(book_id)
    print(count)
    return render_template(
        'index.html',
        books=books,
        text='This book shows',
        count=count

    )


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
