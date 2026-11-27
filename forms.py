"""Formulários (Flask-WTF) da aplicação Nota Musical."""
from datetime import date

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import IntegerField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange

NOTAS = [
    (0, 'Escolha uma nota...'),
    (5, '5 - Excelente'),
    (4, '4 - Muito bom'),
    (3, '3 - Bom'),
    (2, '2 - Regular'),
    (1, '1 - Ruim'),
]


class AvaliacaoForm(FlaskForm):
    nome = StringField('Seu nome', validators=[
        DataRequired('Informe seu nome.'),
        Length(min=2, max=80, message='O nome deve ter entre 2 e 80 letras.'),
    ])
    # As opções de álbum são preenchidas na rota, a partir do banco de dados.
    album = SelectField('Álbum', coerce=int, validators=[DataRequired('Escolha um álbum.')])
    nota = SelectField('Nota', coerce=int, choices=NOTAS, validators=[DataRequired('Escolha uma nota.')])
    comentario = TextAreaField('Comentário', validators=[
        DataRequired('Escreva um comentário.'),
        Length(max=200, message='Máximo de 200 caracteres.'),
    ])
    enviar = SubmitField('Enviar avaliação')


class AlbumForm(FlaskForm):
    titulo = StringField('Título', validators=[
        DataRequired('Informe o título do álbum.'),
        Length(max=150, message='Máximo de 150 caracteres.'),
    ])
    artista = StringField('Artista', validators=[
        DataRequired('Informe o artista.'),
        Length(max=120, message='Máximo de 120 caracteres.'),
    ])
    ano = IntegerField('Ano de lançamento', validators=[
        DataRequired('Informe um ano válido.'),
        NumberRange(min=1900, max=date.today().year, message='Informe um ano entre 1900 e o ano atual.'),
    ])
    resenha = TextAreaField('Resenha curta', validators=[
        DataRequired('Escreva uma resenha curta.'),
        Length(max=300, message='Máximo de 300 caracteres.'),
    ])
    capa = FileField('Capa (opcional)', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'webp'], 'Envie uma imagem JPG, PNG ou WEBP.'),
    ])
    enviar = SubmitField('Cadastrar álbum')
