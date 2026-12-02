from app import db
from datetime import datetime


class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    foto_perfil = db.Column(db.Text, nullable=True)


class Desenho(db.Model):
    __tablename__ = 'desenhos'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False, default='Minha Arte')
    autor = db.Column(db.String(80), nullable=False)
    imagem = db.Column(db.Text, nullable=False)


class Seguidor(db.Model):
    __tablename__ = 'seguidores'
    id = db.Column(db.Integer, primary_key=True)
    seguidor = db.Column(db.String(80), nullable=False)
    seguido = db.Column(db.String(80), nullable=False)


class Curtida(db.Model):
    __tablename__ = 'curtidas'
    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(80), nullable=False)
    desenho_id = db.Column(db.Integer, db.ForeignKey('desenhos.id', ondelete='CASCADE'), nullable=False)

    __table_args__ = (
        db.UniqueConstraint('usuario', 'desenho_id', name='uq_usuario_desenho_curtida'),
    )


class Comentario(db.Model):
    __tablename__ = 'comentarios'
    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(80), nullable=False)
    desenho_id = db.Column(db.Integer, db.ForeignKey('desenhos.id', ondelete='CASCADE'), nullable=False)
    texto = db.Column(db.String(300), nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)