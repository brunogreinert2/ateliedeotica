# ateliedeotica.com.br

O **canteiro** do Ateliê de Ótica: só conteúdo, dados e as peças desta casa.
A ferramenta que constrói mora fora, em `C:\Claude\atelie-gerador` — ler o
`CLAUDE.md` de lá antes de mexer em geração.

Decisões que mandam: `C:\Claude\negocio\PROPOSTA-site-atelie.md` (este site) e
`C:\Claude\negocio\PROPOSTA-duas-frentes.md` (a família).
Estado e próximo passo: `CONTINUAR_AQUI.md`.

Ferramentas do ecossistema: `C:\Claude\portico\ECOSSISTEMA.md`. Antes de
escrever script novo, ver ali qual ferramenta já faz a tarefa (seção 2.2).

## O negócio, como ele é

Ótica de bairro (Bom Jesus, Porto Alegre), loja aberta de segunda a sexta,
com hora marcada para quem quer. Bruno Greinert, técnico em óptica
(AOOB-104-RS). Nota 5,0 no Google. O que diferencia: polimento de lentes,
remoção de antirreflexo, restauração e consertos — recuperar antes de trocar.
Aqui o Bruno assina com o nome dele (não Διαφορεύς: é o negócio, não o
Pedra Angular).

## Irmão, não peça

Herda do Pedra Angular a identidade (Atkinson + Cardo, nove temas, A−/A+,
Barra Angular Φ · A− · A+ · Ξ, contraste medido). NÃO herda o registro de
doação: aqui tem botão de agendar na primeira tela.

## Como gerar

```
python ../atelie-gerador/gerar.py --sitio .
python ../atelie-gerador/gerar.py --sitio . --publicar   # falha se houver pendência
```

Preview: config `ateliedeotica` no `C:\Claude\.claude\launch.json`, porta 4187
(serve `site/`).

| Onde | O que é |
| --- | --- |
| `conteudo/*.md` | uma página por arquivo (front matter + Markdown) |
| `negocio.toml` | WhatsApp, endereço, horários, avaliações + a tabela `[marca]`. ÚNICA fonte; campo vazio = pendência |
| `pecas/prisma.html` | o A-prisma da capa, chamado por `{{prisma}}` |
| `pecas/marca.svg` | o mesmo desenho, pequeno, ao lado do nome no cabeçalho |
| `pecas/icone.svg` | o ícone da aba |
| `pecas/figura-lente.html` | a lente convergente (`{{figura_lente}}`) |
| `pecas/figura-lente-negativa.html` | a lente divergente, com foco virtual (`{{figura_lente_negativa}}`) |
| `pecas/figura-progressiva.html` | duas progressivas, corredor longo × curto (`{{figura_progressiva}}`). GERADA por `figuras/progressiva.py` — mudar lá e rodar `python figuras/progressiva.py pecas/figura-progressiva.html` |
| `pecas/formulario-agendar.html` | o formulário de `/agendar` (`{{formulario_agendar}}`) |
| `casca/local.css`, `casca/local.js` | CSS e JS só desta casa (prisma, lente, simulações; envio do formulário) |
| `imagens/antes-depois/` | pares `NN-antes.jpg` / `NN-depois.jpg`, 800×400 |
| `imagens/visao/` | simulações de astigmatismo e ceratocone (da fala da SAFIL) |
| `imagens/cartao.png` | o cartão que aparece em link colado no WhatsApp |
| `cartao/cartao.html` | a FONTE do cartão (não é publicada) |
| `site/` | DERIVADO, fora do git. Nasce no build a cada push |

A sintaxe de Markdown aceita, o contrato do `negocio.toml` e o front matter
estão documentados no `CLAUDE.md` da ferramenta — aqui não se duplica.

## O prisma

O símbolo é do Bruno: um **A** que é um prisma, com um raio de luz branca
entrando pela esquerda e o espectro saindo pela direita. O desenho novo
mantém a ideia e a geometria e limpa a execução. Traço e raio usam
`currentColor` (seguem o tema); as sete cores do espectro (com o anil) são fixas e são
**desenho, não sinal** — nenhuma informação do site depende delas. A
geometria é a mesma nos quatro lugares (capa, cabeçalho, ícone, cartão):
mudou num, muda nos quatro.

## O cartão de compartilhamento

```
"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --hide-scrollbars --allow-file-access-from-files --window-size=1200,630 --screenshot=imagens\cartao.png cartao\cartao.html
```

## Um par novo de antes e depois

Duas fotos da mesma lente, mesmo enquadramento, proporção 2:1 (800×400).
Salvar como `imagens/antes-depois/09-antes.jpg` e `09-depois.jpg` e
acrescentar um bloco `::: par` em `conteudo/polimento.md`, com texto
alternativo que descreva o que se vê.

## As figuras animadas

Toda figura com a classe `figura-lente` (ou `prisma`) anima quando entra na
tela e repete ao toque — o `local.js` cuida disso sozinho. Figura nova de
óptica: copiar uma das lentes, manter a classe `figura-lente`, pôr
`pathLength="1"` nos `.raio`. O que é real é traço cheio; o que é virtual
(prolongamento, foco virtual) é tracejado e vazado — o desenho não pode
dizer que a luz passa onde ela não passa.

## Regras que não se rediscutem

- `/armacoes/<slug>` é definitivo; loja futura não muda URL de produto.
- Nada comunica só por cor (protanomalia do Bruno). Nunca rosa/roxo como sinal.
- Texto todo no `<body>`; sem JS o site funciona inteiro (LEI 1/2).
- O que for exceção desta casa mora em `pecas/` ou `casca/local.*` —
  **nunca** vira um `if` dentro da ferramenta.
- As avaliações do Google aparecem como número e link, nunca copiadas: o
  texto é de quem escreveu. E não vão no `schema.org` (o Google não aceita
  nota de terceiros marcada pelo próprio negócio).
- Os textos são do Bruno: mudança de conteúdo passa por ele antes de ir ao ar.
