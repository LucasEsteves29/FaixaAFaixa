# Nota Musical

Aplicação web de avaliações de álbuns musicais, desenvolvida com **Flask** como trabalho acadêmico de Desenvolvimento Web. Ela é a versão dinâmica (com banco de dados) de um site estático feito antes pelo grupo no Trabalho 1, que continua na pasta `site_estatico/`.

- **Aplicação online:** https://lucasesteves29.pythonanywhere.com
- **Código:** https://github.com/LucasEsteves29/FaixaAFaixa

## Grupo

**Nome do grupo:** Faixa a Faixa

| Integrante | Tarefas na implementação |
|---|---|
| Lucas Esteves | Estrutura da aplicação Flask e rotas (`app.py`), configuração com `.env` e log |
| Caio Jose Carneiro | Models e banco de dados (`models.py`) e dados iniciais (`dados_iniciais.py`) |
| Miguel Duque | Formulários com Flask-WTF e regras de validação (`forms.py`) |
| Guilherme Boechat | Templates Jinja2 (`templates/`) e estilos (`static/css/style.css`) |
| Igor Barrozo | Conteúdo dos álbuns e capas (`static/img/`), testes manuais e `README.md` |

## Tecnologias

- **Flask**: framework web (rotas, sessões, mensagens flash)
- **Jinja2**: templates HTML com herança (`base.html`) e macros
- **Flask-WTF / WTForms**: formulários com validação no servidor, proteção CSRF e envio de arquivo
- **Flask-SQLAlchemy**: models e acesso ao banco de dados SQLite
- **python-dotenv**: lê as configurações do arquivo `.env`
- **logging** (biblioteca padrão do Python): log para debug em `logs/app.log`
- **Bootstrap 5** (via CDN): layout responsivo, já usado no site estático

## Requisitos atendidos

| Requisito | Onde está |
|---|---|
| 5 rotas, no mínimo | 6 rotas em `app.py`: `/`, `/albuns`, `/albuns/<id>`, `/albuns/novo`, `/ranking`, `/avaliar` (e mais uma página de erro 404) |
| 3 models, no mínimo | `Artista`, `Album` e `Avaliacao` em `models.py` |
| 2 forms, no mínimo | `AvaliacaoForm` e `AlbumForm` em `forms.py` |
| Persistência de dados | banco SQLite em `instance/nota_musical.db`, criado automaticamente |
| Log para debug | `logs/app.log` (acessos, cadastros, erros de validação, páginas não encontradas) |

## Organização da aplicação

```
FaixaAFaixa/
├── app.py              # cria a aplicação, configura o log e o banco, define as rotas
├── models.py           # models do SQLAlchemy: Artista, Album e Avaliacao
├── forms.py            # formulários do Flask-WTF: AvaliacaoForm e AlbumForm
├── dados_iniciais.py   # álbuns e avaliações inseridos no banco na primeira execução
├── requirements.txt    # dependências Python do projeto
├── .env.example        # modelo do arquivo de configuração .env
├── .gitignore          # arquivos que não vão para o GitHub (.env, banco, logs, .venv)
├── templates/          # páginas HTML (Jinja2)
│   ├── base.html       # layout comum: menu, mensagens flash e rodapé
│   ├── _macros.html    # trechos reaproveitados: card de álbum, capa, campo de formulário etc.
│   ├── index.html      # página inicial: destaques e últimas avaliações
│   ├── albuns.html     # lista de todos os álbuns
│   ├── album.html      # detalhes de um álbum e suas avaliações
│   ├── novo_album.html # formulário de cadastro de álbum
│   ├── ranking.html    # tabela com os álbuns ordenados pela nota média
│   ├── avaliar.html    # formulário de avaliação e avaliações recentes
│   └── 404.html        # página de erro "não encontrada"
├── static/
│   ├── css/style.css   # estilos próprios (banner, estrelas, capa vazia)
│   └── img/            # capas dos álbuns (as enviadas pelo site são salvas aqui)
├── site_estatico/      # versão original do site, só com HTML/CSS/JS
├── instance/           # criada ao rodar: contém o banco nota_musical.db
└── logs/               # criada ao rodar: contém o app.log
```

### Models (`models.py`)

- **Artista**: `id`, `nome` (único). Um artista tem vários álbuns.
- **Album**: `id`, `titulo`, `ano`, `resenha`, `capa` (nome do arquivo da imagem, opcional) e `artista_id`. Um álbum tem várias avaliações. A propriedade `media` calcula a nota média das avaliações.
- **Avaliacao**: `id`, `nome` de quem avaliou, `nota` (1 a 5), `comentario`, `criada_em` e `album_id`.

### Forms (`forms.py`)

- **AvaliacaoForm**: nome (2 a 80 letras), álbum (lista vinda do banco), nota (1 a 5) e comentário (até 200 caracteres).
- **AlbumForm**: título, artista, ano (de 1900 até o ano atual), resenha (até 300 caracteres) e capa (imagem JPG, PNG ou WEBP, opcional). Se o artista digitado ainda não existir, ele é cadastrado automaticamente.

### Rotas (`app.py`)

