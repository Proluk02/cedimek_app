from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from app.auth import bp
from app.auth.forms import LoginForm
from app.models import User


@bp.route('/login', methods=['GET', 'POST'])
def login():
    # Si l'utilisateur est déjà connecté, on le redirige vers l'accueil
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = LoginForm()
    if form.validate_on_submit():
        # Chercher l'utilisateur dans la base de données
        user = User.query.filter_by(username=form.username.data).first()

        # Vérifier si l'utilisateur existe et si le mot de passe est correct
        if user is None or not user.check_password(form.password.data):
            flash("Nom d'utilisateur ou mot de passe invalide", 'danger')
            return redirect(url_for('auth.login'))

        # Si tout est bon, on connecte l'utilisateur
        login_user(user, remember=form.remember_me.data)
        flash('Vous êtes maintenant connecté !', 'success')
        return redirect(url_for('main.index'))

    return render_template('auth/login.html', title='Connexion', form=form)


@bp.route('/logout')
def logout():
    logout_user()
    flash('Vous avez été déconnecté.', 'info')
    return redirect(url_for('main.index'))