# Avaliação, rodada 2: persona 3, dono de piscina com problema (manutenção e conserto)

**Quem sou:** a mesma persona da rodada 1. Tenho piscina em casa em Uberaba, a bomba parou e a água está ficando verde, e tenho churrasco no fim de semana. Abro o site no celular (390px), com pressa e o dedo molhado. Depois, no trabalho, abro no computador (1440px) para ver o endereço e comprar produto.
**Quando testei:** sábado, 28/11/2026, às 19h38 (horário de Brasília), com a loja fechada. Usei http://127.0.0.1:8080/ com Playwright, telas de 390×844 e 1440×900, e conferi também uma área visível de 390×700, que é o que sobra de tela num celular real com as barras do navegador.

## Nota: 7/10 (rodada 1: 4/10)

Agora o site resolve o básico para quem tem problema. Dá para ligar com um toque de qualquer ponto da página. Na primeira tela há o link "Piscina com problema? Pedir conserto", que manda uma mensagem certa. O formulário tem a opção "Conserto", pergunta o bairro e "O que está acontecendo?" e mostra a mensagem exatamente como será enviada. Não dou mais do que 7 por quatro motivos:
- **num celular de verdade**, o link de conserto e o aviso de aberto/fechado ficam abaixo da primeira tela;
- os atalhos mais visíveis ainda mandam "quero pedir um orçamento";
- a parte da loja continua vaga;
- o site ainda não responde à minha pergunta principal ("atendem hoje ou no fim de semana?"). Essa resposta depende do cliente, mas é o que me faria ligar também para outra empresa.

## Cronômetro (rodada 2)

| Pergunta | Caminho e tempo | Rodada 1 | Rodada 2 |
|---|---|---|---|
| Fazem manutenção e conserto, e não só obra? | **0 rolagens, cerca de 3 s.** O subtítulo diz "manutenção, assistência técnica e loja" e, logo abaixo, aparece "Piscina com problema? Pedir conserto". | Só "manutenção" no subtítulo, com cara de pós-obra | Claro. "Conserto" aparece 4 vezes. O card de manutenção diz "Para a piscina que você já tem", e a FAQ responde "Vocês fazem manutenção e conserto na piscina que eu já tenho? Sim". |
| WhatsApp com mensagem do MEU problema | **1 toque** em "Pedir conserto" (0 rolagens a 844px, uma rolagem curta a 700px), cerca de 4 s. A mensagem é *"minha piscina precisa de manutenção ou conserto."* Com detalhes: Menu → Pedir orçamento, 1 rolagem, toque em "Conserto", digitar e Enviar, ou seja, uns 5 toques mais a digitação (40 a 60 s). Sai *"preciso de conserto (assistência técnica) na minha piscina. / Bairro ou cidade: Fabrício / A bomba parou e a água está ficando verde..."*. Conferi a URL enviada: as quebras de linha chegam certas. | 3 rolagens e 1 toque, mensagem genérica | Serve para conserto. |
| Dá para ligar? | **1 toque.** Há 6 links `tel:+5534991810005`: na barra fixa, no topo, no menu, na barra de baixo, em "Loja e contato" e no rodapé. | Impossível | Corrigido. |
| Atendem hoje? A loja está aberta? | O aviso aparece no topo, na última linha da primeira tela (788 a 832px). A 700px de altura, fica fora da tela, e é preciso 1 rolagem. Ele diz "Loja fechada agora. Abre segunda às 8h". Em "Loja e contato", o aviso acrescenta "Você pode deixar sua mensagem no WhatsApp". | Aviso a 10,5 telas do topo | Melhorou. Não há nada sobre urgência ou fim de semana (depende do cliente). |
| Atendem no meu bairro? | O formulário tem o campo "Bairro ou cidade". A FAQ diz "Uberaba e região". | Só na FAQ | Melhorou. Não há lista de bairros (depende do cliente). |
| Vendem cloro e peças? | O card "Loja de equipamentos" fica a cerca de 3,5 telas e tem o botão "Perguntar na loja". O formulário tem a opção "Produto da loja". | Só uma frase na FAQ | Há caminho para perguntar, mas o site não diz **o que** a loja vende. |
| Computador: endereço | **1 clique** em "Loja e contato": aparecem endereço, horário, aviso, WhatsApp, Ligar e Como chegar (este último fica cortado na borda da tela). | 1 clique | OK. |

