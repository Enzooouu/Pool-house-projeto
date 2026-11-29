# Avaliação, rodada 3 (final): persona 3, dono de piscina com problema (manutenção e conserto)

**Quem sou:** a mesma persona das rodadas anteriores. A bomba parou, a água está ficando verde e tenho churrasco no fim de semana. Uso o celular com pressa e o dedo molhado, e depois o computador no trabalho para ver o endereço e comprar produto.
**Como testei:** domingo, 29/11/2026, às 0h29 (horário de Brasília), com a loja fechada. Usei http://127.0.0.1:8080/ com Playwright, nas telas de 390×844 e 390×700 (tamanho de um celular real, descontadas as barras do navegador) e de 1440×900. Para ver o aviso do topo com a loja aberta, simulei o relógio em segunda às 10h e sábado às 11h.

## Nota: 7,5/10 (rodada 1: 4, rodada 2: 7)

O caminho para pedir conserto ficou muito bom:
- **Na primeira tela**, mesmo no celular real de 700px, já aparecem o subtítulo "para a piscina que você já tem: … manutenção, conserto" e o botão "Manutenção ou conserto".
- **"Ligar" está sempre à mão**: na barra do topo e, depois de rolar, na barra de baixo.
- **As mensagens genéricas** agora dizem "quero falar com vocês".
- **O formulário de conserto** manda a mensagem completa.

Não dou mais porque o topo deixou de avisar quando a loja está fechada, e é justamente nessa hora que a minha persona procura ajuda. Também falta corrigir dois pontos novos que custam caro: no celular, o "WhatsApp" da barra de baixo fica colado no "Enviar no WhatsApp" do formulário; no computador, o telefone some da barra no meio da página. Por fim, as respostas que só o cliente pode dar continuam faltando (urgência, o que consertam, o que a loja vende).

## Cronômetro (rodada 3)

| Pergunta | Caminho e tempo | Resultado |
|---|---|---|
| Fazem conserto na piscina que já existe? | **0 rolagens, cerca de 3 s**, também a 700px. O subtítulo diz "Para o seu projeto novo e para a piscina que você já tem: … manutenção, conserto" e o botão "Manutenção ou conserto" fica entre 609 e 665px. | Claro. |
| WhatsApp com mensagem do MEU problema | **2 toques e cerca de 5 s:** "Manutenção ou conserto" leva ao card (o botão "Pedir manutenção" fica entre 393 e 449px, visível também a 700px), e "Pedir manutenção" manda *"minha piscina precisa de manutenção ou conserto."* Pelo formulário: Menu → Pedir orçamento, toque em "Conserto", digitar, 1 rolagem e Enviar. São cerca de 4 toques mais a digitação (~40 s), e sai *"preciso de conserto (assistência técnica) na minha piscina. / Bairro ou cidade: … / A bomba parou…"* (conferi a URL: as quebras de linha chegam certas). | Serve. Na rodada 2 era 1 toque com um link discreto; agora são 2 toques com um botão bem visível. |
| Dá para ligar? | **1 toque.** "Ligar" fica na barra do topo e, depois de rolar, na barra de baixo. No total são 6 links `tel:`. | OK. |
| Atendem hoje? A loja está aberta? | **Com a loja fechada, o topo não diz nada** (o aviso fica escondido). Pelo Menu → Loja e contato (2 toques) aparece "Loja fechada agora. Abre amanhã às 8h. Você pode deixar sua mensagem no WhatsApp." Com a loja aberta, o topo mostra "Loja aberta agora, até 18h", mas na altura de 779px, ou seja, abaixo da tela real de 700px. | Piorou para quem procura à noite ou no fim de semana (problema 1). |
| Atendem no meu bairro? | Pelo campo "Bairro ou cidade" do formulário, ou pela FAQ ("Uberaba e região"). | Igual à rodada 2. |
| Vendem cloro e peças? | O card "Loja de equipamentos" fica a cerca de 2,8 telas e agora mostra endereço e horário. "Perguntar na loja" manda "quero saber se vocês têm um produto na loja". | Continua sem dizer o que a loja vende (depende do cliente). |
| Computador: endereço | **1 clique** em "Loja e contato": endereço, horário, aviso, WhatsApp, Ligar e Como chegar cabem na tela (Como chegar fica entre 808 e 864px de 900). | Corrigido. |

