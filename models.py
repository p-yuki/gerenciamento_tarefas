from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

#cria tabela clientes
class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)

#cria tabela tarefas
class Tarefa(db.Model):
    __tablename__= 'tarefas'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    setor = db.Column(db.String(255), nullable=False)
    desc = db.Column(db.Text, nullable=False)
    data_cadastro = db.Column(db.DateTime, default=db.func.current_timestamp())
    prioridade = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(255), nullable=False)