Página no celular: 9.851px, o equivalente a 11,7 telas. A galeria de fotos ilustrativas saiu. A barra do topo agora fica fixa (com logo, "Ligar" e "Menu"), e a barra de baixo ("Ligar | WhatsApp") aparece depois do topo e some perto do formulário, da seção "Loja e contato" e do rodapé.

## O que melhorou

- **Telefone clicável em toda parte**, inclusive numa barra fixa embaixo no celular (`celular-03-rolagem-1-barra-e-dock.jpg`) e no menu (`celular-02-menu-aberto.jpg`).
- **Um caminho direto para conserto na primeira tela**, com a mensagem certa (`celular-01-primeira-tela.jpg`).
- **O formulário ficou muito melhor.** Tem as opções Manutenção, Conserto e Produto da loja. Escolhendo conserto, a pergunta seguinte vira "Em quê? Piscina / SPA". Há campos de bairro e de "O que está acontecendo?", e a mensagem mostrada na tela é a mesma que vai para o WhatsApp. As frases absurdas da rodada 1 ("assistência técnica para um projeto novo") sumiram: testei as 13 combinações (`celular-09-formulario-conserto.jpg`, `celular-10-formulario-conserto-preenchido.jpg`).
- **O aviso de aberto/fechado subiu para o topo** e continua calculando certo. Em "Loja e contato", ele diz o que fazer fora do horário (`celular-14-loja-contato.jpg`).
- **A manutenção deixou de parecer só pós-obra:** card com "Para a piscina que você já tem" e uma FAQ específica (`celular-04-card-manutencao.jpg`, `celular-12-faq-1.jpg`).
- **Loja:** card próprio, "Loja e contato" no menu e um botão "Perguntar na loja" (`celular-05-card-loja.jpg`).
- Todos os botões de WhatsApp têm o ícone, as áreas de toque têm pelo menos 44px (os números da FAQ passaram de 129×21 para 138×46) e não há rolagem lateral nem erros no console.

## Status dos problemas da rodada 1

| # | Problema (rodada 1) | Status | Evidência |
|---|---|---|---|
| 1 | CRÍTICO: não dava para ligar | **Corrigido.** São 6 links `tel:`, incluindo a barra fixa do topo e a de baixo. | `celular-01`, `celular-03`, `celular-15-loja-botoes.jpg` |
| 2 | CRÍTICO: nada sobre "hoje/fim de semana", e o aviso ficava no fim da página | **Parcialmente corrigido.** O aviso está no topo, mas na última linha: num celular real ele fica abaixo da tela (veja o problema novo 1). "Deixe sua mensagem no WhatsApp" aparece na FAQ e em "Loja e contato", mas não no topo. A política de urgência depende do cliente. | `celular-01`, `celular-18-tela-real-700px.jpg`, `celular-14` |
| 3 | IMPORTANTE: manutenção com cara de pós-obra, sem falar do problema | **Corrigido na parte que cabe ao site:** subtítulo novo, link "Pedir conserto", kicker "Para a piscina que você já tem" e a FAQ "na piscina que eu já tenho? Sim". A lista do que eles consertam depende do cliente. | `celular-04`, `celular-12` |
| 4 | IMPORTANTE: mensagens prontas e formulário ruins | **Corrigido em grande parte.** O formulário, o link do topo, o card de manutenção e o link da FAQ estão bons. Mas a barra fixa de baixo, o botão principal do topo, o "Chamar no WhatsApp" do menu, o WhatsApp da barra (no computador) e o de "Loja e contato" ainda mandam "quero pedir um orçamento" (veja o problema novo 2). | `celular-10`, log da URL enviada |
| 5 | IMPORTANTE: não dava para saber o que a loja vende | **Parcialmente corrigido.** Agora há card, item no menu, opção no formulário e botão "Perguntar na loja". As categorias de produto dependem do cliente. A mensagem do card continua vaga (problema novo 3). | `celular-05`, `computador-03-cards-manutencao-loja.jpg` |
| 6 | IMPORTANTE: caminho longo no celular, menu fraco, barra que não ficava fixa | **Corrigido.** A galeria saiu, a barra do topo e a de baixo ficam fixas, e o menu tem "Pedir orçamento", "Loja e contato", WhatsApp e Ligar. Falta só um atalho para manutenção (problema novo 6). | `celular-02`, `celular-03` |
| 7 | IMPORTANTE: como funciona a assistência (visita, taxa, prazo, garantia) | **Não corrigido. Depende do cliente** (veja a lista abaixo). A FAQ de prazo continua genérica. | `celular-13-faq-2.jpg` |
| 8 | DETALHE: botões de WhatsApp sem ícone | **Corrigido.** | `celular-04`, `celular-05` |
| 9 | DETALHE: botão flutuante cobria conteúdo | **Praticamente corrigido.** No celular, a barra de baixo some onde atrapalharia. No computador, numa varredura de 48 posições de rolagem, o botão encostou em texto só 2 vezes, e só uma de forma visível. Há um detalhe novo na barra de baixo (problema novo 5). | `computador-10-flutuante-cobre-texto-card.jpg` |
| 10 | DETALHE: links do número pequenos | **Corrigido.** Agora 138×46 na FAQ e pelo menos 44px de altura no rodapé. | medição no navegador |

