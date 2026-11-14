/* Só do Ateliê de Ótica: o formulário de agendamento.
   Não existe servidor. O formulário monta uma mensagem e abre o WhatsApp de
   quem preencheu, com ela pronta — a pessoa confere e manda. Nada é guardado
   nem enviado a mais ninguém. Sem JavaScript o formulário nem aparece, e o
   botão de WhatsApp da página faz o mesmo caminho. */
(function () {
  'use strict';
  var form = document.getElementById('form-agendar');
  if (!form) return;

  function valor(nome) {
    var campo = form.elements[nome];
    return campo && campo.value ? String(campo.value).trim() : '';
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var nome = valor('nome');
    var erro = document.getElementById('ag-nome-erro');
    var entrada = document.getElementById('ag-nome');
    if (!nome) {
      erro.hidden = false;
      entrada.setAttribute('aria-invalid', 'true');
      entrada.setAttribute('aria-describedby', 'ag-nome-erro');
      entrada.focus();
      return;
    }
    erro.hidden = true;
    entrada.removeAttribute('aria-invalid');

    var linhas = [
      'Olá, Bruno! Meu nome é ' + nome + '.',
      'Vi o site do Ateliê e gostaria de marcar um horário para ' + valor('assunto') + '.'
    ];
    var dia = valor('dia');
    var periodo = valor('periodo');
    if (dia) linhas.push('Dia que fica bom: ' + dia + ', ' + periodo + '.');
    else linhas.push('Posso ' + periodo + '.');
    var obs = valor('obs');
    if (obs) linhas.push(obs);

    var numero = form.getAttribute('data-whatsapp');
    window.location.href = 'https://wa.me/' + numero + '?text=' + encodeURIComponent(linhas.join('\n'));
  });
})();
