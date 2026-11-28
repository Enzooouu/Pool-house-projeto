# Avaliação — Diretor de arte (rodada 1)

**Nota: 5/10**

Veredito curto: é um one-page limpo e tecnicamente cuidadoso, mas **parece template**, não marca de alto padrão. Três coisas puxam para baixo: (1) todas as imagens são a mesma textura de água; (2) a tipografia não tem hierarquia nem conversa com a logo; (3) o layout quebra em 768 e 1024. Eu não aprovaria para publicar sem as correções 1 a 10.

Como medi: Playwright em 390×844 (DPR 2, toque), 768, 1024×768, 1280×800/720, 1366×768, 1440×900 e 1536×864, com barra de rolagem clássica. Medidas com `getComputedStyle` e `getBoundingClientRect`, varredura automática de cantos concêntricos (todo elemento arredondado dentro de outro), detecção de linhas com palavra sozinha e de palavras quebradas no hífen, cores efetivamente renderizadas, estados de hover e foco (teclado), e teste do formulário de orçamento. Também abri via `file://`: fonte e imagens carregam.

---

## O que funcionou bem

- **Logo real em destaque**, nítida em 2x (WebP com transparência limpa), repetida no rodapé. Ninguém confunde a marca.
- **Paleta derivada da logo** (marinho, ciano da água, prata das letras). Contraste de texto passa AA em todos os pares que medi: texto secundário #A9BBCD sobre marinho 8,2:1; palavras apagadas #8DA0B6 6:1; texto claro sobre o azul #2C66B0 5,1:1.
- **Zero rolagem lateral** em todas as larguras (scrollWidth = clientWidth em 390/768/1024/1280/1440).
- **Cantos concêntricos aplicados de verdade** em vários pontos (menu, mapa, fotos dos cards) — dá para ver que houve intenção.
- **"5,0" gigante** é um ponto focal forte e honesto na seção de avaliações.
- **Medida de linha boa** onde há texto corrido: respostas da FAQ ≈55 caracteres; lead do topo com `text-wrap: balance`.
- **Hover existe em tudo que testei** (botões clareiam/escurecem, links vão de #A9BBCD para #EEF2F7, `:active` com scale 0,97). Foco por teclado aparece.
- A ideia da **frase-formulário** ("Quero um orçamento de [piscina] para [um projeto novo]") é boa e vira mensagem pronta no WhatsApp.

---

## Problemas

### 1. CRÍTICO — Toda a fotografia é a mesma textura de água
- **Onde:** celular e computador — topo, serviços e galeria.
- **O quê:** as 10 imagens (topo, 3 serviços, 6 galeria) são variações do mesmo motivo: cáustica vista de cima sobre pastilha. Nenhuma mostra uma piscina inteira, a casa, o paisagismo, o deck, borda infinita, luz de fim de tarde ou gente usando. A galeria (2.380px de altura a 1440) são 6 texturas quase idênticas; com os deslocamentos em `vh` (`margin-top: 16vh/20vh`), sobram buracos que parecem imagem faltando — e a composição muda conforme a altura da janela. O texto "Esta galeria recebe as fotos das piscinas…" é nota de produção visível ao público.
- **Por que importa:** em alto padrão a foto **é** o produto. O cliente compra pela obra que vê. Hoje a página parece papel de parede de banco de imagens — é o maior sinal de template.
- **Screenshots:** `computador-00-primeira-tela.jpg`, `computador-06-galeria-buracos.jpg`, `w768-03-galeria.jpg`
- **Sugestão:** pedir ao cliente 12 a 20 fotos reais das obras (piscina inteira com a casa, detalhes de acabamento, à noite com iluminação, SPA em uso, antes/depois), de preferência uma sessão profissional em 2 ou 3 obras. Até chegarem: galeria com no máximo 3 imagens ou um estado "fotos das obras em breve"; topo com uma única imagem horizontal; tirar a nota de produção do texto (deixar só "Imagens ilustrativas" na legenda ou no rodapé).

### 2. IMPORTANTE — Quebras em larguras intermediárias (tablet e notebook)
- **Onde:** 1024, 768, 1280×720.
- **O quê:**
  - **1024×768:** o botão principal "Pedir orçamento no WhatsApp" quebra em 2 linhas dentro da pílula; "5,0 no Google" quebra em 3 linhas; o bloco de ações termina em 770px numa tela de 768 → o botão fica cortado na primeira tela.
  - **1280×720:** o botão termina em 737px (abaixo da dobra). A logo ocupa 271px de altura em todos os notebooks.
  - **768:** os 3 botões dos serviços quebram em 2 linhas ("Orçamento de piscina / ou SPA", "Orçamento de / automação"); o texto do card fica numa coluna de 234px com fonte de ~23px → 6–7 linhas, "dia." sozinho; o rodapé em 4 colunas espremidas quebra o telefone "(34) 99181- / 0005" e o horário "8h / às 18h".
- **Por que importa:** pílula com 2 linhas de texto é forma quebrada; é o tipo de erro que um júri vê em 5 segundos, e o dono pode abrir no iPad ou num notebook 1366×768.
- **Screenshots:** `w1024-01-primeira-tela-botao-quebrado.jpg`, `w768-01-servicos-botoes-2-linhas.jpg`, `w768-02-rodape-telefone-quebrado.jpg`
- **Sugestão:** `white-space: nowrap` nos botões e deixar o botão ocupar a linha inteira quando não couber; topo em 2 colunas só a partir de ~1100–1200px, ou logo com `clamp(280px, 26vw, 420px)` para caber em alturas de 720–768; serviços em 1 coluna (foto em cima, texto embaixo) até ~1000px; rodapé em 2×2 até ~1000px; classe `.nw` no telefone do rodapé.

### 3. IMPORTANTE — Hierarquia tipográfica achatada
- **Onde:** todas as seções.
- **O quê (valores computados):**
  - H1 do topo = H2 de seção: 64px/600 nos dois (computador); 33,28px nos dois (celular).
  - Título do card de serviço = texto do card: 26px (600 vs 400) no computador; 17,16px vs 17px no celular. O título é só o parágrafo em negrito.
  - FAQ: o H2 "Perguntas frequentes" tem 39,84px em cinza #5B6F86, **o mesmo tamanho** das perguntas (H3, 39,84px, marinho) e cor mais fraca → o título da seção pesa menos que os filhos. É a única seção que não usa o estilo de H2 das outras (64px).
  - O tamanho de 26px faz 6 papéis diferentes (lead do topo, texto do card, frase das avaliações, citações, frase do orçamento, legenda do "5,0").
  - Endereço e horário em "Onde estamos" a 39,84px — maiores que as perguntas da FAQ.
- **Por que importa:** cada seção precisa de um ponto focal só. Com tudo no mesmo degrau, o olho não sabe onde pousar e a página parece texto de documento.
- **Screenshots:** `computador-03-servicos-card-vazio.jpg`, `computador-08-duvidas-hierarquia.jpg`, `computador-09-onde-estamos.jpg`
- **Sugestão:** escala com papéis fixos: display só no H1; um H2 de seção igual em todas (incluindo FAQ); H3 de card pelo menos 1,3× o texto do card; corpo 17–19px; dados (endereço, horário) em 20–22px, não em tamanho de display.

### 4. IMPORTANTE — A tipografia não conversa com a logo
- **Onde:** página toda.
- **O quê:** Bricolage Grotesque é uma grotesca da moda em landing pages de startup, com detalhes excêntricos: o Q tem uma cauda longa que passa por baixo da letra seguinte ("Quero", "Qual", "Quais" parecem sublinhados), e o tracking é bem negativo (−0,035em nos títulos). A logo usa maiúsculas serifadas clássicas em prata. São duas linguagens que não se falam: o site parece SaaS, a logo parece hotel.
- **Por que importa:** a tipografia é metade da direção de arte quando as fotos ainda não chegaram.
- **Screenshots:** `computador-07-orcamento-selects.jpg` (o "Q" de "Quero"), `computador-08-duvidas-hierarquia.jpg`
- **Sugestão:** títulos numa serifa de display com contraste (que ecoe as maiúsculas da logo) + texto numa grotesca neutra; ou uma grotesca sóbria, sem Q excêntrico, com peso 500 e mais respiro. Testar 2 pares lado a lado antes de decidir.

### 5. IMPORTANTE — Ritmo e cor de template
- **Onde:** página toda; serviços; orçamento.
- **O quê:** 8 faixas alternando escuro e claro de forma mecânica. Os 3 serviços estão em 3 fundos sem relação: branco, marinho e #2C66B0 (um azul "corporativo" que só aparece ali), cada um com botão de outra cor. No computador há **219px de vazio** entre o texto e o botão de cada card (172px a 1280), porque a altura vem da foto e o corpo usa `align-content: space-between`. O orçamento é um cartão prata chapado (#CDD4DE) de 299px numa faixa de 587px; o prata sem textura parece "cinza desabilitado".
- **Por que importa:** sites de alto padrão fazem o ritmo com imagem e espaço, não com listras de cor e cards de "recursos".
- **Screenshots:** `computador-99-pagina-inteira.jpg`, `computador-03-servicos-card-vazio.jpg`, `computador-07-orcamento-selects.jpg`
- **Sugestão:** uma base (clara, tom de pedra ou areia) e o marinho só em momentos (topo, avaliações, rodapé); cards de serviço com o mesmo fundo, diferenciados pela foto; botão no fluxo do texto (24–32px abaixo), não preso no pé do card; menos padding vertical em volta do cartão de orçamento.

### 6. IMPORTANTE — Cantos concêntricos (medido)
Regra: raio externo = raio interno + folga. Resultado da varredura em 390/768/1024/1280/1440:

| Par (externo › interno) | Raio ext. | Raio int. | Folga medida | Ideal | Resultado |
|---|---|---|---|---|---|
| Menu › links e botão | 28 | 16 | 12 × 12 | 28 | OK |
| Mapa › iframe e "Como chegar" | 28 | 16 | 12 × 12 | 28 | OK |
| Card de serviço › foto (canto inf. direito ≥768; laterais de cima no celular) | 28 | 16 | 12 | 28 | OK |
| **Card de serviço › botão pílula** (×3 cards, canto inf. esquerdo) | 28 | 28 | 24 × 28 (390) / 32 × 32 (≥768) | 52–56 / 60 | **FALHA** |
| **Cartão do orçamento › botão Enviar** | 42 | 30 | embaixo 12; na lateral 20 (390), 31 (768), 41 (1024), 51 (1280), 56 (1440) | 42 só se a lateral também for 12; com 56 seria 86 | **FALHA** (concêntrico só na vertical) |

- Além disso, o sistema tem 7 raios diferentes (16, 20, 22, 28, 30, 42, pílula); as fotos têm 20 (topo, galeria) ou 16 (cards, mapa); as faixas de "Onde estamos" têm 16 ao lado do mapa com 28.
- **Por que importa:** no computador o botão do orçamento "afunda" a 12px da borda de baixo e fica a 56px da lateral; no card o botão é tão redondo quanto o card estando a 32px do canto. É o tipo de desalinhamento que se sente sem saber explicar.
- **Screenshots:** `computador-03-servicos-card-vazio.jpg`, `computador-07-orcamento-selects.jpg`, `celular-05-orcamento.jpg`
- **Sugestão:** no card, padding igual nos 4 lados e raio = 28 + padding (ou tirar o botão de perto do canto); no orçamento, mesma folga embaixo e na lateral para o botão; reduzir a 3 raios (16 / 28 / pílula).

### 7. IMPORTANTE — Botões inconsistentes
- **Onde:** página toda.
- **O quê:** 4 alturas (44 cabeçalho, 48 menu, 56 topo/serviços/mapa, 60 orçamento/flutuante), 4 paddings laterais (16/20/26/32) e 2 formas no mesmo tamanho (pílula, mas 16px em "Como chegar" e no botão do menu). Todos os botões de WhatsApp levam ao mesmo lugar, mas o do topo e o do orçamento têm ícone e os dos serviços não; os dos serviços têm 3 cores (marinho, ciano, claro); a faixa "WhatsApp (34) 99181-0005" em "Onde estamos" não tem ícone.
- **Por que importa:** consistência é o que separa sistema de design de colagem.
- **Screenshots:** `computador-03-servicos-card-vazio.jpg`, `computador-09-onde-estamos.jpg`, `celular-02-menu-aberto.jpg`
- **Sugestão:** 2 tamanhos (44 e 56), 1 forma (pílula), 1 cor para a ação de WhatsApp (ciano), com ícone em todos; ação secundária ("Como chegar") só com contorno.

### 8. IMPORTANTE — O botão flutuante de WhatsApp atrapalha
- **Onde:** celular (todas as seções) e computador (topo).
- **O quê:** no celular cobre o texto da direita (FAQ: "encon[tra]"; serviços: "menos"). Na primeira tela do celular há 2 botões de WhatsApp (topo + flutuante); no computador, 3 (cabeçalho, topo, flutuante), e o flutuante fica por cima do canto da foto do topo. O anel de 3px marinho vira um "adesivo" nas seções claras.
- **Por que importa:** ruído na primeira tela e texto escondido são exatamente o que tira o ar premium.
- **Screenshots:** `celular-06-botao-flutuante-cobre-texto.jpg`, `celular-00-primeira-tela.jpg`, `computador-00-primeira-tela.jpg`
- **Sugestão:** mostrar o flutuante só depois que o botão do topo sair da tela e escondê-lo quando o orçamento ou "Onde estamos" estiverem visíveis; trocar o anel por sombra suave; reservar espaço embaixo do texto no celular.

### 9. IMPORTANTE — Orçamento: selects e estado divergente
- **Onde:** seção "Peça seu orçamento", celular e computador.
- **O quê:**
  - O select tem a largura da opção mais longa: "piscina" (84px de texto) numa pílula de 275px; o ponto final fica sozinho depois do 2º select; a frase vira 3 ou 4 linhas.
  - O select (#E1E6EC) sobre o cartão (#CDD4DE) tem contraste de 1,17:1 — só a setinha mostra que é clicável. O anel de foco ciano sobre o prata tem 1,3:1.
  - **Estado divergente (testado):** escolhendo "SPA" + "a piscina que já tenho", a tela continua mostrando "a piscina que já tenho", mas a mensagem enviada diz "um SPA que já tenho". O que se vê não é o que se manda.
  - A nota "A mensagem abre pronta no WhatsApp" começa 12px mais para dentro que o título (x=103 vs 91 no computador; 48 vs 36 no celular).
- **Screenshots:** `computador-07-orcamento-selects.jpg`, `computador-11-foco-select.jpg`, `celular-05-orcamento.jpg`
- **Sugestão:** select com a largura do conteúdo (`field-sizing: content` onde houver suporte, ou medir com JS); sublinhado ou borda marcando o campo; quando a combinação for ajustada, atualizar também o select visível; alinhar a nota ao título.

### 10. IMPORTANTE — Avaliações: credibilidade e efeito de moda
- **Onde:** seção de avaliações.
- **O quê:** aspas tipográficas em textos que a própria página diz serem "trechos que resumem" (paráfrase), assinados "Cliente, avaliação no Google" três vezes → parece depoimento inventado. A frase com uma palavra acesa a cada 2s deixa ~85% do texto em #8DA0B6, com cara de desabilitado — é efeito de moda, não de marca. Os mesmos elogios aparecem 4 vezes na página (topo, serviços, frase, citações, FAQ).
- **Por que importa:** cliente de alto padrão desconfia rápido de prova social genérica.
- **Screenshots:** `computador-04-avaliacoes.jpg`, `celular-04-avaliacoes-frase.jpg`
- **Sugestão:** usar trechos literais com nome e inicial (pedir autorização ao cliente, e pedir também o número de avaliações), ou tirar as aspas e apresentar como lista estática de "o que os clientes mais citam"; tirar o ciclo automático.

### 11. DETALHE — Cabeçalho sem marca e sem fixar
- **Onde:** computador e tablet.
- **O quê:** o canto superior esquerdo, onde o olho procura a marca, mostra "Serviços" em 14px #A9BBCD. Depois do topo não há mais logo nem navegação.
- **Screenshot:** `computador-01-cabecalho-sem-marca.jpg`
- **Sugestão:** manter a logo grande no topo e acrescentar uma barra fina fixa que aparece ao rolar, com a logo pequena e "Pedir orçamento".

### 12. DETALHE — Cartões empilhados no celular cortam o botão
- **Onde:** celular, serviços.
- **O quê:** o cartão 2 sobe por cima do 1º e corta "Orçamento de piscina ou SPA" ao meio — parece defeito de renderização. O empilhamento fixo é um efeito de moda.
- **Screenshot:** `celular-03-servicos-cartoes-empilhados.jpg`
- **Sugestão:** tirar o empilhamento no celular, ou dar margem inferior suficiente para o botão sair de cena inteiro.

### 13. DETALHE — Quebras de linha feias
- **Onde:** várias.
- **O quê:** "pós-/venda" quebrado no hífen (frase das avaliações no celular e a 1024; card 3 no computador); "elogiam." sozinho na última linha (card 3 em 390/768/1024/1280); "enviar." sozinho (celular, orçamento); "dia." sozinho (768); "38022-120" sozinho ("Onde estamos", celular); "pedra" sozinho numa legenda (768).
- **Screenshots:** `celular-04-avaliacoes-frase.jpg`, `computador-03-servicos-card-vazio.jpg`, `celular-05-orcamento.jpg`
- **Sugestão:** "pós&#8209;venda" com hífen inseparável (ou `.nw`); `text-wrap: pretty` em todos os parágrafos.

### 14. DETALHE — "Onde estamos" parece planilha
- **Onde:** celular e computador.
- **O quê:** linhas zebradas, endereço em 40px, texto alinhado embaixo com respiro irregular (≈60px acima de "Pool House", 14px acima do horário); as faixas sangram à esquerda enquanto o mapa fica recuado à direita.
- **Screenshots:** `computador-09-onde-estamos.jpg`, `celular-07-onde-estamos.jpg`
- **Sugestão:** um bloco com rótulos pequenos (Endereço / Horário / WhatsApp) e valores em 20–22px, alinhados por cima; mapa com a mesma altura do bloco.

### 15. DETALHE — Foco quase invisível nas superfícies claras
- **Onde:** serviços, galeria, FAQ, orçamento.
- **O quê:** o anel #5EC4F6 tem 1,96:1 sobre branco, ~1,7:1 sobre #E8EDF3 e 1,3:1 sobre o prata (a regra de acessibilidade pede 3:1).
- **Screenshots:** `computador-10-foco-invisivel.jpg`, `computador-11-foco-select.jpg`
- **Sugestão:** nas seções claras, anel marinho (#0D2238) ou anel duplo.

### 16. DETALHE — Menu do celular sem fundo
- **Onde:** celular, menu aberto.
- **O quê:** o painel abre sem escurecer o fundo; o texto do topo aparece cortado ao lado ("Pisc", "pad", "Aut"). O botão do menu não tem ícone de WhatsApp e tem raio 16 em vez de pílula.
- **Screenshot:** `celular-02-menu-aberto.jpg`
- **Sugestão:** véu marinho semitransparente atrás do painel; botão igual aos outros de WhatsApp.

### 17. DETALHE — A vírgula do "5,0" encosta na legenda
- **Onde:** computador, avaliações.
- **O quê:** com entrelinha 0,82, a vírgula desce até ~5px de "de nota no Google".
- **Screenshot:** `computador-05-nota-virgula.jpg`
- **Sugestão:** espaço de 20–24px entre o número e a legenda.

---

## O que falta para chegar ao nível de sites de alto padrão reais

Pelo que conheço do mercado — construtoras de piscina premiadas (por exemplo, as listadas no AQUA Awards of Excellence) e escritórios brasileiros de arquitetura residencial de alto padrão — o padrão é:
1. **Fotografia autoral em escala:** a obra inteira, com a casa e o paisagismo, em foto que ocupa a tela toda; detalhes de material (pedra, pastilha, borda) em close; noite com iluminação. Portfólio organizado **por projeto** (cidade ou bairro, tipo, acabamentos) — dados a pedir ao cliente, não inventar.
2. **Tipografia com voz e poucos tamanhos:** um display marcante, um texto neutro, muito espaço em branco.
3. **Paleta contida:** base clara e mineral; a cor de ação aparece pouco e só em ação.
4. **Ritmo por imagem e espaço,** não por listras de cor ou cards.
5. **Processo** (projeto → obra → automação → manutenção) contado em etapas — a estrutura pode existir, o conteúdo tem de vir do cliente.
6. **Cabeçalho discreto e fixo** com a marca e uma única ação.
7. **Prova social com nome,** número de avaliações e antes/depois (pedir ao cliente).

O que pedir ao cliente: fotos reais das obras (ou autorização para uma sessão de fotos), número atual de avaliações no Google, autorização para citar trechos literais com nome e inicial, a logo em vetor (para nitidez em qualquer tamanho), e quais obras podem aparecer com cidade ou bairro.

## Screenshots (todas nesta pasta)
Primeira tela e página inteira: `celular-00-primeira-tela.jpg`, `celular-99-pagina-inteira.jpg`, `computador-00-primeira-tela.jpg`, `computador-99-pagina-inteira.jpg`.
Problemas: `computador-01-cabecalho-sem-marca.jpg`, `computador-02-logo-zoom.jpg` (logo nítida, ok), `computador-03-servicos-card-vazio.jpg`, `computador-04-avaliacoes.jpg`, `computador-05-nota-virgula.jpg`, `computador-06-galeria-buracos.jpg`, `computador-07-orcamento-selects.jpg`, `computador-08-duvidas-hierarquia.jpg`, `computador-09-onde-estamos.jpg`, `computador-10-foco-invisivel.jpg`, `computador-11-foco-select.jpg`, `w1024-01-primeira-tela-botao-quebrado.jpg`, `w768-01-servicos-botoes-2-linhas.jpg`, `w768-02-rodape-telefone-quebrado.jpg`, `w768-03-galeria.jpg`, `celular-02-menu-aberto.jpg`, `celular-03-servicos-cartoes-empilhados.jpg`, `celular-04-avaliacoes-frase.jpg`, `celular-05-orcamento.jpg`, `celular-06-botao-flutuante-cobre-texto.jpg`, `celular-07-onde-estamos.jpg`.

Fontes consultadas (referência de mercado):
- [AQUA — 2023 Awards of Excellence: Gold Winners](https://www.aquamagazine.com/companies/article/15546838/2023-awards-of-excellence-gold-winners)
- [AQUA — 2024 Awards of Excellence: Bronze Winners](https://www.aquamagazine.com/builder/article/15705335/2024-awards-of-excellence-bronze-winners)
- [Watershed Pools — prêmios de design](https://www.barchart.com/story/news/700929/watershed-pools-wins-best-in-show-and-multiple-pool-design-awards)