| Rota | Métodos | O que faz |
|---|---|---|
| `/` | GET | Página inicial com os 3 álbuns mais bem avaliados e as 3 últimas avaliações |
| `/albuns` | GET | Lista todos os álbuns em ordem alfabética |
| `/albuns/<id>` | GET | Mostra um álbum, sua nota média e todas as avaliações dele |
| `/albuns/novo` | GET, POST | Mostra e processa o formulário de cadastro de álbum |
| `/ranking` | GET | Tabela com os álbuns da maior para a menor nota média |
| `/avaliar` | GET, POST | Mostra e processa o formulário de avaliação. Aceita `?album=<id>` para já vir com o álbum escolhido |

### Configuração (`.env`)

| Variável | Para que serve | Padrão |
|---|---|---|
| `SECRET_KEY` | chave usada pelo Flask para sessões e proteção CSRF dos formulários | `chave-de-desenvolvimento` |
| `DATABASE_URL` | endereço do banco de dados | `sqlite:///nota_musical.db` |
| `LOG_LEVEL` | nível mínimo do log (`DEBUG`, `INFO`, `WARNING`...) | `DEBUG` |
| `FLASK_DEBUG` | `1` liga o modo debug (recarrega ao salvar arquivos) | desligado |

## Como executar

É preciso ter o **Python 3.10 ou mais novo** instalado. No terminal, dentro da pasta do projeto:

1. Crie e ative um ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   (No Linux/macOS: `source .venv/bin/activate`.)
2. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
3. Crie o arquivo `.env` a partir do modelo e troque o valor de `SECRET_KEY`:
   ```powershell
   copy .env.example .env
   ```
4. Rode a aplicação:
   ```powershell
   python app.py
   ```
5. Abra **http://127.0.0.1:5000** no navegador.

Na primeira execução, o banco é criado e preenchido com os 6 álbuns do site original. Para começar do zero, pare a aplicação e apague a pasta `instance/`.

### Publicação no PythonAnywhere

1. Em um console **Bash** do PythonAnywhere, baixe o código, crie o ambiente virtual e o `.env`:
   ```bash
   git clone https://github.com/LucasEsteves29/FaixaAFaixa.git
   cd FaixaAFaixa
   python3.13 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
   Depois, edite o `.env` (aba **Files**) e troque o valor de `SECRET_KEY`.
2. Na aba **Web**, clique em **Add a new web app** → **Manual configuration** → **Python 3.13**.
3. Ainda na aba **Web**, preencha:
   - **Source code:** `/home/LucasEsteves29/FaixaAFaixa`
   - **Virtualenv:** `/home/LucasEsteves29/FaixaAFaixa/.venv`
   - **Static files:** URL `/static/` → pasta `/home/LucasEsteves29/FaixaAFaixa/static`
4. Abra o **WSGI configuration file**, apague todo o conteúdo e deixe apenas:
   ```python
   import sys
   sys.path.insert(0, '/home/LucasEsteves29/FaixaAFaixa')
   from app import app as application
   ```
5. Clique em **Reload**. O site fica em `https://lucasesteves29.pythonanywhere.com` e o log em `/home/LucasEsteves29/FaixaAFaixa/logs/app.log`.

Para atualizar o site depois de um `git push`, rode `git pull` na pasta `FaixaAFaixa` pelo console e clique em **Reload** na aba Web.

## Guia do usuário

- **Início**: mostra os 3 álbuns com maior nota média e as avaliações mais recentes. O botão "Ver avaliações" leva à lista de álbuns.
- **Avaliações → Álbuns**: todos os álbuns cadastrados, com capa, artista, ano, estrelas, nota média e resenha. Clique em um card para abrir a página do álbum.
- **Página do álbum**: mostra a nota média, quantas avaliações o álbum recebeu e cada avaliação com nome e data. O botão "Avaliar este álbum" abre o formulário de avaliação já com o álbum escolhido.
- **Avaliações → Ranking**: tabela com todos os álbuns da maior para a menor nota média. A cor da nota indica a faixa: verde para 4,5 ou mais, azul para 3,5 ou mais e cinza para as demais.
- **Avaliações → Cadastrar álbum**: preencha título, artista, ano e uma resenha curta. A capa é opcional; sem ela, o álbum aparece com uma capa padrão. Depois de cadastrar, você é levado à página do novo álbum.
- **Avaliar**: escreva seu nome, escolha o álbum e a nota de 1 a 5 e deixe um comentário. A avaliação fica salva e passa a contar na nota média, no ranking e nos destaques.

Se algum campo for preenchido de forma errada, o formulário é mostrado de novo com a mensagem de erro embaixo do campo. Quando o envio dá certo, aparece uma mensagem verde no topo da página.

### Log

Cada acesso a uma página, cada cadastro, cada erro de validação e cada página não encontrada é registrado em `logs/app.log`, com data, hora e nível. Exemplo:

```
2026-11-27 14:17:40,022 [INFO] Nova avaliação: nota 5 para o álbum 6, por Teste
2026-11-27 14:17:40,092 [WARNING] Erro de validação no cadastro de álbum: {'titulo': ['Informe o título do álbum.']}
```