A página no celular tem 9.400px (11,1 telas). As fotos ilustrativas saíram e os cards agora usam ícones. Não há rolagem lateral nem erros no console.

## Status dos problemas da rodada 2

| # | Problema (rodada 2) | Status | Evidência |
|---|---|---|---|
| 1 | IMPORTANTE: no celular real, o pedido de conserto e o aviso de aberto/fechado ficavam abaixo da primeira tela | **Parcial.** O botão "Manutenção ou conserto" agora aparece a 700px. O aviso piorou: some do topo quando a loja está fechada e, aberta, fica a 779px (veja o problema 1 abaixo). | `celular-700-01-primeira-tela.jpg`, `celular-16-topo-fechado-sem-aviso.jpg`, `celular-14-topo-aberto-seg-10h-844.jpg` |
| 2 | DETALHE: os atalhos mandavam "quero pedir um orçamento" | **Corrigido.** Barra, menu, barra de baixo, "Loja e contato" e rodapé agora mandam "quero falar com vocês". Só o botão "Pedir orçamento no WhatsApp" fala em orçamento, e o texto dele diz isso. | registro das URLs |
| 3 | DETALHE: card da loja vago | **Parcial.** A logo saiu e entraram um ícone, o endereço e o horário. A mensagem continua "um produto", e o card não leva à opção "Produto da loja" do formulário (veja o problema 4). | `celular-05-card-loja.jpg` |
| 4 | DETALHE: a seção de orçamento falava de obra e o menu caía antes do formulário | **Parcial.** O formulário agora vem logo depois do título, e os passos foram para baixo dele. O texto continua de obra (veja o problema 5). | `celular-06-orcamento-topo.jpg`, `celular-08-como-funciona.jpg` |
| 5 | DETALHE: texto aparecia através do botão "Ligar" da barra de baixo | **Corrigido.** A barra e o botão agora têm fundo sólido. | `celular-04-barra-fixa-e-dock.jpg` |
| 6 | DETALHE: nenhum atalho levava à manutenção | **Corrigido.** O menu tem "Manutenção e conserto" e o topo tem o botão "Manutenção ou conserto". | `celular-03-menu-aberto.jpg` |
| 7 | DETALHE: no computador, "Como chegar" ficava cortado e o botão flutuante encostava no texto | **Corrigido.** Tudo cabe na tela, e a 1440px o botão flutuante não aparece. | `computador-05-loja-contato.jpg` |

## Problemas (novos e restantes, só a parte que cabe ao site)

### 1. IMPORTANTE: com a loja fechada, o topo não avisa nada; com ela aberta, o aviso fica abaixo da tela real.
- **Onde:** topo, no celular (e também no computador).
- **O que está errado:** o script agora esconde o aviso do topo quando a loja está fechada (`if (inHero && !open) return;`). Testei no domingo às 0h29, no domingo às 10h, no sábado às 15h e na segunda às 7h: nos quatro casos o topo não mostra nada, e o aviso "Loja fechada agora… Você pode deixar sua mensagem no WhatsApp" só aparece em "Loja e contato", a cerca de 8,5 telas. Com a loja aberta (segunda às 10h), o aviso aparece, mas a 779px, fora da tela de 700px.
- **Por que importa:** a minha persona procura ajuda justamente no sábado à tarde, no domingo ou à noite. O topo oferece "Ligar (34) 99181-0005" sem avisar que a loja está fechada. Eu ligo, ninguém atende, e passo para o concorrente. Se eu soubesse, mandaria o WhatsApp e esperaria a resposta de segunda.
- **Screenshots:** `celular-16-topo-fechado-sem-aviso.jpg` (domingo, 0h29), `celular-14-topo-aberto-seg-10h-844.jpg` (segunda, 10h), `celular-12-topo-loja-aberta-seg-10h.jpg` (o mesmo horário a 700px, aviso fora da tela)
- **Sugestão:** voltar a mostrar no topo o aviso de loja fechada, com o mesmo texto de "Loja e contato" ("Loja fechada agora. Abre segunda às 8h. Você pode deixar sua mensagem no WhatsApp"). Colocar o aviso logo abaixo dos dois botões, antes da nota do Google e do "Ligar", para caber nos 700px.

