# Continuar aqui

Atualizado em 2026-11-14 (sessão 3).

## Onde estamos

**No ar (versão antiga, de setembro):**
https://brunogreinert2.github.io/ateliedeotica/ — repo público
`brunogreinert2/ateliedeotica`, branch `master`, publicado por Actions a cada
push. `site/` não vai no git: nasce no build.

**No disco, commitado e AINDA NÃO PUBLICADO: a repaginação de 14/11.** Falta
só o ok do Bruno e um `git push` nos dois repositórios — primeiro o
`atelie-gerador`, depois este (o build daqui clona a ferramenta).

Este repositório é o canteiro; a ferramenta é `C:\Claude\atelie-gerador`.
Gerar: `python ../atelie-gerador/gerar.py --sitio .` · preview: porta 4187.

## O que a sessão 3 fez

O site de setembro foi escrito a partir da proposta, sem conhecer o negócio.
Em 14/11 o Bruno mostrou o perfil no Google, o Instagram, os panfletos e as
fotos, e o site foi refeito em cima do que a ótica realmente é:

- **É uma loja aberta**, não só hora marcada: segunda a sexta, 9h–11h45 e
  13h30–18h. Hora marcada virou a opção para quem quer horário só seu.
- **Os serviços que diferenciam** entraram: polimento de lentes, remoção de
  antirreflexo, restauração e consertos, baixa visão.
- **A prova** entrou: nota 5,0 em 129 avaliações no Google, 14 anos de
  ofício, técnico em óptica AOOB-104-RS.
- **O logotipo foi redesenhado** a partir do dele (o A em forma de prisma,
  com o raio branco entrando e o espectro saindo): `pecas/prisma.html` na
  capa, `pecas/marca.svg` no cabeçalho, `pecas/icone.svg` na aba e
  `imagens/cartao.png` para link colado no WhatsApp.
- **Capa em faixa escura** (o par texto/fundo do tema, invertido) e fecho
  igual no fim da página inicial.

Páginas (12): `/`, `/servicos`, `/polimento` (8 pares de antes e depois),
`/guia`, `/guia/astigmatismo`, `/guia/ceratocone` (com as simulações de visão
da fala da SAFIL), `/atendimento`, `/agendar` (formulário que monta a
mensagem e abre o WhatsApp — sem servidor), `/sobre`, `/contato`,
`/acessibilidade`, 404.

Verificado: desktop e celular (375 px, sem rolagem lateral), tema sépia e
azul-noite, formulário de ponta a ponta até o WhatsApp, os nove temas dentro
do contraste.

**Depois, no mesmo dia, a pedido do Bruno** — o sítio passou a se comportar
como o Pedra Angular na leitura: (1) a barra não engrossa com o A+ (nem o
cabeçalho, nem os painéis); (2) o painel de aparência ganhou as escolhas do
app-leitura — peso da letra, espaço entre letras, espaço entre linhas — além
de cores e fonte, com os mesmos valores; A−/A+ vai de 12 a 256 px. Medido em
celular com letra de 18, 36, 74 e 256 px: barra com 61 px sempre, e nenhuma
página rola de lado. Tudo isso mora na ferramenta (vale para o futuro sítio
de livros); ver "Três unidades" e "As escolhas de leitura" no CLAUDE.md dela.
É a base para as "leituras mais densas" que ele pretende publicar aqui.

**Achado que quase passou:** o app-leitura mudou o tema padrão em outubro (o
`:root` deixou de ser o sépia). A ferramenta lia o padrão pela posição e
teria publicado o site em preto e branco. Corrigido lá — ver "Os temas" no
`CLAUDE.md` do atelie-gerador.

**Sessão 4 (Opus, 14/11):** as duas barras de cima viraram uma só —
Φ · marca · menu · A− A+ Tema · Agendar · Ξ. Mudança na ferramenta
(`atelie-gerador`, commits c85eb7b e 13bc9a0 — o segundo deu à barra as
medidas do app-leitura e a deixou fixa com o A+); detalhes em "Uma barra só" no CLAUDE.md
de lá. Conferido em 320 a 1440 px. Painéis Φ e Ξ: a lista segue o A+ (commit 0fd2e07
na ferramenta). Os três `guia-*.md` novos (miopia, hipermetropia,
presbiopia) foram escritos pelo Bruno com o GPT; entraram na ordem (guia
4–8, o resto renumerado) e ganharam cartão no `/guia` (08dd39e). O texto
deles e o resumo dos cartões **ainda não foram revisados** — pendência
junto com os outros textos.

## Falta, com o Bruno

1. **Dar o ok para publicar** a repaginação (ele ainda não leu os textos).
2. **Revisar os textos — são dele.** Escrevi em primeira pessoa, a partir do
   que vi no Google, no Instagram e nos panfletos. O que eu NÃO sei e afirmei
   com cuidado:
   - `polimento.md`: as quatro perguntas (todo risco sai? e os tratamentos?
     polir ou trocar? posso mandar foto?). Conferir se é assim que ele
     responde no balcão. Não citei prazo nem preço.
   - `servicos.md` e `inicio.md`: "baixa visão" — só sei que consta no perfil
     do Google; o texto é genérico de propósito. E "adapto lentes novas na
     armação que você já tem" veio do perfil ("adaptação de lentes de grau em
     armação nova").
   - `sobre.md` / `atendimento.md`: troquei "não trabalho com marca" por
     "critério antes da marca", porque o panfleto mostra os fabricantes de
     lente (Zeiss, Varilux, Essilor…). Ele confirma o tom.
   - `atendimento.md`: as 7 etapas e a "análise geométrica" continuam
     descritas pelo que o nome sugere.
   - `guia-*.md`: conteúdo técnico conferido, mas a voz é dele. "Eu confiro
     o eixo de cada lente" é afirmação sobre a prática dele.
   - Horário de sábado: o Google diz fechado. Confirmar.
