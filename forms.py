from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Optional

class CafeForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    location = StringField('Location', validators=[DataRequired()])
    seats = StringField('Seats', validators=[Optional()])
    has_wifi = BooleanField('Has Wi-Fi')
    has_coffee = BooleanField('Has Good Coffee')
    img_url = StringField('Image URL', validators=[Optional()])
    submit = SubmitField('Add Cafe')
