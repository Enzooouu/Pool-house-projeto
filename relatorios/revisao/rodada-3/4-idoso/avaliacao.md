# Avaliação: senhor de 68 anos (rodada 3, final)

**Persona:** aposentado de Uberaba com piscina na chácara. Usa o celular para o WhatsApp e pouco mais. Usa óculos de leitura, tem a mão um pouco trêmula e às vezes aumenta a letra do celular. Prefere **ligar**. Abriu o link que o neto mandou.

**Como testei:** Playwright em http://127.0.0.1:8080/, com a versão nova do site.
- Celular 390×844 com toque, com letra em 100%, 125% e 150%.
- Computador 1440×900, com zoom de 100%, 125% (1152×720, escala 1,25) e 150% (960×600, escala 1,5).
- Fontes e contraste medidos em 127 textos com `getComputedStyle`. No topo, que agora tem fundo em degradê, medi o contraste pixel a pixel.
- Alvos medidos com `getBoundingClientRect`, incluindo a distância até o vizinho.
- Procurei elementos que passam da borda da tela ou do cartão em cada tamanho de letra.
- Registrei a barra de baixo e o "Ligar" do topo, rolando de 100 em 100 px.
- Testei o menu e o orçamento, capturando o endereço wa.me de cada botão.

## Nota: 8/10

Para ele, o essencial está resolvido no celular. Há "Ligar" sempre à mão, no topo ou na barra de baixo, letra grande (mínimo de 16px, contraste mínimo de 6,9:1), alvos de 44 px ou mais, nada piscando e um orçamento claro. Quase todos os problemas da rodada 2 foram corrigidos.

Não dou 9 por duas ressalvas IMPORTANTES:
1. Enquanto ele preenche o orçamento, o botão "WhatsApp" da barra de baixo fica à vista, e o "Enviar no WhatsApp" de verdade fica mais abaixo. Tocando no primeiro, sai uma mensagem genérica e o que ele escreveu se perde.
2. No computador com o zoom que ele usa (125%), o topo mostra "Ligar" sem o número já na primeira tela. Ao rolar, em 125% e em 150%, só sobra "Ligar" sem número, e num computador isso não liga.

## O que funciona bem

- **Ligar:** no celular, o botão "Ligar" está sempre visível: no topo até a primeira tela e depois na barra de baixo ("Ligar | WhatsApp"), até a seção da loja ([celular-01](celular-01-primeira-tela.jpg), [celular-04](celular-04-barra-de-baixo-opaca.jpg)). O menu tem "Ligar (34) 99181-0005" em botão de 56 px ([celular-03](celular-03-menu-aberto.jpg)).
- **Letra e contraste:** nenhum texto abaixo de 16px, e o corpo tem 18px. No topo, o pior pixel dá 9,0:1 no texto de apoio e 11,9:1 no título.
- **Alvos:** todos têm pelo menos 44 px. Os botões medem 56, as opções do orçamento 52 com 8 px de espaço, a barra de baixo 48 e os telefones das dúvidas 138×46.
- **Movimento:** nada se mexe sozinho. A barra de baixo agora aparece uma única vez (aos 700 px) e some uma vez (aos 6.400 px), só esmaecendo. A rolagem do menu pula direto, sem deslizar.
- **Orçamento:** perguntas visíveis, a pergunta seguinte se ajusta ("Em quê? Piscina / SPA"), e a prévia é idêntica ao que o botão "Enviar no WhatsApp" envia. Testei: "Olá, Pool House! Vim pelo site e preciso de manutenção na minha piscina. / Meu nome: José / A água está verde."
- **Sem imagens falsas:** os cartões de serviço usam ícones, e o cartão da loja já traz endereço e horário ([celular-05](celular-05-servicos.jpg)).
- **Letra em 150%:** nada passa da tela nem dos cartões. A barra de baixo cabe ([celular-letra150-02](celular-letra150-02-barra-de-baixo.jpg)), o horário fica numa linha só ([celular-letra150-04](celular-letra150-04-horario.jpg)) e o menu, com 8 itens, cabe sem rolar ([celular-letra150-03](celular-letra150-03-menu-aberto.jpg)).
- **Computador a 100%:** o número fica no topo e o logo grande à esquerda da primeira tela ([computador-01](computador-01-primeira-tela.jpg)).

## Problemas da rodada 2, um a um

