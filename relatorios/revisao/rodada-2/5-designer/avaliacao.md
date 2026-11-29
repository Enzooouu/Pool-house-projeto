# Avaliação — Diretor de arte (rodada 2)

**Nota: 7/10** (rodada 1: 5/10)

Veredito curto: o salto foi real. Agora existe um **sistema**: a tipografia conversa com a logo (Marcellus nos títulos + Figtree no texto), há uma escala com papéis claros, um só formato de botão, uma cor por ação, e os cantos concêntricos passam em **100% dos pares medidos** em todas as larguras. Nada quebra em 768, 1024 ou 1280. O que ainda separa o site de "alto padrão" é, primeiro, a imagem (depende do cliente). Mas há também decisões do próprio site: o fundo do topo parece sujo, a logo é usada como "foto" num card, o topo empilha 7 níveis, há botões fixos repetidos na tela e uma dúzia de acabamentos de alinhamento e quebra de linha. Eu aprovaria com ressalvas; para 9 faltam fotos reais e os problemas 1 a 3.

Como medi: Playwright em 390×844 (DPR 2, toque), 768×1024, 1024×768, 1280×720/800, 1366×768, 1440×900 e 1536×864, com barra de rolagem clássica. Medidas com getComputedStyle e getBoundingClientRect. Rodei uma varredura automática de cantos concêntricos (todo elemento arredondado dentro de outro), um detector de palavra sozinha na última linha e de quebra em hífen, e listei as cores efetivamente renderizadas. Testei hover (com o mouse real), foco por teclado, o menu aberto, a barra fixa, os atalhos fixos e todas as combinações do formulário de orçamento.

---

## O que melhorou

- **Tipografia com voz e alinhada à marca:** Marcellus, de maiúsculas glíficas, ecoa as letras da logo; Figtree no texto é neutra e legível. O Q excêntrico sumiu.
- **Hierarquia:** H1 72px › H2 56px › título de card 32px › texto 18px › pequeno 16px no computador. O H2 da FAQ voltou ao estilo das outras seções (56px), e as perguntas usam Figtree 22px/700. O endereço desceu de 40px para 22px.
- **Cantos concêntricos: todos OK** (raio externo 40 = interno 28 + folga 12), nas 5 larguras:
  - card de serviço › foto e › botão;
  - formulário › botão Enviar;
  - card da loja › botões;
  - mapa › moldura;
  - menu aberto › links e botões.
