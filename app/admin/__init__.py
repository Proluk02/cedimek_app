# Contenu CORRECT et CORRIGÉ pour app/admin/__init__.py

from flask import Blueprint

# Le nom ici DOIT être 'admin' et non 'main'
bp = Blueprint('admin', __name__)

from app.admin import routes