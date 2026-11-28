# Avaliação: senhor de 68 anos (rodada 1)

**Persona:** aposentado de Uberaba com piscina na chácara. Usa o celular para o WhatsApp e quase nada além disso. Usa óculos de leitura, tem a mão um pouco trêmula e às vezes aumenta a letra do celular. Prefere **ligar**. Abriu o link que o neto mandou.

**Como testei:** Playwright no endereço http://127.0.0.1:8080/. Celular 390×844 com toque. Computador 1440×900. Letra do celular em 125% e 150% (`html{font-size}`). Zoom do computador em 125% (1152×720, escala 1,25) e 150% (960×600, escala 1,5). Medi as fontes com `getComputedStyle`, calculei o contraste pela fórmula WCAG compondo a cor de fundo real, medi os alvos com `getBoundingClientRect` e a distância até o alvo vizinho. Também simulei o envio do orçamento, capturando o endereço do wa.me aberto.

## Nota: 5/10

O site é limpo e os botões principais são grandes, e isso ele aprovaria. Mas o principal para ele não existe: **não dá para ligar para a loja em nenhum lugar do site**. Além disso, há palavras que piscam sozinhas, caixas de escolha minúsculas no orçamento, letra miúda justamente no endereço, horário e telefone do rodapé, e um cartão que estoura quando ele aumenta a letra. Ele não indicaria o site do jeito que está.

## O que funcionou bem

- **Texto do corpo em 17px e títulos grandes**, e quase todos os textos têm bom contraste: branco sobre marinho dá 14,3:1, o cinza do rodapé 8,9:1 e o texto das dúvidas 13,7:1 ([celular-01](celular-01-primeira-tela.jpg)).
- **Botões principais grandes.** "Pedir orçamento no WhatsApp" mede 358×56 px no celular e "Enviar no WhatsApp" 318×60. Os botões dos serviços têm 56 px de altura.
- **O botão "Menu" tem a palavra "Menu" escrita**, além do ícone, e os itens do menu têm 48 px de altura ([celular-03](celular-03-menu-aberto.jpg)). Ele saberia abrir.
- **A mensagem pronta do WhatsApp é clara.** Testei com as duas escolhas e saiu: "Olá, Pool House! Vim pelo site e quero um orçamento de manutenção de piscina para uma piscina que já tenho."
- **"Onde estamos"** mostra endereço e horário em letra de 24px e o aviso "Fechado. Abre segunda às 8h", calculado no horário de Brasília ([celular-07](celular-07-onde-estamos-sem-botao-ligar.jpg)). Isso é ótimo para ele.
- **Nada passa da largura da tela** com letra em 125% ou 150% (sem rolagem lateral), e o zoom de 150% no computador não desmonta o layout.

## Problemas

### 1. CRÍTICO: não existe jeito de LIGAR para a loja
- **Onde:** celular e computador, no topo, nos serviços, no orçamento, nas dúvidas, em "Onde estamos" e no rodapé.
- **O que está errado:** o código não tem nenhum link `tel:` (`grep "tel:"` volta vazio) e tem 13 links `wa.me`. Todo lugar que mostra "(34) 99181-0005" abre o WhatsApp. O rodapé chama o número de "WhatsApp", não de telefone ([celular-08](celular-08-rodape-letra-e-links-pequenos.jpg)), e a faixa azul de "Onde estamos" diz "WhatsApp (34) 99181-0005" ([celular-07](celular-07-onde-estamos-sem-botao-ligar.jpg)). No computador é pior: o wa.me pede o WhatsApp Web, com leitura de QR code, que ele não usa ([computador-06](computador-06-rodape.jpg)).
- **Por que importa:** ele prefere ligar. Se tocar no número e cair no WhatsApp, vai achar que errou e desistir. No computador, simplesmente não consegue falar com a loja.
- **Sugestão:** perguntar ao cliente se o 99181-0005 recebe ligação ou se existe um telefone fixo. Com a resposta, pôr um botão "Ligar (34) …" (`href="tel:+55…"`) ao lado de cada botão de WhatsApp: no topo, em "Onde estamos", no rodapé e no menu. Chamar o número de "Telefone e WhatsApp" só se o cliente confirmar.