## Problemas novos ou que restam (só a parte que cabe ao site)

### 1. IMPORTANTE: num celular real, "Pedir conserto" e o aviso de aberto/fechado ficam abaixo da primeira tela.
- **Onde:** topo da página, no celular.
- **O que está errado:** a ordem do topo é logo grande, título de 3 linhas sobre "alto padrão", subtítulo, "Pedir orçamento no WhatsApp", "Ligar", **"Piscina com problema? Pedir conserto"** (674 a 718px), nota no Google e **"Loja fechada agora…"** (788 a 832px). Na tela de 390×844 do teste, os dois ainda aparecem, espremidos no fim. Mas num iPhone de 390px com as barras do Safari, sobram uns 660 a 750px de tela: o link de conserto fica cortado e o aviso some (`celular-18-tela-real-700px.jpg`). Além disso, o aviso do topo não traz o "Você pode deixar sua mensagem no WhatsApp" que aparece em "Loja e contato".
- **Por que importa:** são justamente as duas coisas que eu procuro (conserto e se estão abertos). Elas são as últimas do topo e ainda aparecem num link de texto e numa linha cinza.
- **Screenshots:** `celular-18-tela-real-700px.jpg`, `celular-01-primeira-tela.jpg`
- **Sugestão:** sem diminuir a logo, trocar a ordem dentro do topo. Pôr o aviso de aberto/fechado colado nos botões (acima ou abaixo do par WhatsApp/Ligar) e transformar "Piscina com problema? Pedir conserto" num botão ou chip logo abaixo do subtítulo, antes do botão de orçamento. Usar no aviso do topo o mesmo texto completo do aviso de "Loja e contato".

### 2. DETALHE: os atalhos mais usados ainda mandam "quero pedir um orçamento".
- **Onde:** a barra fixa de baixo no celular (o botão que fica sob o dedo o tempo todo), o botão principal do topo, o "Chamar no WhatsApp" do menu, o WhatsApp da barra no computador, o botão grande de "Loja e contato" e o link do rodapé.
- **Por que importa:** depois de ler o card de manutenção, o botão mais à mão é o da barra de baixo, e ele manda "quero pedir um orçamento". Para quem tem defeito, isso vira mais uma troca de mensagens ("orçamento de quê?").
- **Screenshots:** `celular-03-rolagem-1-barra-e-dock.jpg` (URLs conferidas no navegador: a barra de baixo, o topo e o menu mandam todos a mesma frase)
- **Sugestão:** nos atalhos genéricos, usar uma frase neutra ("Vim pelo site e gostaria de falar com a equipe") e deixar a palavra "orçamento" só nos botões de obra, piscina, SPA e automação.

