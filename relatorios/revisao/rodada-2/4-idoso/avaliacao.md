# Avaliação: senhor de 68 anos (rodada 2)

**Persona:** aposentado de Uberaba com piscina na chácara. Usa o celular para o WhatsApp e pouco mais. Usa óculos de leitura, tem a mão um pouco trêmula e às vezes aumenta a letra do celular. Prefere **ligar**. Abriu o link que o neto mandou.

**Como testei:** Playwright em http://127.0.0.1:8080/, com a versão nova do site.
- Celular 390×844 com toque, também com letra em 125% e 150% (`html{font-size}`).
- Computador 1440×900, também com zoom de 125% (1152×720, escala 1,25) e 150% (960×600, escala 1,5).
- Fontes medidas com `getComputedStyle` em 121 textos. Contraste pela fórmula WCAG, compondo a cor de fundo real. No topo, onde o texto fica sobre a foto, medi pixel a pixel na captura sem texto.
- Alvos medidos com `getBoundingClientRect`, incluindo a distância até o vizinho.
- Testei o menu e o orçamento, capturando o endereço wa.me gerado.
- Registrei quando a barra de baixo aparece e some, rolando de 100 em 100 px.

## Nota: 8/10

O site mudou de verdade para ele. Agora existe **"Ligar" fixo no topo de todas as telas**, "Ligar (34) 99181-0005" escrito na primeira tela e uma barra com "Ligar" e "WhatsApp" embaixo no celular. A letra mínima é de 16px, nada pisca e o orçamento virou botões grandes com perguntas claras. Ele conseguiria ligar e indicaria a loja.

Ainda há ressalvas, por isso não dou 9:
- Com a letra em 150%, o botão "WhatsApp" da barra de baixo sai da tela.
- No computador com zoom de 150%, o topo mostra só "Ligar", sem o número, e "Ligar" num computador não faz ligação.
- Aparece texto por trás da barra de baixo.
- A barra de baixo aparece e some quatro vezes ao rolar.

## O que melhorou e funciona bem

- **Ligar em todo lugar:** 6 links `tel:`, no topo fixo, na primeira tela, no menu, em "Loja e contato", no rodapé e na barra de baixo ([celular-01](celular-01-primeira-tela.jpg), [celular-04](celular-04-barra-de-baixo-ligar-whatsapp.jpg), [celular-03](celular-03-menu-aberto.jpg)). O número aparece escrito no botão grande da primeira tela (358×56 px).
- **Letra:** nenhum dos 121 textos medidos tem menos de 16px, e o corpo tem 18px. O pior contraste é 6,9:1. No topo, sobre a foto, o pior pixel ainda dá 9,0:1 no texto de apoio e 12,2:1 no título.
- **Alvos de toque:** todos têm pelo menos 44 px. Os botões medem 56 px, os itens do menu 56 px, as opções do orçamento 52 px com 8 px de espaço, os telefones nas dúvidas 138×46 e as linhas do rodapé 44 px ([celular-08](celular-08-rodape-alvos.jpg)).
- **Nada se mexe sozinho:** não há `@keyframes` nem `setInterval`. Os elogios viraram uma lista parada, com tique ([celular-05](celular-05-avaliacoes-lista-parada.jpg)).
- **Orçamento claro:** perguntas visíveis ("O que você precisa?", "É para:" ou "Em quê?"), opções em botões e uma caixa "Mensagem que vai para o WhatsApp" ([celular-06](celular-06-orcamento-escolhas.jpg)). Testei e a mensagem enviada é idêntica à da tela: "Olá, Pool House! Vim pelo site e preciso de manutenção na minha piscina. / Meu nome: José / A água está verde."
- **"Loja e contato":** endereço grande, horário em tabela, o aviso "Loja fechada agora. Abre segunda às 8h. Você pode deixar sua mensagem no WhatsApp." e os botões WhatsApp, Ligar e Como chegar ([celular-07](celular-07-loja-e-contato.jpg)).
- **Sem rolagem lateral** em nenhum dos seis modos. Com letra em 150%, o menu cabe na tela sem precisar rolar ([celular-letra150-03](celular-letra150-03-menu-aberto.jpg)), e o orçamento quebra as opções em linhas sem estourar ([celular-letra150-04](celular-letra150-04-orcamento.jpg)).
- **Computador:** número e WhatsApp no topo e os dois botões na primeira tela, também com zoom de 125% ([computador-01](computador-01-primeira-tela.jpg), [computador-zoom125-01](computador-zoom125-01-primeira-tela.jpg)).

## Problemas da rodada 1, um a um

