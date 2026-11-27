const formulario = document.getElementById('form-avaliacao');

if (formulario) {
  formulario.addEventListener('submit', function (evento) {
    evento.preventDefault();

    if (!formulario.checkValidity()) {
      formulario.classList.add('was-validated');
      return;
    }

    const nome = document.getElementById('nome').value.trim();
    const album = document.getElementById('album').value;
    const nota = Number(document.getElementById('nota').value);
    const comentario = document.getElementById('comentario').value.trim();

    adicionarAvaliacao(nome, album, nota, comentario);
    mostrarMensagem('Avaliação enviada! Obrigado, ' + nome + '.');

    formulario.reset();
    formulario.classList.remove('was-validated');
  });
}

function adicionarAvaliacao(nome, album, nota, comentario) {
  const lista = document.getElementById('lista-avaliacoes');

  const aviso = document.getElementById('sem-avaliacoes');
  if (aviso) {
    aviso.remove();
  }

  const item = document.createElement('li');
  item.className = 'list-group-item';

  const titulo = document.createElement('strong');
  titulo.textContent = album + ' ' + estrelas(nota);

  const texto = document.createElement('p');
  texto.className = 'mb-0';
  texto.textContent = comentario + ' (' + nome + ')';

  item.append(titulo, texto);
  lista.prepend(item);
}

function estrelas(nota) {
  return '★'.repeat(nota) + '☆'.repeat(5 - nota);
}

function mostrarMensagem(texto) {
  const mensagem = document.getElementById('mensagem');
  mensagem.textContent = texto;
  mensagem.classList.remove('d-none');
}