### 3. DETALHE: o card da loja não ajuda a comprar.
- **Onde:** card "Loja de equipamentos" (celular e computador).
- **O que está errado:** a imagem do card é a própria logo (que já aparece no topo, na barra e no rodapé). O texto continua genérico ("equipamentos de qualidade"), e o botão manda *"quero saber se vocês têm um produto na loja"*, sem espaço para dizer qual. Já a opção "Produto da loja" do formulário pergunta "Qual produto você procura?", o que é melhor, mas o card não leva até ela.
- **Por que importa:** no trabalho, eu quero saber se compro lá o produto para deixar a água limpa até o churrasco. Mandar "um produto" obriga a outra troca de mensagens.
- **Screenshots:** `celular-05-card-loja.jpg`, `computador-03-cards-manutencao-loja.jpg`
- **Sugestão:** fazer "Perguntar na loja" levar ao formulário com "Produto da loja" já marcado, ou terminar a mensagem com "O produto que procuro é: " para a pessoa só completar. Trocar a logo por uma foto da fachada ou do balcão quando o cliente enviar.

### 4. DETALHE: a seção "Peça seu orçamento" fala de obra, e o menu cai antes do formulário.
- **Onde:** seção de orçamento. No celular, o formulário começa a 4.772px e a seção a 4.220px.
- **O que está errado:** o título e os 3 passos falam de obra ("mande fotos e medidas da área", "orçamento e o prazo de cada etapa"). O Menu → "Pedir orçamento" leva ao começo da seção, e os botões do formulário só aparecem uma tela abaixo.
- **Por que importa:** quem quer conserto rola uma tela de instruções de obra até chegar ao botão "Conserto".
- **Screenshots:** `celular-07-orcamento-topo.jpg`, `computador-04-orcamento.jpg`
- **Sugestão:** título neutro ("Peça orçamento ou conserto"), passos que sirvam para os dois casos ("mande fotos do local ou do problema") e âncora do menu direto no formulário.

### 5. DETALHE: o texto da página aparece através do botão "Ligar" da barra de baixo.
- **Onde:** barra de baixo no celular. O botão "Ligar" tem fundo transparente e a barra é 96% opaca.
- **O que está errado:** o texto que passa por trás aparece dentro do botão. Por exemplo, "Pós-venda" e "equipamentos de qualidade…" ficam visíveis atrás da palavra "Ligar".
- **Por que importa:** o botão parece sujo e fica um pouco menos legível no sol.
- **Screenshots:** `celular-19-dock-texto-vaza.jpg`, `celular-03-rolagem-1-barra-e-dock.jpg`
- **Sugestão:** dar fundo sólido ao `.dock__call` (a mesma cor da barra) ou deixar a barra 100% opaca.

### 6. DETALHE: nenhum atalho leva direto ao card de manutenção.
- **Onde:** menu (celular) e barra (computador). O card tem `id="manutencao"`, mas nenhum link aponta para ele.
- **Por que importa:** pelo menu, quem procura conserto toca em "Serviços" e ainda rola 1,5 tela até o 3º card.
- **Screenshots:** `celular-02-menu-aberto.jpg`
- **Sugestão:** pôr no menu "Manutenção e conserto" com link para `#manutencao`.

### 7. DETALHE: no computador, "Loja e contato" corta o "Como chegar", e o botão flutuante encosta no texto.
- **Onde:** computador. Depois do clique em "Loja e contato" no menu, o botão "Como chegar" fica cortado na borda de baixo. Rolando pela página, o botão flutuante cobre por um instante o "e" de "conforto e" no card de automação.
- **Por que importa:** "Como chegar" é o que eu vim procurar no computador. O resto é cosmético.
- **Screenshots:** `computador-07-loja-contato.jpg`, `computador-10-flutuante-cobre-texto-card.jpg`
- **Sugestão:** reduzir o espaço acima do título da seção (ou ajustar o `scroll-margin`) para o bloco inteiro caber em 900px, e reservar à direita a largura do botão nos blocos de texto.

## Depende do cliente (não pode ser inventado no site)

