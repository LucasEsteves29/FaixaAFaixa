"""Models (tabelas do banco de dados) da aplicação Nota Musical."""
from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Artista(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), unique=True, nullable=False)

    albuns = db.relationship('Album', back_populates='artista')

    def __repr__(self):
        return f'<Artista {self.nome}>'


class Album(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    resenha = db.Column(db.String(300), nullable=False)
    capa = db.Column(db.String(200))  # nome do arquivo dentro de static/img (opcional)
    artista_id = db.Column(db.Integer, db.ForeignKey('artista.id'), nullable=False)

    artista = db.relationship('Artista', back_populates='albuns')
    avaliacoes = db.relationship(
        'Avaliacao',
        back_populates='album',
        cascade='all, delete-orphan',
        order_by='Avaliacao.criada_em.desc()',
    )

    @property
    def media(self):
        """Média das notas recebidas, ou None se o álbum ainda não foi avaliado."""
        if not self.avaliacoes:
            return None
        return sum(a.nota for a in self.avaliacoes) / len(self.avaliacoes)

    def __repr__(self):
        return f'<Album {self.titulo}>'


class Avaliacao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    nota = db.Column(db.Integer, nullable=False)
    comentario = db.Column(db.String(200), nullable=False)
    criada_em = db.Column(db.DateTime, nullable=False, default=datetime.now)
    album_id = db.Column(db.Integer, db.ForeignKey('album.id'), nullable=False)

    album = db.relationship('Album', back_populates='avaliacoes')

    def __repr__(self):
        return f'<Avaliacao {self.nota} para album {self.album_id}>'
