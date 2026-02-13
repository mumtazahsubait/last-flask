from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SubmitField, RadioField, SelectField
from wtforms.validators import DataRequired

class ContactForm(FlaskForm):

    name = StringField("Candidate Name", 
                       validators=[DataRequired(message="Please enter your name.")])

    gender = RadioField('Gender',
                        choices=[('M', 'Male'), ('F', 'Female')])

    address = TextAreaField("Address")

    age = IntegerField("Age")

    language = SelectField('Programming Languages',
                           choices=[('java', 'Java'),
                                    ('py', 'Python')])

    submit = SubmitField("Submit")