Essas perguntas continuam sem resposta para a minha persona. Elas pesam na decisão, mas a nota acima não desconta por não terem sido inventadas.
1. **Atendem urgência ou no fim de semana? Respondem o WhatsApp ou o telefone fora do horário?** Se sim, dizer isso perto do aviso de aberto/fechado e criar no formulário uma pergunta "para quando". Se não, dizer com clareza que respondem na segunda.
2. **O (34) 99181-0005 recebe ligação?** O site agora tem 6 botões "Ligar" para esse número. Se ele for só WhatsApp Business, os botões viram frustração.
3. **Atendem piscina construída por outra empresa?** A FAQ responde "Sim" a "Vocês fazem manutenção e conserto na piscina que eu já tenho?", e quem lê vai entender que sim. Confirmar com o cliente.
4. **O que a assistência resolve** (bomba, filtro, aquecimento, tratamento de água, vazamento…). Ainda não há nenhuma palavra sobre isso: "bomba", "aquecedor", "água verde" e "filtro" aparecem zero vezes.
5. **Como funciona a visita técnica:** se há cobrança, qual o prazo médio e qual a garantia do conserto. Essas são as queixas mais comuns do setor no Reclame Aqui.
6. **O que a loja vende** (categorias, marcas que podem ser citadas), se reserva ou separa pelo WhatsApp e se faz entrega.
7. **Quais bairros e cidades da região atendem.**

## Comparação

Agora o site tem o que os bons sites de assistência técnica têm de básico: ligar com um toque numa barra fixa, WhatsApp com mensagem sobre o defeito, formulário que pergunta o problema e o bairro, e horário com aviso de aberto/fechado. O que ainda falta para chegar ao nível das páginas de reparo das redes americanas (como as páginas de reparo por cidade da [ASP](https://www.asppoolco.com/broken-arrow/tulsa/pool-repairs/)) e das empresas que publicam uma regra clara de atendimento fora do horário (como esta [política de emergência de uma empresa de Long Beach](https://adamspoolandspa-website.pages.dev/emergency-service-policy/)) é o conteúdo que só o cliente pode dar: a lista de problemas que resolvem, a regra para urgência e fim de semana, como funciona a visita e o que a loja vende.

## Screenshots (pasta `relatorios/revisao/rodada-2/3-manutencao/`)

- **Celular, página e navegação:** `celular-00-pagina-inteira.jpg`, `celular-01-primeira-tela.jpg`, `celular-02-menu-aberto.jpg`, `celular-03-rolagem-1-barra-e-dock.jpg`, `celular-17-menu-para-loja.jpg`, `celular-18-tela-real-700px.jpg`
- **Celular, cards e avaliações:** `celular-04-card-manutencao.jpg`, `celular-05-card-loja.jpg`, `celular-06-avaliacoes.jpg`
- **Celular, orçamento:** `celular-07-orcamento-topo.jpg`, `celular-08-formulario-padrao.jpg`, `celular-09-formulario-conserto.jpg`, `celular-10-formulario-conserto-preenchido.jpg`, `celular-11-formulario-loja.jpg`
- **Celular, dúvidas, contato e rodapé:** `celular-12-faq-1.jpg`, `celular-13-faq-2.jpg`, `celular-14-loja-contato.jpg`, `celular-15-loja-botoes.jpg`, `celular-16-rodape.jpg`, `celular-19-dock-texto-vaza.jpg`
- **Computador, página e serviços:** `computador-00-pagina-inteira.jpg`, `computador-01-primeira-tela.jpg`, `computador-02-servicos.jpg`, `computador-03-cards-manutencao-loja.jpg`
- **Computador, orçamento e dúvidas:** `computador-04-orcamento.jpg`, `computador-05-formulario-conserto.jpg`, `computador-06-faq.jpg`
- **Computador, contato, rodapé e sobreposições:** `computador-07-loja-contato.jpg`, `computador-08-rodape.jpg`, `computador-09-meio-barra-fixa.jpg`, `computador-10-flutuante-cobre-texto-card.jpg`, `computador-11-flutuante-cobre-faq.jpg`
