from flask import Flask, render_template, request, redirect, url_for
from models import db, Usuario, Tarefa

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_123'

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40118@localhost/samalapidb'
db.init_app(app)

from usuarios import usuarios_bp
app.register_blueprint(usuarios_bp)

from tarefas import tarefas_bp
app.register_blueprint(tarefas_bp)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)