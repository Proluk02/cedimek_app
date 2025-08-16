from flask import render_template, redirect, url_for, flash
from flask_login import login_required
from app import db
from app.admin import bp
from app.admin.forms import AddUserForm
from app.models import User, Role
from app.decorators import admin_required


@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    users = User.query.all()
    return render_template('admin/dashboard.html', title='Tableau de bord Admin', users=users)


@bp.route('/add_user', methods=['GET', 'POST'])
@login_required
@admin_required
def add_user():
    form = AddUserForm()
    # On peuple les choix du champ 'roles' avec les rôles de la DB
    form.roles.choices = [(r.id, r.name) for r in Role.query.order_by('name')]

    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)

        # On assigne les rôles sélectionnés
        for role_id in form.roles.data:
            role = Role.query.get(role_id)
            user.roles.append(role)

        db.session.add(user)
        db.session.commit()
        flash(f"L'utilisateur {user.username} a été créé avec succès !", 'success')
        return redirect(url_for('admin.dashboard'))

    return render_template('admin/add_user.html', title='Ajouter un utilisateur', form=form)