3. **Apontar o domínio no registro.br** (passo a passo abaixo).
4. **Pôr o site no perfil do Google** — o campo está vazio hoje, e é o ganho
   mais barato que existe. Só depois do domínio no ar.
5. **Fotos novas.** As oito de antes e depois são de 2018, 1080 px. Servem,
   mas fotos novas (lente contra a luz, fundo liso) valem ouro. A capa usa o
   prisma e dispensa foto.

## O domínio (registro.br)

O DNS do `ateliedeotica.com.br` está no registro.br (`a.auto.dns.br`) e não
tem nenhum registro ainda. No painel: domínio → DNS → Configurar zona DNS →
modo avançado → Nova entrada:

| Tipo | Nome | Dados |
| --- | --- | --- |
| A | (vazio) | 185.199.108.153 |
| A | (vazio) | 185.199.109.153 |
| A | (vazio) | 185.199.110.153 |
| A | (vazio) | 185.199.111.153 |
| CNAME | www | brunogreinert2.github.io |

Salvar. Quando `nslookup ateliedeotica.com.br 8.8.8.8` responder com esses
IPs, fechar com:

```
gh api -X PUT repos/brunogreinert2/ateliedeotica/pages -f cname=ateliedeotica.com.br
```

e, alguns minutos depois (o GitHub emite o certificado), ligar o HTTPS:

```
gh api -X PUT repos/brunogreinert2/ateliedeotica/pages -F https_enforced=true
```

O domínio NÃO foi configurado no Pages antes do DNS de propósito: faria o
endereço github.io redirecionar para um domínio que não resolve.

## A virada: fonte de informação, não vitrine (Bruno, 2026-11-15)

O site deixa de ser só o de um estabelecimento e vira uma fonte de
informação em óptica e saúde visual. Pauta que o Bruno ditou, na ordem em
que falou (a ordem de fazer é dele):

1. **FEITO em 2026-11-15 — `/guia/progressivas`**, com a figura animada (esquema pelo teorema; `figuras/progressiva.py`). Texto escrito por mim na voz do Bruno: **revisar**. **Teorema de Minkwitz e a verdade das progressivas.** Contra a promessa
   de "campo visual gigante": a adição deforma a superfície em volta como
   uma massa deforma o espaço-tempo — astigmatismo indesejado nas laterais,
   que cresce o DOBRO do ritmo em que a potência muda ao longo do corredor.
   Figura: o mapa da lente (corredor, zonas laterais) e o corredor curto ×
   longo. Mensagem: ninguém nasceu com multifocal no rosto; adaptação não é
   o "normal", é um acordo.
2. **Astigmatismos compostos e mistos** — miópico simples/composto,
   hipermetrópico simples/composto, misto. Figura: as duas linhas focais
   (conoide de Sturm) em relação à retina, uma por tipo.
3. **Mais figuras das ametropias:** olho míope e hipermétrope (foco antes
   e depois da retina, a lente trazendo de volta), presbiopia, o prisma
   desviando (centralização).
4. **Biblioteca:** artigos, livros e textos sobre saúde visual.
5. **Ferramentas para imprimir e testar:** optotipos para impressão
   (escala conferida na impressão: a letra tem tamanho físico certo ou o
   teste mente), teste de cores.
   CUIDADO: as pranchas de Ishihara são obra protegida (Kanehara) — não
   copiar. Dá para desenhar pranchas PRÓPRIAS no mesmo princípio
   (pseudoisocromáticas), sempre como demonstração, nunca como diagnóstico.
   E lembrar: o próprio Bruno tem protanomalia — ele é o melhor revisor.

Tudo segue a regra das figuras (CLAUDE.md, "As figuras animadas"): real é
traço cheio, virtual é tracejado. E o guia explica, não examina.

## Próximos marcos

- **Presença** — site no perfil do Google; conferir a descrição do perfil;
  postagens do perfil apontando para `/polimento`; Instagram com o prisma
  novo como foto de perfil (arte em `pecas/icone.svg`).
- **Medição** — cada página já pode ter a sua frase de WhatsApp (`mensagem:`
  no cabeçalho do `.md`). `/servicos`, `/polimento` e as duas do guia já têm.
- **Marco 3 da proposta** — `/precos` com a tabela explicada (precisa da
  tabela real) e mais assuntos no `/guia/` (a seção 9 da proposta lista 15).
- **Marco 4** — `/armacoes/<slug>` e `/remontagem`.
- **Ateliê de Livros** — só depois que a ótica estiver com o domínio no ar e
  o perfil do Google apontando para ela (`PROPOSTA-duas-frentes.md`, seção 8).

## Arquivos que não são do site

`SAFIL-2026/` (a fala "Da óptica à filosofia"), `IMG_*.jpg` (as colagens
originais de antes e depois), `capturas/` (telas para conferência) e
`cartao/` (a fonte do cartão de compartilhamento) ficam na pasta mas fora da
publicação. Os três primeiros estão no `.gitignore`.
