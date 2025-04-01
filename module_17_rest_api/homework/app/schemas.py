from marshmallow import Schema, fields, validates, ValidationError, post_load

from models import get_book_by_title, Book, Author, valid_name



class AuthorSchema(Schema):
    id = fields.Int(dump_only=True)
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    middle_name = fields.Str(allow_none=True)

    @validates('last_name')
    def validate_data(self, last_name: str):
        if not valid_name(last_name):
            raise ValidationError(
                'Not valid surname.'
            )

    @validates('first_name')
    def validate_data(self, last_name: str):
        if not valid_name(last_name):
            raise ValidationError(
                'Not valid name.'
            )

    @post_load
    def create_author(self, data: dict, **kwargs) -> Author:
        return Author(**data)


class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    author = fields.Nested(AuthorSchema)

    @validates('title')
    def validate_title(self, title: str) -> None:
        if get_book_by_title(title) is not None:
            raise ValidationError(
                'Book with title "{title}" already exists, '
                'please use a different title.'.format(title=title)
            )

    @post_load
    def create_book(self, data: dict, **kwargs) -> Book:
        return Book(**data)

