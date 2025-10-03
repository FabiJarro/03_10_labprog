from flask import Flask, redirect, render_template, request, url_for
from models import UsuarioModel

app = Flask(__name__)

usuario_model = UsuarioModel()

@app.route('/usuarios')
def listar_usuarios():
    usuarios = usuario_model.get_todos()
    return render_template('usuarios.html', lista_de_usuarios = usuarios)

@app.route('/usuarios/novo', methods = ['POST'])
def adicionar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    usuario_model.salvar(nome, email)
    return redirect(url_for('listar_usuarios'))


@app.route('/login', methods = ['POST'])
def login():
    nome = request.form['nome']
    email = request.form['email']
    usuario_model.salvar(nome, email)
    return redirect(url_for('listar_usuarios'))


if __name__ == '__main__':
    app.run(debug = True)