### 2. IMPORTANTE: no formulário, o "WhatsApp" da barra de baixo fica a 32px do "Enviar no WhatsApp" e descarta o que eu digitei.
- **Onde:** celular, no fim do formulário de orçamento.
- **O que está errado:** na rodada 2, a barra de baixo sumia quando o formulário estava na tela. Agora ela só some em "Loja e contato" e no rodapé. Com o formulário preenchido, aparecem dois botões azuis iguais, com o mesmo ícone: "Enviar no WhatsApp" (de 700 a 756px) e, 32px abaixo, o "WhatsApp" da barra de baixo (de 788 a 836px). Se eu tocar no de baixo, a mensagem enviada é *"quero falar com vocês."*, sem o conserto, sem o bairro e sem a descrição que acabei de digitar.
- **Por que importa:** o formulário é o melhor caminho para quem quer explicar o problema. Com o dedo molhado, o erro de toque é provável. Dá para voltar e tocar no botão certo, mas é exatamente o tipo de tropeço que me faz desistir.
- **Screenshots:** `celular-13-enviar-e-whatsapp-da-barra.jpg`, `celular-07-formulario-conserto.jpg`
- **Sugestão:** voltar a incluir o formulário (`#orcamento form`) na lista do que esconde a barra de baixo, como era na rodada 2. Outra opção: enquanto o formulário estiver na tela, fazer o WhatsApp da barra enviar a mensagem que está sendo montada.

### 3. DETALHE (bug): no computador, o telefone some da barra no meio da página.
- **Onde:** computador, 1440px.
- **O que está errado:** a regra `.js .bar.dock-on .bar__call { visibility: hidden; }` esconde o telefone da barra quando a barra de baixo está "ligada". Só que, a partir de 1280px, a barra de baixo nem aparece (`.dock { display: none; }`). Resultado: de 900 até cerca de 4.000px de rolagem (serviços, avaliações, orçamento e dúvidas), não há nenhum telefone na tela. Medi em 8 posições: em 4 delas, zero links `tel:` visíveis. Sobra um vão vazio onde o botão estava.
- **Por que importa:** no trabalho, eu ligaria do celular olhando o número na tela. Ele está no topo, em "Loja e contato" e no rodapé, mas some exatamente no meio da página.
- **Screenshots:** `computador-08-barra-sem-telefone.jpg` (comparar com `computador-01-primeira-tela.jpg` e `computador-05-loja-contato.jpg`)
- **Sugestão:** só esconder `.bar__call` abaixo de 1280px (pôr a regra dentro de uma media query), ou só aplicar `dock-on` quando a barra de baixo estiver visível.

### 4. DETALHE: o botão da loja ainda pergunta por "um produto".
- **Onde:** card "Loja de equipamentos".
- **O que está errado:** a mensagem pronta é *"quero saber se vocês têm um produto na loja."*, sem espaço para dizer qual. A opção "Produto da loja" do formulário pergunta "Qual produto você procura?", mas o card não leva até ela.
- **Por que importa:** no computador, eu quero saber se compro lá o produto para a água. A mensagem vaga obriga a mais uma troca de mensagens.
- **Screenshots:** `celular-05-card-loja.jpg`, `computador-06-card-loja.jpg`
- **Sugestão:** terminar a mensagem com "O produto que procuro é: ", ou fazer o botão levar ao formulário com "Produto da loja" já marcado.

### 5. DETALHE: a seção "Peça seu orçamento" continua com texto de obra.
- **Onde:** seção de orçamento, nos passos de "Como funciona".
- **O que está errado:** o título continua "Peça seu orçamento" e os passos dizem "manda fotos e medidas da área ou da piscina" e "a equipe responde com o orçamento e o prazo de cada etapa". Isso serve para obra, não para conserto.
- **Por que importa:** quem quer conserto lê "medidas da área" e "etapas" e fica em dúvida se aquele é o lugar certo.
- **Screenshots:** `celular-08-como-funciona.jpg`, `computador-03-orcamento-conserto.jpg`
- **Sugestão:** usar passos que sirvam para os dois casos ("manda fotos do local ou do problema", "a equipe responde com o orçamento e o prazo") e um título como "Peça orçamento ou conserto".

