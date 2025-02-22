from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import InputRequired


class NewBookForm(FlaskForm):
    name = StringField('BookName', validators=[InputRequired()])
    author = StringField('Author', validators=[InputRequired()])
    submit = SubmitField()

class AuthorFind(FlaskForm):
    name = StringField('AuthorName', validators=[InputRequired()])
    submit = SubmitField()
