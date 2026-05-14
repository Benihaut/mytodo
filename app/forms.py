from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Optional

class TaskForm(FlaskForm):
    title = StringField('Titre', validators=[DataRequired(), Length(max=140)])
    description = TextAreaField('Description', validators=[Optional()])
    due_date = StringField("Date d'échéance (YYYY-MM-DD HH:MM)", validators=[Optional()])
    completed = BooleanField('Terminée')
    submit = SubmitField('Enregistrer')
