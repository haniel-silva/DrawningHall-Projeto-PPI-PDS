from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

app = Flask(__name__)

app.config.from_object('config')
app.secret_key = os.environ.get('SECRET_KEY', 'chavesecreta123')

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from models import Usuario, Desenho, Seguidor


def obter_dados_mural(erro=None, aba_ativa='login'):
    desenhos_db = Desenho.query.order_by(Desenho.id.desc()).all()
    usuarios_db = Usuario.query.all()
    fotos_autores = {u.nome: u.foto_perfil for u in usuarios_db}

    usuario_atual = session.get('usuario')
    foto_perfil = fotos_autores.get(usuario_atual) if usuario_atual else None

    lista_seguindo = []
    if usuario_atual:
        registros = Seguidor.query.filter_by(seguidor=usuario_atual).all()
        lista_seguindo = [r.seguido for r in registros]

    return render_template(
        'mural.html',
        desenhos=desenhos_db,
        fotos_autores=fotos_autores,
        usuario_atual=usuario_atual,
        foto_perfil=foto_perfil,
        seguindo=lista_seguindo,
        erro=erro,
        aba_ativa=aba_ativa
    )


@app.route("/")
def index():
    return obter_dados_mural()


@app.route("/mural")
def ver_mural():
    return obter_dados_mural()


@app.route("/seguir/<autor>", methods=["POST"])
def seguir_usuario(autor):
    usuario_atual = session.get('usuario')
    if not usuario_atual:
        return jsonify({'sucesso': False, 'erro': 'Faça login para seguir alguém.'}), 401

    if usuario_atual == autor:
        return jsonify({'sucesso': False, 'erro': 'Você não pode seguir a si mesmo.'}), 400

    relacao = Seguidor.query.filter_by(seguidor=usuario_atual, seguido=autor).first()

    if relacao:
        db.session.delete(relacao)
        db.session.commit()
        seguindo = False
    else:
        nova_relacao = Seguidor(seguidor=usuario_atual, seguido=autor)
        db.session.add(nova_relacao)
        db.session.commit()
        seguindo = True

    return jsonify({'sucesso': True, 'seguindo': seguindo})


@app.route("/login", methods=["POST"])
def login():
    acao = request.form.get('acao')
    nome = (request.form.get('usuario') or '').strip()
    senha = request.form.get('senha') or ''
    foto_base64 = request.form.get('foto_perfil') or None

    if acao == 'cadastrar':
        usuario_existente = Usuario.query.filter_by(nome=nome).first()
        if usuario_existente:
            return obter_dados_mural(
                erro="Este nome de usuário já está em uso!",
                aba_ativa='cadastro'
            )

        novo_usuario = Usuario(nome=nome, senha=senha, foto_perfil=foto_base64)
        db.session.add(novo_usuario)
        db.session.commit()

        session['usuario'] = nome
        return redirect(url_for('index'))

    elif acao == 'entrar':
        usuario = Usuario.query.filter_by(nome=nome, senha=senha).first()
        if usuario:
            session['usuario'] = nome
            return redirect(url_for('index'))

        return obter_dados_mural(
            erro="Usuário ou senha incorretos!",
            aba_ativa='login'
        )

    return redirect(url_for('index'))


@app.route("/atualizar-foto", methods=["POST"])
def atualizar_foto():
    if 'usuario' not in session:
        return redirect(url_for('index'))

    foto_base64 = request.form.get('foto_perfil')
    usuario = Usuario.query.filter_by(nome=session['usuario']).first()

    if usuario and foto_base64:
        usuario.foto_perfil = foto_base64
        db.session.commit()

    return redirect(url_for('index'))


@app.route("/logout")
def logout():
    session.pop('usuario', None)
    return redirect(url_for('index'))


@app.route("/setup")
def definicao():
    if 'usuario' not in session:
        return redirect(url_for('index'))
    return render_template('setup.html')


@app.route("/desenho", methods=["POST"])
def desenhar():
    if 'usuario' not in session:
        return redirect(url_for('index'))
    altura = request.form.get('altura-escolher', 600)
    largura = request.form.get('largura-escolher', 800)
    return render_template('desenho.html', altura=altura, largura=largura)


@app.route("/salvar-mural", methods=["POST"])
def salvar_mural():
    if 'usuario' not in session:
        return redirect(url_for('index'))

    dados_imagem = request.form.get('imagem_base64')
    titulo = request.form.get('titulo_desenho', 'Minha Arte')
    autor = session['usuario']

    if dados_imagem:
        novo_desenho = Desenho(titulo=titulo, autor=autor, imagem=dados_imagem)
        db.session.add(novo_desenho)
        db.session.commit()

    return redirect(url_for('ver_mural'))


@app.route("/excluir/<int:id_desenho>", methods=["POST"])
def excluir(id_desenho):
    if 'usuario' not in session:
        return redirect(url_for('index'))

    desenho = Desenho.query.get(id_desenho)

    if desenho and desenho.autor == session['usuario']:
        db.session.delete(desenho)
        db.session.commit()

    return redirect(url_for('ver_mural'))


if __name__ == "__main__":
    app.run(port=5000, debug=True)


@app.route("/logout")
def logout():
    session.pop('usuario', None)
    return redirect(url_for('index'))


@app.route("/setup")
def definicao():
    if 'usuario' not in session:
        return redirect(url_for('index'))
    return render_template('setup.html')


@app.route("/desenho", methods=["POST"])
def desenhar():
    if 'usuario' not in session:
        return redirect(url_for('index'))
    altura = request.form.get('altura-escolher', 600)
    largura = request.form.get('largura-escolher', 800)
    return render_template('desenho.html', altura=altura, largura=largura)


@app.route("/salvar-mural", methods=["POST"])
def salvar_mural():
    if 'usuario' not in session:
        return redirect(url_for('index'))

    dados_imagem = request.form.get('imagem_base64')
    titulo = request.form.get('titulo_desenho', 'Minha Arte')
    autor = session['usuario']

    if dados_imagem:
        novo_desenho = Desenho(titulo=titulo, autor=autor, imagem=dados_imagem)
        db.session.add(novo_desenho)
        db.session.commit()

    return redirect(url_for('ver_mural'))


@app.route("/excluir/<int:id_desenho>", methods=["POST"])
def excluir(id_desenho):
    if 'usuario' not in session:
        return redirect(url_for('index'))

    desenho = Desenho.query.get(id_desenho)

    if desenho and desenho.autor == session['usuario']:
        db.session.delete(desenho)
        db.session.commit()

    return redirect(url_for('ver_mural'))


if __name__ == "__main__":
    app.run(port=5000, debug=True)