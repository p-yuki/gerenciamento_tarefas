from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Tarefa

tarefas_bp = Blueprint('tarefas_bp', __name__)
@tarefas_bp.route('/tarefas')
def tarefas():
    return render_template('tarefas.html')

@tarefas_bp.route('/tarefas/novo')
def novo():
    return render_template('cadastro_tarefa.html')

@tarefas_bp.route('/tarefas/salvar', methods=['POST'])
def salvar():
    usuario = request.form['nome']
    desc = request.form['descricao']
    prioridade = request.form['prioridade']
    status = request.form['status']
    
    tarefa = Tarefa()
    
    tarefa.desc = desc
    tarefa.prioridade = prioridade
    tarefa.status = status

    db.session.add(tarefa)
    db.session.commit()
    return redirect(url_for('tarefas_bp.tarefas'))

@tarefas_bp.route('/tarefas/excluir/<int:id>')
def excluir(id):
    tarefas = Tarefa.query.get_or_404(id)
    
    db.session.delete(tarefas)
    db.session.commit()
    flash("Tarefa excluída com sucesso!", "success")
    return redirect(url_for('tarefas_bp.tarefas'))