| # | Problema da rodada 1 | Status | Evidência |
|---|---|---|---|
| 1 | CRÍTICO: não dava para ligar | **Corrigido** (6 links `tel:`). Ressalva no computador: ver o problema novo 2 | celular-01, celular-03, celular-04 |
| 2 | Palavras que acendiam sozinhas | **Corrigido**: lista parada | celular-05 |
| 3 | Caixas de escolha pequenas e escondidas | **Corrigido**: opções de 52 px, perguntas visíveis, prévia igual ao envio. Resta um detalhe no contorno (problema 7) | celular-06 |
| 4 | Orçamento estourava com letra em 150% | **Corrigido no orçamento**. Surgiram estouros novos em outros lugares (problemas 1 e 5) | celular-letra150-04 |
| 5 | Letra de 14px no rodapé, notas e legendas | **Corrigido**: mínimo de 16px | celular-08 |
| 6 | Alvos pequenos e colados | **Corrigido**: todos com pelo menos 44 px | celular-08 |
| 7 | Botão principal some com zoom no computador | **Parcial**. Em 125% os dois botões ficam entre 566 e 622 px numa tela de 720, e o número fica no topo. Em 150%, o "Ligar" da primeira tela fica cortado (593–649 em 600) e o topo mostra só "Ligar" (problema 2) | computador-zoom125-01, computador-zoom150-01 |
| 8 | Fotos não mostram piscinas prontas | **Sem mudança**: depende do cliente (lista abaixo) | celular-02 |
| 9 | Cartões que deslizavam um por cima do outro | **Corrigido**: cartões normais | celular-04 |
| 10 | Foto em cortina, blocos subindo, rolagem deslizante | **Parcial**. Cortina e blocos saíram. A rolagem deslizante continua e entrou a barra que aparece e some (problema 4) | celular-10 |
| 11 | Botão flutuante cobria botões | **Corrigido**: a barra some sobre o orçamento, a loja e o rodapé, e no computador não cobre mais o "Como chegar". Surgiu texto aparecendo por trás da barra (problema 3) | computador-04, celular-09 |
| 12 | Endereço era link mas parecia texto | **Corrigido**: o endereço é texto e "Como chegar" é um botão com ícone | celular-07 |

## Problemas que restam (novos ou remanescentes)

### 1. IMPORTANTE: com letra em 150%, o botão "WhatsApp" da barra de baixo sai da tela
- **Onde:** celular com letra aumentada, na barra fixa de baixo, que fica visível durante quase toda a rolagem.
- **O que está errado:** em 100% e 125%, o botão vai de x=170 a 374, respeitando a margem de 16 px. Em 150%, vai de 173 a **391**, numa tela de 390: passa da borda e a ponta arredondada fica cortada ([celular-letra150-02](celular-letra150-02-barra-de-baixo-corta-whatsapp.jpg)). A grade é `1fr 1.4fr`, e o conteúdo do botão (214 px) não cabe na coluna.
- **Por que importa:** ele usa a letra aumentada, e essa barra está na tela o tempo todo. Um botão cortado parece site quebrado, justamente no atalho de contato.
- **Sugestão:** colunas `1fr 1fr` com `min-width: 0` e permissão para quebrar a linha, ou ícone e espaço lateral menores quando a letra for grande. Testar com `html{font-size:150%}`.

### 2. IMPORTANTE: no computador com zoom de 150%, aparece "Ligar" sem o número, e no computador "Ligar" não liga
- **Onde:** computador com zoom de 150% (ou qualquer janela com menos de 1000 px de largura); também o botão "Ligar" de "Loja e contato" no computador a 100%.
- **O que está errado:**
  - Abaixo de 1000 px, o CSS esconde o número do botão do topo (`.bar__call .d { display: none }`), que mostra só "Ligar" ([computador-zoom150-01](computador-zoom150-01-topo-ligar-sem-numero.jpg)).
  - Aparece a barra de baixo "Ligar | WhatsApp", que foi pensada para celular ([computador-zoom150-02](computador-zoom150-02-barra-ligar.jpg)).
  - Num computador, `tel:` não faz ligação: o sistema abre uma janela pedindo um aplicativo, ou não acontece nada.
  - O botão "Ligar" da primeira tela fica cortado no rodapé da tela (593–649 px numa tela de 600).
- **Por que importa:** no computador ele usa zoom de 125% a 150%. Vai clicar em "Ligar", ver uma janela estranha e não saber qual número discar no celular, porque o número não aparece no topo.
- **Sugestão:** mostrar sempre o número junto da palavra ("Ligar (34) 99181-0005") em qualquer largura, inclusive no botão "Ligar" de "Loja e contato". Em telas de computador, apresentar como "Telefone: (34) 99181-0005", sem depender do clique.

### 3. DETALHE: dá para ver texto por trás da barra de baixo
- **Onde:** celular, durante a rolagem (serviços, avaliações e dúvidas).
- **O que está errado:** o fundo da barra é `rgba(8, 26, 44, .96)`, e as letras da página aparecem por trás dos botões ("Pelo WhatsApp (34)…", "que você precisa e…") ([celular-09](celular-09-texto-aparece-atras-da-barra.jpg)).
- **Por que importa:** para quem enxerga pouco, letra fantasma atrás do botão "Ligar" atrapalha a leitura e parece defeito.
- **Sugestão:** fundo 100% opaco (`#081A2C`).