### 2. IMPORTANTE: palavras que acendem sozinhas a cada 2 segundos, sem parar
- **Onde:** celular e computador, na seção de avaliações ("Os clientes destacam…").
- **O que está errado:** um `setInterval(…, 2000)` acende uma palavra por vez para sempre. Só para se o aparelho estiver com "reduzir movimento" ligado, o que ele não terá. As palavras apagadas ficam em cinza #8DA0B6 (6,0:1) e a acesa em branco ([celular-05](celular-05-palavras-acendem-sozinhas.jpg): três capturas com 2 s de diferença, sem tocar em nada). Isso fere a regra WCAG 2.2.2: movimento automático com mais de 5 s precisa de um jeito de pausar.
- **Por que importa:** ele se assusta com coisas que se mexem sozinhas, acha que tocou em algo errado, e a frase fica difícil de ler, com metade das palavras "apagadas".
- **Sugestão:** tirar a animação e deixar a frase toda na mesma cor, ou virar uma lista fixa.

### 3. IMPORTANTE: as caixas de escolha do orçamento são pequenas, coladas e quase invisíveis
- **Onde:** seção "Peça seu orçamento", no celular e no computador.
- **O que está errado:**
  - No celular, as caixas medem 217×27 e 241×27 px, com 6 px entre uma e outra. No computador, 275×35 e 305×35, com 7 px.
  - O fundo da caixa (#E1E6EC) sobre o cartão (#CDD4DE) tem contraste de **1,19:1**; a WCAG 1.4.11 pede 3:1 para o contorno de um controle. Só uma setinha indica que dá para tocar.
  - Os rótulos "Serviço" e "Situação" existem, mas estão escondidos (classe `vh`).
  - A instrução "A mensagem abre pronta no WhatsApp. É só enviar." está em 14px cinza (5,37:1) ([celular-06](celular-06-orcamento-caixas-de-escolha.jpg), [computador-04](computador-04-orcamento.jpg)).
  - Se ele escolher "SPA" e "a piscina que já tenho", a tela continua mostrando "a piscina que já tenho", mas a mensagem enviada diz "um SPA que já tenho" (confirmei capturando o wa.me).
- **Por que importa:** a frase parece texto pronto, e ele não percebe que pode trocar "piscina". Com a mão trêmula, uma caixa de 27 px colada na outra faz ele escolher a errada.
- **Sugestão:**
  - Pôr rótulos visíveis acima de cada caixa: "1. O que você precisa?" e "2. É para…".
  - Caixas com pelo menos 48 px de altura, borda escura e 12–16 px de espaço, uma embaixo da outra. Ou trocar por botões grandes de opção.
  - Instrução em 17px.
  - Quando o site corrigir a escolha sozinho, mostrar a correção na tela também.

### 4. IMPORTANTE: com a letra do celular em 150%, o orçamento estoura e os botões ficam apertados
- **Onde:** celular com letra aumentada.
- **O que está errado:**
  - A segunda caixa fica com 351 px e termina em x=387. A borda do cartão está em 374, então a caixa passa 13 px para fora e quase encosta na borda da tela (390). O botão "Enviar no WhatsApp" passa junto, e o ponto final da frase fica sozinho numa linha ([celular-letra150-03](celular-letra150-03-orcamento.jpg)).
  - O texto do botão do topo quebra em duas linhas e encosta nas bordas, porque o botão não tem espaço interno em cima e embaixo (`padding: 0 26px`) ([celular-letra150-01](celular-letra150-01-primeira-tela.jpg)).
  - O botão flutuante do WhatsApp cobre 36×41 px do botão "Orçamento de automação" ([celular-letra150-02](celular-letra150-02-whatsapp-cobre-botao.jpg)).
  - Em 125% nada quebra ([celular-letra125-01](celular-letra125-01-primeira-tela.jpg)).
- **Por que importa:** é exatamente o ajuste que ele faz no celular. Uma caixa saindo do cartão parece "site quebrado".
- **Sugestão:** caixas com `width:100%` (uma por linha) quando a letra for maior; `padding-block: 12px` nos botões; deixar espaço livre embaixo para o botão flutuante não cobrir os outros.

### 5. IMPORTANTE: letra de 14px justamente no endereço, horário e telefone
- **Onde:** rodapé (celular e computador), legendas da galeria, "Cliente, avaliação no Google", "Ver avaliações no Google", instrução do orçamento e menu do topo no computador.
- **O que está errado:** são 13 tipos de texto em 14px, quase todos em cinza #A9BBCD ou #3F5268. O contraste passa (8,2–8,9:1); o problema é o tamanho somado ao cinza ([celular-08](celular-08-rodape-letra-e-links-pequenos.jpg), [computador-03](computador-03-menu-do-topo-pequeno.jpg)). O único texto abaixo de 4,5:1 é o título "Perguntas frequentes", #5B6F86 sobre #E8EDF3 = 4,39:1. Ele passa como texto grande (24px), mas parece apagado.
- **Por que importa:** de óculos de leitura, é no rodapé que ele procura o endereço e o telefone, e lá está a menor letra do site.
- **Sugestão:** mínimo de 16–17px em todo o site; endereço, telefone e horário do rodapé em 17–18px e em branco; título das dúvidas na cor dos outros títulos.

### 6. IMPORTANTE: alvos de toque pequenos e colados
- **Onde:** celular, no rodapé, nas dúvidas e nas avaliações.
- **O que está errado:**
  - Os links de navegação do rodapé medem de 46×27 a 95×27 px, empilhados com **0 px** entre eles.
  - O telefone do rodapé mede 104×17.
  - Os telefones dentro das frases das dúvidas medem 129×21.
  - "Ver avaliações no Google" mede 168×17 ([celular-08](celular-08-rodape-letra-e-links-pequenos.jpg), [celular-09](celular-09-duvidas-telefone-pequeno.jpg)).
  - Todos ficam abaixo de 44×44.
- **Por que importa:** com a mão trêmula, ele toca em "Avaliações" e cai em "Galeria", ou erra o número.
- **Sugestão:** altura mínima de 44 px (por exemplo `padding: 10px 0`) com 8 px de espaço; nas dúvidas, um botão grande com o número embaixo da resposta, em vez do link no meio da frase.

### 7. IMPORTANTE: no computador com zoom, o botão principal sai da primeira tela e o contato fica longe
- **Onde:** computador com zoom de 125% e 150%; também a página inteira no celular.
- **O que está errado:**
  - Com 125%, o botão "Pedir orçamento no WhatsApp" fica entre 730 e 786 px, numa tela de 720 px: some da primeira tela, junto com o "5,0 no Google" ([computador-zoom125-01](computador-zoom125-01-primeira-tela.jpg)).
  - Com 150%, o botão aparece cortado ao meio, entre 577 e 633 px numa tela de 600 ([computador-zoom150-01](computador-zoom150-01-primeira-tela.jpg)).
  - O logo ocupa a maior parte da primeira tela, e a barra do topo não mostra telefone nem endereço.
  - "Onde estamos" começa 9 telas abaixo no computador, 9,8 com zoom de 125%, 11,6 com zoom de 150% e 9,8 no celular. A página do celular tem 10.139 px.
- **Por que importa:** ele quer saber "onde fica e como eu falo com eles" e precisa rolar quase dez telas para achar.
- **Sugestão:** diminuir o logo da primeira tela quando houver zoom e pôr na barra do topo uma linha curta com telefone (com "Ligar") e endereço. "Onde estamos" pode subir, ou o endereço pode aparecer junto do primeiro botão.

### 8. IMPORTANTE (depende do cliente): as fotos não mostram piscinas prontas
- **Onde:** topo, serviços e galeria.
- **O que está errado:** todas as imagens são texturas de água e pastilha. A galeria avisa "Imagens ilustrativas", e a nota "5,0" aparece sem o número de avaliações ([celular-02](celular-02-pagina-inteira.jpg), [computador-02](computador-02-pagina-inteira.jpg)).
- **Por que importa:** ele quer ver piscinas que a loja fez antes de chamar alguém na chácara. "Ilustrativa" passa a impressão de que a loja não tem obra para mostrar.
- **Sugestão:** pedir ao cliente fotos reais das obras e o número de avaliações do Google. Não inventar esses dados.

### 9. DETALHE: os cartões de serviço deslizam um por cima do outro e escondem o botão
- **Onde:** celular, em "Serviços para piscinas em Uberaba".
- **O que está errado:** os cartões são `position: sticky` e se empilham. O botão "Orçamento de piscina ou SPA" fica meio coberto pelo cartão seguinte ([celular-04](celular-04-cartao-cobre-o-botao.jpg)). Medi que ele só aparece inteiro durante uns 400 px de rolagem (210 px com letra em 150%).
- **Por que importa:** para ele, "o botão sumiu" e "a tela está se mexendo sozinha".
- **Sugestão:** no celular, cartões em lista normal (`position: relative`).

### 10. DETALHE: outras coisas que se mexem ao abrir e rolar
- **Onde:** topo e todas as seções.
- **O que está errado:** a foto do topo "desenrola" de cima para baixo em cerca de 1 s, com um zoom ([celular-11](celular-11-foto-abre-como-cortina.jpg)). Cada bloco aparece subindo 24 px enquanto ele rola. Ao tocar no menu, a página desliza (`scroll-behavior: smooth`) em vez de pular direto.
- **Por que importa:** cada movimento sem ele mandar é um susto a mais.
- **Sugestão:** tirar a cortina da foto e o deslize do menu; deixar os blocos parados ou com um efeito bem leve.

### 11. DETALHE: o botão flutuante do WhatsApp cobre outros botões
- **Onde:** computador, em "Onde estamos"; celular, sobre o fim das linhas de texto e, com letra grande, sobre o botão de automação.
- **O que está errado:** no computador ele cobre a ponta do botão "Como chegar" ([computador-05](computador-05-whatsapp-cobre-como-chegar.jpg)). No celular é só o ícone, em azul claro e não no verde que ele conhece do WhatsApp.
- **Sugestão:** deixar espaço para o botão flutuante não cobrir os outros; no celular, escrever "WhatsApp" ao lado do ícone.

### 12. DETALHE: o endereço é um link para o mapa, mas parece texto comum
- **Onde:** "Onde estamos" ([celular-07](celular-07-onde-estamos-sem-botao-ligar.jpg)).
- **O que está errado:** as duas faixas do endereço abrem o Google Maps, mas não têm sublinhado, seta nem ícone.
- **Sugestão:** acrescentar "Abrir no mapa ›" na faixa, ou deixar só o botão "Como chegar" como link.

## Medições (resumo)

| Item | Celular 100% | Observação |
|---|---|---|
| Texto do corpo | 17px | bom |
| Textos em 14px | 13 tipos (rodapé, legendas, notas, instrução do orçamento) | pequenos para a persona |
| Pior contraste | 4,39:1 ("Perguntas frequentes", 24px) | passa como texto grande |
| Caixas do orçamento | 217×27 e 241×27 px, 6 px entre elas | abaixo de 44 px; contorno 1,19:1 |
| Links do rodapé | 46–95 × 27 px, 0 px entre eles | abaixo de 44 px |
| Telefones em frases | 129×21 (dúvidas), 104×17 (rodapé) | abaixo de 44 px e nenhum é `tel:` |
| Botões principais | 56–60 px de altura | bom |
| Letra 150% | caixa e botão do orçamento passam 13 px da borda do cartão | quebra |
| Zoom 125% no computador | botão principal fica abaixo da primeira tela | piora |