| # | Problema da rodada 2 | Status | Evidência |
|---|---|---|---|
| 1 | Letra em 150%: "WhatsApp" da barra de baixo saía da tela (x 391) | **Corrigido**: x 170–374 em 100%, 125% e 150% | celular-letra150-02 |
| 2 | Zoom de 150% no computador: "Ligar" sem número | **Parcial**. Em 150% a primeira tela já mostra o número no topo. Ao rolar, em 125% e 150%, o topo esconde o número e a barra de baixo mostra só "Ligar". Em 125% (1000–1199 px) o topo mostra só "Ligar" já na primeira tela. O "Ligar" de "Loja e contato" continua sem número | computador-zoom125-01/02, computador-zoom150-01/02 |
| 3 | Texto aparecendo atrás da barra de baixo | **Corrigido**: fundo opaco (#081A2C) | celular-04 |
| 4 | Barra aparecendo e sumindo 4 vezes, rolagem deslizante | **Quase corrigido**. Agora aparece uma vez e some uma vez, sem deslizar, e o `scroll-behavior: smooth` saiu. Resta: o "Ligar" do topo some quando a barra aparece, e o logo do topo ainda esmaece | celular-04 |
| 5 | Horário quebrado ("8h às" / "18h") em 150% | **Corrigido**: `white-space: nowrap` | celular-letra150-04 |
| 6 | "Enviar no WhatsApp" longe das escolhas | **Parcial**. Caiu de 1.172 para 991 px (1,2 tela); em 150% são 1.537 px. Agora ficou pior na prática por causa do problema novo 1 | celular-09 |
| 7 | Contorno das opções 2,99:1 e "chapéu" em maiúsculas | **Corrigido**: borda #6F8399 = 3,90:1 e chapéu em letras normais | celular-06 |
| 8 | "Pedir conserto" abria o WhatsApp sem avisar | **Corrigido**: virou o botão "Manutenção ou conserto", com ícone, que leva ao cartão de manutenção na própria página | celular-10 |

## Problemas que restam (novos ou remanescentes)

### 1. IMPORTANTE (novo): no orçamento, o "WhatsApp" da barra de baixo compete com o "Enviar" e joga fora o que ele escreveu
- **Onde:** celular (e o computador abaixo de 1280 px de largura), na seção "Peça seu orçamento".
- **O que está errado:**
  - A barra de baixo agora fica ligada também sobre o formulário; o script só a esconde na loja e no rodapé (`hideDock = '#loja, [data-foot]'`).
  - Enquanto ele escolhe "Manutenção" e escreve o nome e "A água está verde.", o botão grande "WhatsApp" fica à vista embaixo. O "Enviar no WhatsApp" de verdade está 991 px abaixo da primeira opção (1.537 px com letra em 150%) e pode ficar escondido atrás da barra: na captura, está em y=827 e a barra começa em y=779 ([celular-09](celular-09-orcamento-preenchido-e-whatsapp-da-barra.jpg)).
  - Testei os dois botões com o mesmo formulário preenchido. O da barra envia "Olá, Pool House! Vim pelo site e quero falar com vocês.", e o do formulário envia a mensagem completa com nome e problema.
- **Por que importa:** ele toca no botão que está na frente dele. A mensagem chega sem o que ele digitou com dificuldade, e ele teria de escrever tudo de novo no WhatsApp ou nem perceberia.
- **Sugestão:** esconder a barra enquanto o formulário estiver na tela, como na rodada 2. Ou fazer o "WhatsApp" da barra usar a mensagem do formulário quando houver algo preenchido. Também pôr o botão "Enviar" logo depois das duas perguntas.

### 2. IMPORTANTE (remanescente): no computador com zoom, o número some e sobra "Ligar", que num computador não liga
- **Onde:** computador com zoom de 125% (1152 px) e 150% (960 px).
- **O que está errado:**
  - Entre 1000 e 1199 px, o CSS volta a esconder o número do topo (`@media (min-width:1000px) and (max-width:1199px) { .bar__call .d { display:none } }`). Em 125%, o topo mostra só "Ligar" já na primeira tela ([computador-zoom125-01](computador-zoom125-01-topo-ligar-sem-numero.jpg)).
  - Ao rolar, a barra de baixo, feita para celular e exibida abaixo de 1280 px, aparece com "Ligar" e "WhatsApp", e o botão do topo some (`.bar.dock-on .bar__call { visibility:hidden }`). Fica só "Ligar" sem número, em 125% e também em 150% ([computador-zoom125-02](computador-zoom125-02-barra-ligar-sem-numero.jpg), [computador-zoom150-02](computador-zoom150-02-barra-ligar-sem-numero.jpg)).
  - Num computador, `tel:` abre uma janela pedindo um aplicativo, ou não faz nada.
  - Em 125% aparecem dois botões de WhatsApp ao mesmo tempo, um no topo e outro embaixo.
- **Por que importa:** no computador ele usa zoom de 125% a 150%. Precisa ler o número para discar no celular, e a partir da segunda tela o número não aparece mais em botão nenhum, só no rodapé.
- **Sugestão:** no computador, mostrar sempre o número escrito ("(34) 99181-0005") em qualquer largura, inclusive na barra de baixo e no "Ligar" de "Loja e contato". Ou mostrar a barra de baixo só em telas de toque (`@media (hover:none)`).

### 3. DETALHE (novo): o "Ligar" da primeira tela virou um link pequeno, colado na nota do Google
- **Onde:** primeira tela do celular ([celular-10](celular-10-topo-ligar-virou-link-pequeno.jpg)).
- **O que está errado:** na rodada 2 era um botão de 358×56 px, "Ligar (34) 99181-0005". Agora é um texto sublinhado de 16px (193×44), abaixo dos dois botões grandes e a 4 px do link "5,0 no Google", que leva às avaliações. Com letra em 150%, fica fora da primeira tela (y 997–1041 numa tela de 844). Ainda existe o botão "Ligar" no topo (106×44), por isso é só um detalhe.
- **Por que importa:** ligar é o que ele mais quer, e na primeira tela o maior destaque vai para o WhatsApp e para "Manutenção ou conserto". Com a mão trêmula, ele pode tocar na nota do Google em vez de "Ligar".
- **Sugestão:** voltar o "Ligar (34) 99181-0005" a botão de 56 px junto do botão do WhatsApp, ou pelo menos afastá-lo 12–16 px do link da nota.

### 4. DETALHE (novo): o "Ligar" muda de lugar enquanto ele rola
- **Onde:** celular.
- **O que está errado:** aos 700 px, o "Ligar" do topo desaparece e surge o da barra de baixo. Aos 6.400 px (loja) acontece o inverso ([celular-01](celular-01-primeira-tela.jpg) e [celular-04](celular-04-barra-de-baixo-opaca.jpg): no primeiro o topo tem "Ligar", no segundo não tem). O logo do topo também aparece esmaecendo.
- **Por que importa:** quem decorou que "o Ligar fica lá em cima" volta lá e não acha mais.
- **Sugestão:** manter o "Ligar" do topo sempre visível, sem esconder quando a barra de baixo aparece.

### 5. DETALHE: no rodapé, "WhatsApp" e "Ligar" ficam colados e parecem texto comum
- **Onde:** rodapé do celular ([celular-08](celular-08-rodape-alvos.jpg)).
- **O que está errado:** "WhatsApp (34) 99181-0005" e "Ligar (34) 99181-0005" são duas linhas de 358×44 px com 0 px entre elas, mesmo número, em cinza (#B9C7D6), sem ícone e sem sublinhado.
- **Por que importa:** com tremor, ele pode tocar em "WhatsApp" querendo ligar. E sem cara de botão, talvez nem perceba que dá para tocar.
- **Sugestão:** ícones de telefone e WhatsApp, 8–12 px de espaço entre as linhas e sublinhado ou cor de link.

### 6. DETALHE (novo): os ícones dos serviços parecem botões, e o de Automação é um celular
- **Onde:** cartões de serviço ([celular-11](celular-11-icone-automacao-parece-botao.jpg), [celular-05](celular-05-servicos.jpg)).
- **O que está errado:** cada cartão começa com um quadrado escuro de 56×56 px com ícone azul, igual a um botão de aplicativo. No cartão de Automação, o ícone é um celular com sinal. Nenhum deles é clicável.
- **Por que importa:** para quem usa pouco a internet, um quadrado com um celular desenhado parece "toque aqui para ligar". Ele toca e nada acontece.
- **Sugestão:** ícones sem o quadrado escuro (só o desenho, menor). No de Automação, um desenho que não lembre telefone, como uma engrenagem ou um painel.

## Depende do cliente (não inventar no site)

- **Confirmar que (34) 99181-0005 atende ligação.** O site tem 6 links "Ligar" para esse número, que conhecemos como WhatsApp. Se ninguém atender, para este senhor vira um problema CRÍTICO. Se houver telefone fixo, pedir.
- **Fotos reais das obras.** Hoje não há nenhuma foto de piscina no site, só ícones. Isso é honesto, mas fotos reais dariam mais confiança.
- **Número de avaliações no Google** (aparece só "5,0").

## Medições (resumo)

| Item | Celular 100% | Letra 125% | Letra 150% | Computador 100% | Zoom 125% | Zoom 150% |
|---|---|---|---|---|---|---|
| Menor fonte | 16px | 20px | 24px | 16px | 16px (×1,25) | 16px (×1,5) |
| Pior contraste | 6,9:1 | 6,9:1 | 6,9:1 | 6,9:1 | 6,9:1 | 6,9:1 |
| Menor alvo | 44 px de altura | 44 | 44 | 44 | 44 | 44 |
| Barra de baixo "WhatsApp" | x 170–374 | 170–374 | 170–374 | não aparece | aparece (1152 px) | aparece |
| Número escrito no topo, primeira tela | não ("Ligar") | não | não | **sim** | **não** | sim |
| Número no topo depois de rolar | não | não | não | sim | **não** | **não** |
| "Ligar (34)…" na primeira tela | link, y 734–778 | y 803–847 (cortado) | fora (y 997) | link | link | fora |
| Primeira opção → botão "Enviar" | 991 px | — | 1.537 px | — | — | — |
| Rolagem lateral ou estouro de cartão | nenhum | nenhum | nenhum | nenhum | nenhum | nenhum |