### 4. DETALHE: a barra de baixo aparece e some quatro vezes, e a rolagem ainda desliza
- **Onde:** celular, rolando a página.
- **O que está errado:**
  - A barra aparece aos 700 px (serviços), some aos 4.000 (orçamento), volta aos 6.100 (dúvidas) e some aos 6.800 (loja), sempre deslizando por 0,3 s ([celular-10](celular-10-barra-de-baixo-aparece-e-some.jpg)).
  - O logo do topo aparece aos poucos depois da primeira tela.
  - Tocar num item do menu faz a página deslizar (`scroll-behavior: smooth`) em vez de pular direto.
- **Por que importa:** ele se assusta com coisa que se mexe sem ele mandar e pode achar que o botão "Ligar" de baixo sumiu. O "Ligar" do topo continua fixo, por isso é só um detalhe.
- **Sugestão:** deixar a barra de baixo sempre visível depois da primeira tela, com espaço reservado no fim do orçamento e da loja, ou não usar a barra e confiar no topo. Também tirar o deslize da rolagem.

### 5. DETALHE: com letra em 150%, o horário quebra no meio
- **Onde:** "Loja e contato", celular com letra em 150%.
- **O que está errado:** a coluna das horas fica com 104 px, e "8h às 18h" vira "8h às" numa linha e "18h" na outra. "Segunda a sexta" também quebra ([celular-letra150-05](celular-letra150-05-horario-quebrado.jpg)). Em 100% e 125% não quebra.
- **Por que importa:** "8h às" sozinho numa linha confunde quem lê devagar.
- **Sugestão:** `white-space: nowrap` nas horas, ou dia em cima e hora embaixo quando faltar espaço.

### 6. DETALHE: o botão "Enviar no WhatsApp" fica longe das escolhas
- **Onde:** orçamento, no celular.
- **O que está errado:** entre a primeira opção e o botão "Enviar" há 1.172 px, quase uma tela e meia, ocupada por três campos opcionais e pela prévia ([celular-11](celular-11-orcamento-inteiro.jpg)).
- **Por que importa:** ele escolhe "Manutenção", vê três caixas vazias e pode achar que precisa preencher tudo, ou não achar o botão.
- **Sugestão:** pôr o botão logo depois das duas perguntas e deixar os campos opcionais embaixo, ou atrás de um "Quero escrever mais".

### 7. DETALHE: contorno das opções no limite e "chapéu" em maiúsculas
- **Onde:** orçamento e cartões de serviço.
- **O que está errado:** a borda das opções não marcadas (#8597AB sobre branco) dá **2,99:1**, um pouco abaixo dos 3:1 da WCAG 1.4.11 ([celular-06](celular-06-orcamento-escolhas.jpg)). Os textos pequenos acima dos títulos estão em maiúsculas com espaçamento ("PARA A PISCINA QUE VOCÊ JÁ TEM", "LOJA FÍSICA NO SÃO BENEDITO") ([celular-04](celular-04-barra-de-baixo-ligar-whatsapp.jpg)).
- **Por que importa:** com vista cansada, a borda clara some no branco, e texto todo em maiúsculas é mais lento de ler.
- **Sugestão:** borda um pouco mais escura (por exemplo #6F8399) e o chapéu em letras normais.

### 8. DETALHE: "Piscina com problema? Pedir conserto" abre o WhatsApp sem avisar
- **Onde:** primeira tela ([celular-01](celular-01-primeira-tela.jpg)).
- **O que está errado:** parece um link de página, mas abre o WhatsApp. Não tem ícone nem a palavra "WhatsApp", ao contrário de todos os outros botões.
- **Por que importa:** ele toca esperando ler sobre conserto e cai em outro aplicativo.
- **Sugestão:** "Pedir conserto pelo WhatsApp", com o ícone.

## Depende do cliente (não inventar no site)

- **Confirmar que (34) 99181-0005 atende ligação.** O dado conhecido é o WhatsApp, e o site agora tem 6 botões "Ligar" para esse número. Se ninguém atender, para este senhor isso vira um problema CRÍTICO. Se houver outro número para ligação (fixo), pedir.
- **Fotos reais das obras.** Os cartões e o fundo do topo ainda são texturas ilustrativas, e o rodapé avisa "Imagens ilustrativas".
- **Número de avaliações no Google** (hoje aparece só "5,0").

## Medições (resumo)

| Item | Celular 100% | Letra 150% | Computador | Zoom 150% |
|---|---|---|---|---|
| Menor fonte | 16px | 24px | 16px | 16px (×1,5 na tela) |
| Pior contraste | 6,9:1 (chapéu) | igual | igual | igual |
| Texto sobre a foto do topo | pior pixel 9,0:1 | — | 9,2:1 | — |
| Menor alvo de toque | 44 px de altura | 44 px | 44 px | 44 px |
| Botão "WhatsApp" da barra de baixo | x 170–374 | **x 173–391 (passa da tela)** | — | barra aparece |
| "Ligar" com o número escrito no topo | não ("Ligar") | não | **sim** | **não** |
| Rolagem lateral | nenhuma | nenhuma | nenhuma | nenhuma |
