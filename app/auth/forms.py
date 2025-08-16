from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired


class LoginForm(FlaskForm):
    """Formulaire de connexion des utilisateurs."""
    username = StringField("Nom d'utilisateur", validators=[DataRequired("Ce champ est obligatoire.")])
    password = PasswordField("Mot de passe", validators=[DataRequired("Ce champ est obligatoire.")])
    remember_me = BooleanField("Se souvenir de moi")
    submit = SubmitField("Connexion")
