from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired


class NewBookForm(FlaskForm):
    name = StringField('BookName', validators=[DataRequired()])
    author = StringField('Author', validators=[DataRequired()])
    submit = SubmitField()