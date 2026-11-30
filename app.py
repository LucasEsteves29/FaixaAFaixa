"""Aplicação Flask do site Nota Musical: rotas, configuração e log."""
import logging
import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from dados_iniciais import popular_banco
from forms import AlbumForm, AvaliacaoForm
from models import Album, Artista, Avaliacao, db

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

load_dotenv(os.path.join(BASE_DIR, '.env'))  # lê as variáveis do arquivo .env

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'chave-de-desenvolvimento')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///nota_musical.db')
app.config['PASTA_CAPAS'] = os.path.join(BASE_DIR, 'static', 'img')
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # capas de até 2 MB


# ---------- Log ----------
os.makedirs(os.path.join(BASE_DIR, 'logs'), exist_ok=True)
arquivo_log = logging.FileHandler(os.path.join(BASE_DIR, 'logs', 'app.log'), encoding='utf-8')
arquivo_log.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s'))
app.logger.addHandler(arquivo_log)
app.logger.setLevel(os.getenv('LOG_LEVEL', 'DEBUG').upper())


# ---------- Banco de dados ----------
db.init_app(app)
with app.app_context():
    db.create_all()
    popular_banco(app.logger)


# ---------- Funções auxiliares ----------
def albuns_por_nota():
    """Todos os álbuns, do mais bem avaliado para o menos (sem avaliação vão para o fim)."""
    albuns = db.session.scalars(db.select(Album)).all()
    return sorted(albuns, key=lambda a: a.media or 0, reverse=True)


@app.template_filter('estrelas')
def estrelas(nota):
    cheias = int(nota + 0.5) if nota else 0
    return '★' * cheias + '☆' * (5 - cheias)


@app.template_filter('nota')
def formatar_nota(nota):
    return f'{nota:.1f}'.replace('.', ',') if nota else '–'


@app.before_request
def registrar_acesso():
    app.logger.debug('%s %s', request.method, request.path)


@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    app.logger.warning('Página não encontrada: %s', request.path)
    return render_template('404.html'), 404


# ---------- Rotas ----------
@app.route('/')
def index():
    ultimas = db.session.scalars(
        db.select(Avaliacao).order_by(Avaliacao.criada_em.desc()).limit(3)
    ).all()
    return render_template('index.html', destaques=albuns_por_nota()[:3], ultimas=ultimas)


@app.route('/albuns')
def albuns():
    lista = db.session.scalars(db.select(Album).order_by(Album.titulo)).all()
    return render_template('albuns.html', albuns=lista)


@app.route('/albuns/<int:album_id>')
def album(album_id):
    return render_template('album.html', album=db.get_or_404(Album, album_id))


@app.route('/albuns/novo', methods=['GET', 'POST'])
def novo_album():
    form = AlbumForm()

    if form.validate_on_submit():
        nome_artista = form.artista.data.strip()
        artista = db.session.scalar(db.select(Artista).filter_by(nome=nome_artista))
        if artista is None:
            artista = Artista(nome=nome_artista)
            app.logger.info('Novo artista cadastrado: %s', nome_artista)

        novo = Album(titulo=form.titulo.data.strip(), ano=form.ano.data,
                     resenha=form.resenha.data.strip(), artista=artista)
        db.session.add(novo)
        db.session.flush()  # gera o id do álbum, usado no nome do arquivo da capa

        if form.capa.data:
            extensao = os.path.splitext(form.capa.data.filename)[1].lower()
            novo.capa = f'album-{novo.id}{extensao}'
            form.capa.data.save(os.path.join(app.config['PASTA_CAPAS'], novo.capa))
            app.logger.debug('Capa salva em static/img/%s', novo.capa)

        db.session.commit()
        app.logger.info('Álbum cadastrado: %s (id %d)', novo.titulo, novo.id)
        flash(f'Álbum "{novo.titulo}" cadastrado com sucesso!', 'success')
        return redirect(url_for('album', album_id=novo.id))

    if form.errors:
        app.logger.warning('Erro de validação no cadastro de álbum: %s', form.errors)
    return render_template('novo_album.html', form=form)


@app.route('/ranking')
def ranking():
    return render_template('ranking.html', albuns=albuns_por_nota())


@app.route('/avaliar', methods=['GET', 'POST'])
def avaliar():
    form = AvaliacaoForm()
    lista = db.session.scalars(db.select(Album).order_by(Album.titulo)).all()
    form.album.choices = [(0, 'Escolha um álbum...')] + [(a.id, a.titulo) for a in lista]

    # Permite chegar já com o álbum escolhido: /avaliar?album=3
    if request.method == 'GET' and request.args.get('album', type=int):
        form.album.data = request.args.get('album', type=int)

    if form.validate_on_submit():
        avaliacao = Avaliacao(nome=form.nome.data.strip(), album_id=form.album.data,
                              nota=form.nota.data, comentario=form.comentario.data.strip())
        db.session.add(avaliacao)
        db.session.commit()
        app.logger.info('Nova avaliação: nota %d para o álbum %d, por %s',
                        avaliacao.nota, avaliacao.album_id, avaliacao.nome)
        flash(f'Avaliação enviada! Obrigado, {avaliacao.nome}.', 'success')
        return redirect(url_for('avaliar'))

    if form.errors:
        app.logger.warning('Erro de validação na avaliação: %s', form.errors)

    recentes = db.session.scalars(
        db.select(Avaliacao).order_by(Avaliacao.criada_em.desc()).limit(10)
    ).all()
    return render_template('avaliar.html', form=form, recentes=recentes)


if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG') == '1')