- **Botões:** 2 alturas (44 e 56), sempre pílula. WhatsApp sempre ciano e com ícone; ação secundária com contorno e ícone.
- **Larguras intermediárias resolvidas:** a 1024×768 o botão principal fica em 1 linha e termina em 637px; a 1280×720, em 631px. A 768 os botões dos cards cabem em 1 linha e o telefone do rodapé não quebra mais.
- **Formulário:** chips no lugar dos selects; o rótulo da 2ª pergunta muda com o serviço; a prévia mostra exatamente o que é enviado (testado: SPA + "O SPA que já tenho"; Manutenção → "Em quê?"; Loja esconde a 2ª pergunta).
- **Avaliações honestas:** sem aspas falsas nem assinatura genérica; lista estática do que os clientes citam; o efeito de palavra piscando saiu.
- **Barra fixa com a logo,** que aparece só depois que a logo grande sai da tela.
- **Menu do celular** com véu escuro atrás e cantos concêntricos.
- **Foco por teclado visível** nas seções claras (anel marinho #0D2238 sobre branco, cerca de 15:1).
- Paleta enxuta, sem o azul #2C66B0 nem o cartão prata. Os cards empilhados do celular saíram.

---

## Status dos problemas da rodada 1

| # | Problema da rodada 1 | Status | Observação |
|---|---|---|---|
| 1 | Todas as fotos são a mesma textura | **Parcial** | Galeria e nota de produção removidas (certo). Continuam 3 texturas nos cards + textura no fundo do topo, e entrou a logo como "foto" do 4º card. O resto depende do cliente. Ver problema novo 1. |
| 2 | Quebras em 768/1024/1280×720 | **Corrigido** | Sobra: barra fixa apertada a 1024 (problema 5) e o "5,0" abaixo da dobra em notebooks (problema 3). |
| 3 | Hierarquia achatada | **Corrigido** | No celular a diferença H1/H2 é só 38,9 vs 34,1px (1,14×). Aceitável, mas fraca. |
| 4 | Fonte sem diálogo com a logo | **Corrigido** | — |
| 5 | Ritmo e cor de template | **Parcial** | Cards uniformes e paleta contida. O topo continua sendo uma pilha centralizada sobre fundo sujo (problemas 1 e 3). |
| 6 | Cantos concêntricos | **Corrigido** | 100% dos pares passam. |
| 7 | Botões inconsistentes | **Corrigido** | Os chips (52px) são uma 3ª altura, aceitável por serem campo de formulário. |
| 8 | WhatsApp flutuante atrapalha | **Parcial** | Agora some no topo, no formulário, na loja e no rodapé. Mas no computador cobre texto e repete o WhatsApp da barra fixa; no celular, barra + atalho somam 137px e "Ligar" aparece 2 vezes. Ver problema 2. |
| 9 | Orçamento: selects e estado divergente | **Corrigido** | Sobra: hover dos chips não funciona e o botão sai 12px da coluna (problemas 6 e 7). |
| 10 | Avaliações pouco críveis | **Corrigido** | Sobra: lista ímpar com linha órfã (problema 9). |
| 11 | Cabeçalho sem marca e sem fixar | **Corrigido** | Sobra: menu fora do eixo no topo (problema 4). |
| 12 | Cartões empilhados cortando o botão | **Corrigido** | Removido. |
| 13 | Quebras de linha feias | **Parcial** | "pós-venda" resolvido. Ficaram outras (problema 10). |
| 14 | "Onde estamos" parece planilha | **Corrigido** | Card com hierarquia, horário em lista, botões. |
| 15 | Foco invisível no claro | **Corrigido** | — |
| 16 | Menu do celular sem fundo | **Corrigido** | Sobra: o véu escurece o próprio botão de fechar (problema 11). |
| 17 | Vírgula do "5,0" encostando | **Corrigido** | — |

---

## Problemas (novos ou remanescentes)

### 1. IMPORTANTE — Fundo do topo sujo e logo usada como "foto"
- **Onde:** topo (celular e computador); 4º card de serviços.
- **O quê:**
  - O fundo do topo é a textura de água a 50% de opacidade sob um degradê marinho. No computador vira uma trama escura de rejunte e cáusticas, com cara de imagem borrada. No celular aparece uma **faixa mais clara com borda horizontal reta** (a borda de pedra da textura) cortando atrás da palavra "HOUSE" da logo.
  - No card "Loja de equipamentos", a "foto" é a própria logo num quadro marinho. Com a barra fixa, ficam **2 logos na mesma tela**, e o quadro escuro destoa das 3 fotos claras dos outros cards.
- **Por que importa:** é a primeira coisa que se vê. Fundo com cara de sujo e logo no lugar de imagem são os dois sinais que mais denunciam "falta foto".
- **Screenshots:** `celular-01-fundo-topo.jpg`, `computador-01-nav-fora-do-eixo.jpg`, `computador-03-servicos-dock.jpg`, `w768-01-cards-linha2.jpg`
- **Sugestão (sem inventar nada):** topo em marinho liso ou com um degradê sutil e limpo, sem textura, até chegar uma foto real. No card da loja, um quadro tipográfico (por exemplo "Loja física · São Benedito" em Marcellus sobre marinho) ou o mesmo tratamento dos outros cards, em vez da logo.

### 2. IMPORTANTE — Botões fixos repetidos e cobrindo texto
- **Onde:** computador (atalho flutuante) e celular (barra inferior).
- **O quê:**
  - **Computador:** a barra fixa já tem "WhatsApp" o tempo todo, e o atalho flutuante coloca um 2º "WhatsApp" na mesma tela. Ele cobre o fim do texto da FAQ ("no seu endere[ço]") e o canto do 4º card.
  - **Celular:** barra de cima (64px, com "Ligar") + barra de baixo (73px, com "Ligar" e "WhatsApp") = **137px fixos de 844 (16% da tela)**, com "Ligar" duas vezes ao mesmo tempo.
- **Por que importa:** cromo repetido é ruído; num site que quer parecer sereno, cada ação deve aparecer uma vez.
- **Screenshots:** `computador-07-duvidas.jpg`, `computador-03-servicos-dock.jpg`, `celular-03-dock.jpg`
- **Sugestão:** no computador, tirar o atalho flutuante (a barra fixa já resolve). No celular, ou a barra de cima fica só com logo + Menu, ou a barra de baixo fica só com WhatsApp. Reservar espaço inferior onde houver texto.

### 3. IMPORTANTE — O topo empilha 7 níveis e repete ações
- **Onde:** topo, todas as larguras.
- **O quê:**
  - A pilha centralizada tem logo › H1 › subtítulo › 2 botões › link "Pedir conserto" › nota 5,0 + "Loja fechada agora".
  - No computador, telefone e WhatsApp aparecem 2 vezes na primeira tela (barra + botões), ou seja, 4 botões para 2 canais.
  - A nota "5,0 no Google", a prova mais forte, fica abaixo da dobra a 1024×768 (termina em 777px), 1280×720 (771px) e 1366×768 (802px).
  - "Loja fechada agora" em cinza no primeiro olhar soa negativo.
- **Por que importa:** um ponto focal por tela. A pilha centralizada de 7 itens é o padrão mais reconhecível de template.
- **Screenshots:** `computador-00-primeira-tela.jpg`, `w1280x720-01-primeira-tela.jpg`, `celular-00-primeira-tela.jpg`
- **Sugestão:** no topo, só logo, H1, subtítulo, 1 botão principal e a nota 5,0 logo abaixo dele. O telefone fica na barra; "Pedir conserto" vai para o card de manutenção; o status da loja só na seção da loja.

### 4. DETALHE — Menu fora do eixo no topo da página
- **Onde:** computador e tablet (1024/1280/1440).
- **O quê:** no topo, a logo da barra está invisível mas ocupa espaço, e o menu centraliza no espaço que sobra: o centro dele fica em x=581 contra o centro da página em 713 (−132px; a 1280: 501 vs 633; a 1024: 373 vs 505). Logo abaixo, a logo, o H1 e os botões estão rigorosamente centrados em 713.
- **Screenshot:** `computador-01-nav-fora-do-eixo.jpg`
- **Sugestão:** centralizar o menu no eixo da página (grid de 3 colunas 1fr auto 1fr) ou alinhá-lo à esquerda junto da logo.

### 5. DETALHE — Barra fixa apertada a 1024
- **Onde:** 1024, barra fixa depois de rolar.
- **O quê:** 16px entre a logo e "Serviços" e 16px entre "Loja e contato" e o botão de telefone; o resto do menu tem 18px entre itens. Fica tudo colado.
- **Screenshot:** `w1024-01-barra-fixa-apertada.jpg`
- **Sugestão:** entre 1000 e ~1180px, mostrar só o ícone de telefone (sem número) ou esconder um item do menu.

### 6. DETALHE — Hover dos chips não funciona
- **Onde:** formulário, computador.
- **O quê:** o `input` invisível cobre o `span` (`inset: 0`), então `.chip span:hover` nunca dispara. Medido com o mouse real: a borda continua #8597AB antes e depois. Já o hover dos campos de texto funciona (a borda vai para #0D2238).
- **Sugestão:** `.chip:hover span { … }` ou `.chip input:hover + span { … }`.

### 7. DETALHE — Botão do formulário sai 12px da coluna
- **Onde:** formulário (computador e 1024); no celular o botão fica mais largo que os campos.
- **O quê:** rótulos, chips, campos e nota começam em x=748; o botão Enviar começa em x=736 (a 1024: 541 vs 529). É a consequência de encostar o botão no canto concêntrico, mas aqui não existe foto na mesma linha para justificar, e o botão "escapa" da coluna.
- **Screenshot:** `computador-05-formulario-botao.jpg`
- **Sugestão:** no formulário, botão de largura total (como no celular), que fica concêntrico e não parece desalinhado; ou recuar o botão para 24px e tirá-lo do canto.

### 8. DETALHE — Rodapé com colunas desalinhadas
- **Onde:** rodapé (computador, 1024, 768).
- **O quê:** em "Contato" e "Navegação" a 1ª linha começa 10px mais baixo que em "Endereço" e "Horário" (6862 vs 6852 a 1440), porque os links têm 44px de altura mínima. Os links ficam a 44px uns dos outros, contra 25px das linhas de texto ao lado.
- **Screenshot:** `computador-09-rodape-colunas.jpg`
- **Sugestão:** compensar com margem negativa (alvo de 44px sem deslocar o texto) ou dar a mesma entrelinha às 4 colunas.

### 9. DETALHE — Lista de avaliações com linha órfã
- **Onde:** avaliações, a partir de 1000px.
- **O quê:** 7 itens em 2 colunas: "Preço justo" fica sozinho na 4ª linha, e as linhas divisórias terminam em alturas diferentes. Além disso, o "0" da Marcellus é um círculo perfeito, e o "5,0" gigante se lê como "5,O".
- **Screenshot:** `computador-04-avaliacoes-lista.jpg`
- **Sugestão:** 1 coluna, ou um número par de itens sem inventar (por exemplo, juntar "Responsabilidade" e "Pontualidade"); número gigante com algarismo de forma distinta da letra O.

### 10. DETALHE — Quebras de linha remanescentes
- **Onde:** várias.
- **O quê:**
  - FAQ "Como peço um orçamento?": linha que **começa com hífen**, "- São Benedito…" (computador e 768).
  - "etapa." sozinho no passo 3 (computador).
  - "(opcional)" sozinho no rótulo do 3º campo (celular).
  - "TEM" sozinho no sobretítulo do card 3 (768).
  - "Pool / House" partido na introdução dos serviços (768).
  - Respostas da FAQ com ~79–85 caracteres por linha a 768 e 1440, acima do confortável (~70).
- **Screenshots:** `computador-08-duvidas-hifen.jpg`, `computador-06-passos.jpg`, `celular-05-formulario-fim.jpg`, `w768-01-cards-linha2.jpg`
- **Sugestão:** "1009, São Benedito" (vírgula no lugar de " - ") ou `.nw` em "1009 - São"; `text-wrap: pretty` nos itens de lista e rótulos; `.nw` em "Pool House"; `max-width: 62ch` nas respostas.

### 11. DETALHE — Menu do celular: o véu apaga o botão de fechar
- **Onde:** celular, menu aberto.
- **O quê:** a sombra que faz o véu (`0 0 0 100vmax`) escurece também a barra, inclusive o botão "× Menu", que fica com cara de desabilitado. Os botões "Chamar no WhatsApp" e "Ligar" ficam a só 4px um do outro.
- **Screenshot:** `celular-02-menu-aberto.jpg`
- **Sugestão:** véu como elemento separado abaixo da barra; 8–12px entre os dois botões.

### 12. DETALHE — Coluna da FAQ vazia no computador
- **Onde:** computador, FAQ.
- **O quê:** o título "Perguntas frequentes" fica no topo da coluna esquerda e some ao rolar; ~1.000px de coluna vazia (40% da largura). O título do orçamento logo acima é fixo (sticky), o da FAQ não: inconsistência.
- **Screenshot:** `computador-07-duvidas.jpg`
- **Sugestão:** fixar o título da FAQ como o do orçamento.

---

## Depende do cliente (não entra como defeito do site, mas impede o 9)
- **Fotos reais das obras:** piscina inteira com a casa, detalhes de acabamento, à noite com iluminação, SPA em uso; e uma foto da fachada ou do interior da loja para o 4º card.
- **Número atual de avaliações no Google**, para ficar ao lado do 5,0.
- **Trechos literais de avaliações com nome autorizado** (nome e inicial), se o cliente quiser depoimentos.
- **Logo em vetor**, para nitidez na barra fixa (hoje a 70–84px de largura, as letras ficam com ~10px).
- Quais obras podem aparecer com cidade ou bairro, se houver portfólio.

## Screenshots (todas nesta pasta)
Primeira tela e página inteira: `celular-00-primeira-tela.jpg`, `celular-99-pagina-inteira.jpg`, `computador-00-primeira-tela.jpg`, `computador-99-pagina-inteira.jpg`.
Problemas e estados: `celular-01-fundo-topo.jpg`, `celular-02-menu-aberto.jpg`, `celular-03-dock.jpg`, `celular-04-formulario.jpg`, `celular-05-formulario-fim.jpg`, `celular-06-avaliacoes.jpg`, `celular-07-loja.jpg`, `computador-01-nav-fora-do-eixo.jpg`, `computador-02-barra-fixa.jpg`, `computador-03-servicos-dock.jpg`, `computador-04-avaliacoes-lista.jpg`, `computador-05-formulario-botao.jpg`, `computador-06-passos.jpg`, `computador-07-duvidas.jpg`, `computador-08-duvidas-hifen.jpg`, `computador-09-rodape-colunas.jpg`, `computador-10-foco.jpg` (foco marinho OK), `computador-11-chip-foco.jpg` (foco do chip OK), `w1024-01-barra-fixa-apertada.jpg`, `w1280x720-01-primeira-tela.jpg`, `w768-01-cards-linha2.jpg`.
