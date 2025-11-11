from flask import Blueprint, render_template, request, flash
from models import db, Usuario


usuarios_bp = Blueprint('usuarios_bp', __name__)
@usuarios_bp.route('/usuarios/novo')
def novo():
    return render_template('cadastro_user.html', usuario=None)

@usuarios_bp.route('/usuarios/salvar', methods=['POST'])
def salvar():
    nome = request.form['nome']
    email = request.form['email']

    usuario = Usuario()
    usuario.nome = nome
    usuario.email = email

    db.session.add(usuario)
    db.session.commit()
    flash("Cliente cadastrado com sucesso!", "success")
    return render_template('index.html')