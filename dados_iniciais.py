"""Dados usados para preencher o banco na primeira execução (os álbuns do site original)."""
from models import Album, Artista, Avaliacao, db

ALBUNS = [
    {
        'titulo': 'Brand New Eyes', 'artista': 'Paramore', 'ano': 2009, 'capa': 'brand-new-eyes.jpg',
        'resenha': 'Pop punk intenso, com refrões fortes e a voz de Hayley Williams em ótima fase.',
        'avaliacoes': [('Ana', 5, 'Melhor álbum da banda.'), ('Bruno', 5, 'Ignorance é perfeita.')],
    },
    {
        'titulo': 'Flying Beagle', 'artista': 'Himiko Kikuchi', 'ano': 1987, 'capa': 'flying-beagle.jpg',
        'resenha': 'Jazz fusion japonês com teclados brilhantes e grooves leves. Ótimo para ouvir na estrada.',
        'avaliacoes': [('Carla', 5, 'Leve e muito bem tocado.'), ('Diego', 5, 'Descoberta do ano.'),
                       ('Eva', 4, 'Gostei bastante.')],
    },
    {
        'titulo': 'Vulgar Display of Power', 'artista': 'Pantera', 'ano': 1992, 'capa': 'vulgar-display-of-power.jpg',
        'resenha': 'Riffs pesados e bateria precisa. Groove metal agressivo e direto, sem um minuto de folga.',
        'avaliacoes': [('Fábio', 5, 'Clássico absoluto.'), ('Gabi', 4, 'Pesado na medida.')],
    },
    {
        'titulo': 'Midnight Sun', 'artista': 'Zara Larsson', 'ano': 2025, 'capa': 'midnight-sun.png',
        'resenha': 'Pop solar e dançante, com batidas eletrônicas e refrões leves. Clima de verão do começo ao fim.',
        'avaliacoes': [('Helena', 5, 'Não paro de ouvir.'), ('Igor', 4, 'Muito divertido.'),
                       ('Júlia', 4, 'Bom para dançar.')],
    },
    {
        'titulo': 'KPop Demon Hunters (Soundtrack from the Netflix Film)', 'artista': 'Vários artistas',
        'ano': 2025, 'capa': 'kpop-demon-hunters.jpg',
        'resenha': 'Pop coreano com refrões grudentos e produção brilhante. Funciona até para quem não viu o filme.',
        'avaliacoes': [('Karen', 4, 'Golden é viciante.'), ('Leo', 4, 'Melhor que o esperado.')],
    },
    {
        'titulo': 'Mala Mía', 'artista': 'Fuerza Regida e Grupo Frontera', 'ano': 2024, 'capa': 'mala-mia.jpg',
        'resenha': 'Um EP curto e cheio de energia, com o regional mexicano em versão moderna.',
        'avaliacoes': [('Marcos', 4, 'Curto, mas bom.'), ('Nina', 4, 'Muito animado.'),
                       ('Otávio', 3, 'Queria mais faixas.')],
    },
]


def popular_banco(logger):
    """Cadastra os álbuns iniciais se o banco estiver vazio."""
    if db.session.scalar(db.select(db.func.count(Album.id))):
        logger.debug('Banco já possui álbuns; dados iniciais não foram inseridos.')
        return

    for dados in ALBUNS:
        artista = Artista(nome=dados['artista'])
        album = Album(titulo=dados['titulo'], ano=dados['ano'], resenha=dados['resenha'],
                      capa=dados['capa'], artista=artista)
        for nome, nota, comentario in dados['avaliacoes']:
            album.avaliacoes.append(Avaliacao(nome=nome, nota=nota, comentario=comentario))
        db.session.add(album)

    db.session.commit()
    logger.info('Banco populado com %d álbuns iniciais.', len(ALBUNS))
