import requests
from typing import Dict

from requests import Response


class SomeClientSession:
    BOOKS_URL = 'http://127.0.0.1:5000/api/books'
    AUTHORS_URL = 'http://127.0.0.1:5000/api/authors'
    TIMEOUT = 5

    def __init__(self):
        self._session = requests.Session()


    def get_all_books(self) -> Response:
        response = self._session.get(url=self.BOOKS_URL, timeout=self.TIMEOUT)
        return response.json()

    def get_book_by_id(self, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = self._session.get(url=book_url_with_id, timeout=self.TIMEOUT)
        return response.json()

    def delete_book_byid(self, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = self._session.delete(url=book_url_with_id, timeout=self.TIMEOUT)
        return response.content

    def update_book_by_id(self, data: Dict, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = self._session.put(url=book_url_with_id, json=data, timeout=self.TIMEOUT)
        return response.json()

    def add_new_book(self, data: Dict) -> Response:
        response = self._session.post(url=self.BOOKS_URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError('Wrong Params. Response message {}'.format(response.json()))

    def add_new_author(self, data: Dict) -> Response:
        response = self._session.post(url=self.AUTHORS_URL, json=data, timeout=self.TIMEOUT)
        return response.json()

    def get_author_by_id(self, id) -> Response:
        author_url_with_id = self.AUTHORS_URL + '/' + str(id)
        response = self._session.get(url=author_url_with_id, timeout=self.TIMEOUT)
        return response.json()

    def delete_author_by_id(self, id) -> Response:
        author_url_with_id = self.AUTHORS_URL + '/' + str(id)
        response = self._session.delete(url=author_url_with_id, timeout=self.TIMEOUT)
        return response.content


class SomeClient:
    BOOKS_URL = 'http://127.0.0.1:5000/api/books'
    AUTHORS_URL = 'http://127.0.0.1:5000/api/authors'
    TIMEOUT = 5

    def get_all_books(self) -> Response:
        response = requests.get(url=self.BOOKS_URL, timeout=self.TIMEOUT)
        return response.json()

    def get_book_by_id(self, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = requests.get(url=book_url_with_id, timeout=self.TIMEOUT)
        return response.json()

    def delete_book_byid(self, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = requests.delete(url=book_url_with_id, timeout=self.TIMEOUT)
        return response.content

    def update_book_by_id(self, data: Dict, book_id: int) -> Response:
        book_url_with_id = self.BOOKS_URL + '/' + str(book_id)
        response = requests.put(url=book_url_with_id, json=data, timeout=self.TIMEOUT)
        return response.json()

    def add_new_book(self, data: Dict) -> Response:
        response = requests.post(url=self.BOOKS_URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError('Wrong Params. Response message {}'.format(response.json()))

    def add_new_author(self, data: Dict) -> Response:
        response = requests.post(url=self.AUTHORS_URL, json=data, timeout=self.TIMEOUT)
        return response.json()

    def get_author_by_id(self, id) -> Response:
        author_url_with_id = self.AUTHORS_URL + '/' + str(id)
        response = requests.get(url=author_url_with_id, timeout=self.TIMEOUT)
        return response.json()

    def delete_author_by_id(self, id) -> Response:
        author_url_with_id = self.AUTHORS_URL + '/' + str(id)
        response = requests.delete(url=author_url_with_id, timeout=self.TIMEOUT)
        return response.content
