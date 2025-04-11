from flask import Flask, request
from flask_restx import Api, Resource, fields, abort
from marshmallow import ValidationError
from werkzeug.serving import WSGIRequestHandler

from models import (
    get_all_books,
    add_book,
    create_db,
    get_book_by_id,
    delete_book_by_id,
    update_book_by_id,
    add_author,
    get_author_by_id,
    delete_author_by_id,
    enable_foreign_key
)
from module_17_rest_api.homework.app.models import get_author_id_by_name

from schemas import BookSchema, AuthorSchema
import yaml
import json


app = Flask(__name__)
api = Api(app, doc='/docs')

author_model = api.model('Author', {
    'id': fields.String(readonly=True, description='UUID автора'),
    'first_name': fields.String(required=True, description='Author name'),
    'last_name': fields.String(required=True, description='Author surname'),
    'middle_name': fields.String(description='Author middle-name (optional)')
})

book_model = api.model('Book', {
    'id': fields.String(readonly=True, description='UUID book'),
    'title': fields.String(required=True, description='title of book'),
    'author': fields.Nested(author_model, required=True, description='author ID')
})

ns = api.namespace('api/books', description='Books operations')

authors_ns = api.namespace('api/authors', description='Authors operations')

api_ns = api.namespace('export_swagger', description='Export json and yml API documentation')


@ns.route('/')
class BookList(Resource):
    @ns.doc('books list')
    @ns.marshal_list_with(book_model)
    def get(self) -> tuple[list[dict], int]:
        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    @ns.doc('create book')
    @ns.expect(book_model)
    @ns.marshal_with(book_model, code=201)
    def post(self) -> tuple[dict, int]:
        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201


@ns.route('/<string:id>')
@ns.response(404, 'Book not found')
@ns.param('id', 'UUID of book')
class BookResource(Resource):
    @ns.doc('get book with id')
    @ns.marshal_with(book_model)
    def get(self, id):
        schema = BookSchema()
        book = get_book_by_id(id)
        if book:
            return schema.dump(book), 201
        else:
            abort(404, message='Book with id {} not found'.format(id))

    @ns.doc('delete book with id')
    @ns.marshal_with(book_model)
    def delete(self, id):
        if get_book_by_id(id):
            delete_book_by_id(id)
            return '', 204
        else:
            abort(404, message='Book not found with id {}'.format(id))

    @ns.doc('update book')
    @ns.marshal_with(book_model)
    def put(self, id):
        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book.id = id
        update_book_by_id(book)
        return schema.dump(book), 200


@authors_ns.route('/')
class AuthorsList(Resource):
    @authors_ns.doc('Create author')
    @authors_ns.expect(author_model)
    @authors_ns.response(201, 'Author created')
    @authors_ns.response(400, 'Not corrected')
    @authors_ns.response(400, 'Author with name is exists')
    def post(self):
        data = request.json
        schema = AuthorSchema()

        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400
        is_author_in_db = get_author_id_by_name(author)
        if is_author_in_db:
            return schema.dump(is_author_in_db), 400
        author = add_author(author)
        return schema.dump(author), 201


@authors_ns.route('/<string:id>')
class AuthorsResource(Resource):
    @authors_ns.doc('get author')
    @authors_ns.response(200, 'Founded')
    @authors_ns.response(404, 'Not founded')
    @authors_ns.param('id', 'Author UUID')
    def get(self, id):
        schema = AuthorSchema()
        author = get_author_by_id(id)
        if author:
            return schema.dump(author), 200
        else:
            abort(404, 'Not founded')

    @authors_ns.doc('delete author with books')
    @authors_ns.response(204, 'Deleted')
    @authors_ns.response(404, 'Not founded')
    @authors_ns.param('id', 'Author UUID')
    def delete(self, id):
        author = get_author_by_id(id)
        if author:
            delete_author_by_id(id)
            return '', 204
        else:
            abort(404, 'Author with id {} not founded'.format(id))


@api_ns.route('/')
class ExportSwagger(Resource):
    @api_ns.doc('Export documentation')
    def get(self):
        data = api.__schema__

        with open('swagger.json', 'w') as json_file:
            json.dump(data, json_file, indent=4)

        with open('swagger.yml', 'w') as yaml_file:
            yaml.dump(data, yaml_file, default_flow_style=False)

        return {'status': 'Documentation is loaded'}




if __name__ == '__main__':

    create_db()
    WSGIRequestHandler.protocol_version = "HTTP/1.1"
    app.run(debug=True)