### 6. DETALHE: o horário no card da loja quebra no meio.
- **Onde:** card "Loja de equipamentos", no celular.
- **O que está errado:** a linha "Segunda a sexta, 8h às 18h · Sábado, 8h às 12h" quebra em "Sábado, 8h" / "às 12h".
- **Por que importa:** de relance, dá para ler "Sábado, 8h" como o horário inteiro. É pequeno, mas é justamente o horário de sábado que me interessa.
- **Screenshots:** `celular-15-loja-horario-quebrado.jpg`
- **Sugestão:** pôr cada dia numa linha, ou envolver cada horário com `.nw` (sem quebra).

## Depende do cliente (não pode ser inventado; a nota não desconta)

1. **Atendem urgência ou no fim de semana? Alguém atende o telefone ou o WhatsApp fora do horário?** É a minha pergunta principal, e o site ainda não responde.
2. **O (34) 99181-0005 recebe ligação?** São 6 botões "Ligar" apontando para ele.
3. **Atendem piscina construída por outra empresa?** O subtítulo ("para a piscina que você já tem") e a FAQ ("Sim") vão ser lidos como sim. É preciso confirmar.
4. **O que a assistência conserta.** "Bomba", "aquecedor", "filtro" e "água verde" aparecem zero vezes na página.
5. **Como funciona a visita técnica:** se é cobrada, qual o prazo e qual a garantia.
6. **O que a loja vende** (categorias, marcas que podem ser citadas) e se reserva ou entrega.
7. **Quais bairros e cidades da região atendem.**

## Comparação

Hoje o site cobre o básico dos bons sites de assistência técnica: ligar com um toque numa barra fixa, botão de conserto na primeira tela, WhatsApp com mensagem sobre o defeito, formulário que pergunta o problema e o bairro, horário e endereço a 1 clique. A diferença para um site de assistência de primeira linha está em dois pontos. O primeiro é a honestidade sobre o horário no topo: os melhores dizem "fechado agora, deixe mensagem e respondemos às 8h", em vez de esconder. O segundo é o conteúdo que só o cliente pode fornecer (o que consertam, a regra de urgência, a visita e a loja).

## Screenshots (pasta `relatorios/revisao/rodada-3/3-manutencao/`)

- **Celular, topo:** `celular-00-pagina-inteira.jpg`, `celular-01-primeira-tela.jpg`, `celular-700-01-primeira-tela.jpg`, `celular-700-02-apos-tocar-manutencao.jpg`, `celular-02-apos-tocar-manutencao.jpg`
- **Celular, aviso de aberto/fechado no topo:** `celular-12-topo-loja-aberta-seg-10h.jpg`, `celular-14-topo-aberto-seg-10h-844.jpg`, `celular-16-topo-fechado-sem-aviso.jpg`
- **Celular, navegação e serviços:** `celular-03-menu-aberto.jpg`, `celular-04-barra-fixa-e-dock.jpg`, `celular-05-card-loja.jpg`, `celular-15-loja-horario-quebrado.jpg`
- **Celular, orçamento:** `celular-06-orcamento-topo.jpg`, `celular-07-formulario-conserto.jpg`, `celular-08-como-funciona.jpg`, `celular-13-enviar-e-whatsapp-da-barra.jpg`
- **Celular, dúvidas, contato e rodapé:** `celular-09-faq.jpg`, `celular-10-loja-contato.jpg`, `celular-11-rodape.jpg`
- **Computador:** `computador-00-pagina-inteira.jpg`, `computador-01-primeira-tela.jpg`, `computador-02-apos-clicar-manutencao.jpg`, `computador-03-orcamento-conserto.jpg`, `computador-04-faq.jpg`, `computador-05-loja-contato.jpg`, `computador-06-card-loja.jpg`, `computador-07-rodape.jpg`, `computador-08-barra-sem-telefone.jpg`
