# Avaliação: persona 3, dono de piscina com problema (manutenção e conserto)

**Quem sou:** tenho piscina em casa em Uberaba. A bomba parou e a água está ficando verde, e tenho churrasco no fim de semana. Abro o site no celular (390px), com pressa e o dedo molhado. Depois, no trabalho, abro no computador (1440px) para ver o endereço e comprar produto.
**Quando testei:** sábado, 28/11/2026, às 15h17 (horário de Brasília). Servidor local http://127.0.0.1:8080/ e Playwright com rolagem gradual.

## Nota: 4/10

Mandar uma mensagem leva um toque. Resolver o meu problema, não. Não há telefone para ligar. Nada diz se eles atendem com urgência ou no fim de semana. A informação "Fechado, abre segunda" só aparece a 10 telas do topo, e o site nunca fala do meu problema (bomba, água verde, aquecedor). Também não fica claro se eles atendem piscina que outra empresa construiu. Com piscina verde num sábado à tarde, eu mandaria um "oi" no WhatsApp e, em paralelo, ligaria para outro piscineiro.

## Cronômetro (celular 390px, depois computador 1440px)

| Pergunta | Caminho e tempo estimado | O que encontrei |
|---|---|---|
| Fazem manutenção e conserto, e não só construção? | 0 rolagens e cerca de 5 s, se eu ler o subtítulo. Um bloco só de manutenção aparece depois de umas 3 rolagens (2,6 telas), em cerca de 12 s. | O título fala de "Piscinas e SPA de alto padrão", ou seja, de construção. "Manutenção e assistência técnica" aparece no subtítulo e no 3º card. As palavras "conserto", "bomba", "aquecedor", "água verde", "produto" e "cloro" não aparecem nenhuma vez na página (busquei no texto). |
| Abrir o WhatsApp com uma mensagem sobre o MEU problema | **1 toque** no botão flutuante (cerca de 3 s), que manda *"quero pedir um orçamento"*, uma frase genérica. **3 rolagens e 1 toque** em "Pedir manutenção" (cerca de 15 s), que manda *"preciso de manutenção ou assistência técnica para a minha piscina"*. Pelo **formulário**, são umas 7 rolagens e 5 toques (cerca de 40 s), e a mensagem sai *"quero um orçamento de manutenção de piscina para uma piscina que já tenho."* | Nenhuma mensagem fala de defeito ou de urgência, nem pede foto ou bairro. A melhor delas é a do card, que serve só em parte. |
| Atendem hoje? A loja está aberta? | O aviso de aberto/fechado fica a 10,5 telas do topo (umas 10 rolagens, cerca de 40 s). Pelo Menu → Onde estamos, são 2 toques e mais uma rolagem. | Aparece "Fechado. Abre segunda às 8h" (o cálculo está certo: testei 6 horários). O site não diz nada sobre plantão, urgência ou se respondem o WhatsApp fora do horário. |
| Atendem no meu bairro? | Menu → Dúvidas (2 toques) e mais 1 rolagem | "Uberaba e região". Serve para mim, mas fica escondido na FAQ. |
| Dá para ligar? | **Não.** Não existe nenhum link `tel:` na página. | Todos os lugares onde aparece "(34) 99181-0005" abrem o WhatsApp. |
| Vendem cloro e peças? | A única pista fica a cerca de 9 telas, na FAQ | Só diz "você também encontra equipamentos de qualidade". Nada sobre produtos químicos, peças ou entrega. |
| Computador: endereço da loja | **1 clique** em "Onde estamos" no menu do topo | Funciona: mostra endereço, horário, o aviso de fechado e o botão "Como chegar". |
| Computador: comprar um produto | Sem caminho | Não dá para saber o que a loja vende. Eu teria que perguntar no WhatsApp. |

## O que funcionou bem

- **WhatsApp a um toque o tempo todo:** o botão flutuante tem 60×60 px no celular e o rótulo "WhatsApp" no computador, e não some (`celular-01-primeira-tela.jpg`).
- **O card "Manutenção e assistência técnica"** existe e tem um botão próprio. A mensagem pronta dele cita manutenção e "a minha piscina" (`celular-05-card-manutencao.jpg`).
- **O aviso "Aberto agora / Fechado. Abre segunda às 8h"** calcula certo no fuso de Brasília. Testei sábado 11h50, sábado 15h17, domingo, segunda às 7h, quarta ao meio-dia e sexta às 18h30.
- **No computador, o endereço fica a 1 clique.** O bloco "Onde estamos" é grande e legível e tem "Como chegar" (`computador-05-onde-estamos.jpg`). O rodapé repete endereço, WhatsApp e horário.
- Não há rolagem lateral (largura de 390px no celular), o texto é legível e não houve erro no console.

## Problemas

### 1. CRÍTICO: não dá para ligar. Não existe nenhum telefone clicável.
- **Onde:** celular e computador, em todo o site (topo, menu, FAQ, "Onde estamos", rodapé).
- **O que está errado:** a página não tem nenhum `href="tel:..."` (conferido no código e no navegador). O número aparece em 4 lugares e todos abrem o wa.me. Na faixa azul "WhatsApp (34) 99181-0005" de "Onde estamos" e no rodapé, o número parece um telefone, mas tocar nele abre o WhatsApp. O menu também não tem "Ligar".
- **Por que importa:** com urgência, eu quero ouvir alguém dizer "passo aí hoje". Mensagem de WhatsApp sem resposta num sábado à tarde é o motivo número 1 para eu ligar para o concorrente.
- **Screenshots:** `celular-02-menu-aberto.jpg`, `celular-13-status-fechado.jpg`, `celular-14-rodape.jpg`
- **Sugestão:** perguntar ao cliente se o (34) 99181-0005 recebe ligação ou se é só WhatsApp Business, e se existe um fixo da loja. Se o número recebe ligação, pôr um "Ligar" (`tel:+5534991810005`) ao lado de cada WhatsApp: no menu, em "Onde estamos" e no rodapé. No celular, vale também uma barra fixa embaixo com "Ligar | WhatsApp". Não inventar outro número.

### 2. CRÍTICO: nada responde "vocês resolvem hoje ou neste fim de semana?", e o aviso de aberto/fechado fica no fim da página.
- **Onde:** celular, na seção "Onde estamos" (a 8.850px do topo, ou 10,5 telas). Na FAQ, "Qual é o prazo de um serviço?" responde só "Depende...".
- **O que está errado:** no sábado às 15h17, o aviso diz "Fechado. Abre segunda às 8h", e quem está com pressa só descobre isso depois de rolar a página inteira. O site não diz se há atendimento de urgência, se o técnico trabalha em horário diferente da loja nem se o WhatsApp é respondido quando a loja está fechada. A FAQ de prazo fala de obra e de orçamento, não de visita técnica.
- **Por que importa:** é exatamente a minha decisão. Se eu soubesse em 5 segundos que não atendem no fim de semana, ainda mandaria mensagem para segunda e ligaria para outro hoje. Sem saber, fico esperando resposta e perco o churrasco.
- **Screenshots:** `celular-13-status-fechado.jpg`, `celular-12-onde-estamos.jpg`, `celular-07-formulario-padrao.jpg` (FAQ de prazo ao fundo)
- **Sugestão:** subir o aviso de aberto/fechado para perto do botão do topo e do card de manutenção (o script já existe, é só reaproveitar). Perguntar ao cliente como funciona a assistência fora do horário: se há plantão, se respondem no WhatsApp, em quanto tempo costumam visitar. Depois, escrever isso numa frase curta no card de manutenção e criar uma FAQ "Atendem com urgência / no fim de semana?". Se não atendem, dizer isso com clareza também ("mensagens de sábado à tarde e domingo são respondidas na segunda a partir das 8h").

### 3. IMPORTANTE: a manutenção parece serviço de pós-obra, e os problemas reais nunca são citados.
- **Onde:** primeira tela (celular e computador), card 3 de Serviços e FAQ.
- **O que está errado:** o título só fala de "Piscinas e SPA de alto padrão". O subtítulo diz "manutenção e assistência técnica **com a mesma equipe, até o pós-venda**", e a FAQ pergunta "Vocês cuidam da piscina **depois da obra**?". Tudo isso sugere que a manutenção é para quem construiu com eles. Em nenhum lugar o site diz que atende piscina feita por outra empresa. O card de manutenção só repete elogios ("pontualidade, responsabilidade e o pós-venda") e não diz **o que** eles consertam. Bomba, filtro, aquecedor, água verde ou turva e vazamento: zero menções.
- **Por que importa:** ao bater o olho, concluo que é uma construtora de piscina de luxo e que não é para mim. Quem tem problema procura pelas palavras do problema, e não encontra nenhuma.
- **Screenshots:** `celular-17-titulo-construcao.jpg`, `celular-05-card-manutencao.jpg`, `celular-11-faq-loja-equipamentos.jpg`, `computador-03-card-manutencao.jpg`
- **Sugestão:** pedir ao cliente (a) a lista do que a assistência resolve e (b) se atendem piscina construída por outra empresa. Com essas respostas, pôr no card de manutenção uma lista curta com os problemas confirmados e criar uma FAQ "Vocês atendem piscina que não foi feita pela Pool House?". Na primeira tela, acrescentar um segundo botão ou link, "Minha piscina está com problema", que leve direto ao card ou abra o WhatsApp com a mensagem de manutenção.

### 4. IMPORTANTE: as mensagens prontas não servem para conserto, e o formulário monta frases erradas.
- **Onde:** botão flutuante, botão do topo, menu, faixa de WhatsApp em "Onde estamos" e o formulário "Peça seu orçamento".
- **O que está errado:**
  - Os caminhos mais rápidos (flutuante, topo, menu, "Onde estamos") mandam todos *"quero pedir um orçamento"*. Para quem tem defeito, essa mensagem é genérica e fala de "orçamento" quando o problema é conserto.
  - No formulário, a segunda pergunta começa em "um projeto novo". Isso permite mandar *"orçamento de assistência técnica para um projeto novo"* e *"orçamento de manutenção de piscina para um projeto novo"*, que não fazem sentido. E a combinação certa repete a palavra: *"orçamento de manutenção de piscina para uma piscina que já tenho"*. A frase na tela ("Quero um orçamento de manutenção para a piscina que já tenho") também é diferente da que é enviada ("Vim pelo site e quero um orçamento de manutenção **de piscina** para **uma** piscina...").
  - O formulário não tem como dizer qual é o defeito, para quando preciso nem o bairro, e não pede foto ou vídeo do problema.
- **Por que importa:** cada mensagem genérica vira mais uma troca de perguntas ("qual o problema?", "onde fica?") antes de alguém sair para atender. Para mim, isso é tempo perdido.
- **Screenshots:** `celular-08-formulario-manutencao.jpg`, `celular-09-formulario-assistencia-projeto-novo.jpg`, `computador-07-formulario.jpg`
- **Sugestão:** quando o serviço escolhido for manutenção ou assistência técnica, esconder "um projeto novo" e trocar a segunda pergunta por "qual é o problema" (com as opções confirmadas pelo cliente, mais "outro") e "para quando" (o quanto antes / esta semana). Tirar o "de piscina" duplicado. Terminar a mensagem com "Posso mandar foto/vídeo e o meu bairro". O FAQ "Como peço um orçamento?" já recomenda enviar fotos, então isso não inventa nada. O botão flutuante pode abrir uma mensagem neutra, como "Vim pelo site e preciso de ajuda com a minha piscina", em vez de "orçamento".

### 5. IMPORTANTE: não dá para saber o que a loja vende (cloro, peças, produtos).
- **Onde:** computador e celular. A única pista fica na FAQ "Quais serviços a Pool House faz?" (a cerca de 7.500px no celular), e há também uma citação de avaliação: "A melhor loja de piscinas de luxo de Uberaba".
- **O que está errado:** a "loja" aparece como endereço e horário, mas não há nenhuma seção, item no menu ou frase dizendo o que dá para comprar lá. "Cloro", "produto", "peça" e "químico" não aparecem nenhuma vez. "Equipamentos de qualidade" é vago demais.
- **Por que importa:** no trabalho, eu quero saber se vale passar lá para comprar o produto que deixa a água limpa até o churrasco, ou se vou ao supermercado ou a outra loja. Sem essa resposta, vou a outra loja.
- **Screenshots:** `computador-06-faq-loja.jpg`, `celular-11-faq-loja-equipamentos.jpg`, `computador-01-primeira-tela.jpg` (o menu não tem "Loja")
- **Sugestão:** pedir ao cliente as categorias que a loja vende (produtos de tratamento de água, peças de reposição, equipamentos, acessórios), se pode citar marcas e se reserva ou separa pedido pelo WhatsApp. Criar um bloco "Na loja" com essas categorias e um botão "Perguntar se tem na loja", com a mensagem pronta "Vim pelo site e quero saber se vocês têm ___ na loja". Pôr "Loja" no menu.

### 6. IMPORTANTE: no celular, o caminho até o que importa é longo, e o menu não ajuda.
- **Onde:** celular. A página tem 12 telas (10.139px).
- **O que está errado:** entre os serviços e o formulário ficam um "5,0" gigante com as citações (cerca de 1 tela) e uma galeria de 6 **imagens ilustrativas** (cerca de 3,5 telas, e a própria página avisa que não são obras reais). O formulário fica a 7,4 telas, o aviso de aberto/fechado a 10,5. O menu só tem Serviços, Avaliações, Galeria, Dúvidas e Onde estamos: falta "Manutenção", "Orçamento" (o formulário) e "Ligar". A barra do topo não fica fixa, então no meio da página não há menu (no computador também não: `computador-04-meio-sem-barra.jpg`).
- **Por que importa:** com o dedo molhado, cada rolagem é um atrito. Passar por 3,5 telas de fotos que nem são da empresa, quando estou procurando se eles atendem hoje, me faz desistir.
- **Screenshots:** `celular-00-pagina-inteira.jpg`, `celular-02-menu-aberto.jpg`, `computador-04-meio-sem-barra.jpg`
- **Sugestão:** enquanto as fotos forem ilustrativas, mover a galeria para depois de "Onde estamos" ou reduzi-la a 2 ou 3 imagens no celular. Acrescentar ao menu "Pedir manutenção" (âncora para o card 3), "Peça seu orçamento" (âncora para `#orcamento`) e, se o cliente confirmar ligação, "Ligar". Avaliar uma barra fixa simples no celular.

### 7. IMPORTANTE: nada explica como funciona a assistência (visita, taxa, prazo, garantia).
- **Onde:** card de manutenção e FAQ (celular e computador).
- **O que está errado:** não há nenhuma linha sobre o passo a passo de um chamado: se o técnico vai até a casa, se a visita é cobrada, se a bomba é levada para a oficina e em quanto tempo volta, se o conserto tem garantia. A FAQ de prazo é genérica.
- **Por que importa:** são exatamente as dores mais comuns do setor. No Reclame Aqui, as queixas sobre assistência de piscina falam de taxa de visita que pegou o cliente de surpresa e de bomba levada para conserto que não voltou no prazo. Quem já se queimou com isso escolhe a empresa que explica antes.
- **Screenshots:** `celular-05-card-manutencao.jpg`, `computador-06-faq-loja.jpg`
- **Sugestão:** perguntar ao cliente como funciona o atendimento técnico (visita, se há cobrança, prazo médio, garantia do serviço) e transformar a resposta em 3 ou 4 linhas no card de manutenção ou numa FAQ. Não publicar valores ou prazos sem a confirmação dele.

### 8. DETALHE: botões que abrem o WhatsApp sem avisar, e números que parecem telefone.
- **Onde:** "Pedir manutenção", "Orçamento de piscina ou SPA", "Orçamento de automação" e "Pedir orçamento" (no menu do celular e no topo do computador). Todos abrem o WhatsApp, mas não têm o ícone. Os números da FAQ e do rodapé também abrem o WhatsApp.
- **Por que importa:** tocar e cair num app diferente sem esperar confunde. No caso do número, a expectativa é que ele ligue (veja o problema 1).
- **Screenshots:** `celular-06-botao-pedir-manutencao.jpg`, `celular-02-menu-aberto.jpg`
- **Sugestão:** pôr o ícone do WhatsApp (já existe no código, `#i-wa`) em todos os botões que abrem wa.me, e deixar explícito no texto do link: "WhatsApp (34) 99181-0005".

### 9. DETALHE: o botão flutuante cobre conteúdo.
- **Onde:** no celular, cobre a 5ª estrela do "5,0" e o fim do título "Qual é o prazo de um serviço?". No computador, cobre metade do botão "Como chegar" e o trecho "das 8h" da resposta sobre horário.
- **Por que importa:** cobre justamente "Como chegar" e o horário, que são o que vim ver no computador.
- **Screenshots:** `celular-15-flutuante-cobre-estrela.jpg`, `celular-16-flutuante-cobre-faq.jpg`, `computador-09-flutuante-cobre-como-chegar.jpg`, `computador-10-flutuante-cobre-horario.jpg`
- **Sugestão:** reservar um espaço à direita ou embaixo das seções no tamanho do botão (padding-bottom ou margem nos blocos finais), ou esconder o flutuante quando a faixa de WhatsApp de "Onde estamos" estiver na tela.

### 10. DETALHE: os links do número são pequenos para o dedo.
- **Onde:** celular. O "(34) 99181-0005" na FAQ tem 129×21 px e o do rodapé tem 104×17 px (medidos no navegador).
- **Por que importa:** com o dedo molhado, a chance de errar o toque é alta.
- **Screenshots:** `celular-10-faq-cidades.jpg`, `celular-14-rodape.jpg`
- **Sugestão:** área de toque de pelo menos 44px de altura (padding no link), ou trocar por um botão.

## O que me faria desistir e ligar para outro

1. Ver "Piscinas e SPA de alto padrão" e concluir que eles constroem, não consertam.
2. Procurar "Ligar" e não achar. Tocar no número e cair no WhatsApp.
3. Mandar "quero pedir um orçamento" num sábado à tarde e, depois de 10 rolagens, descobrir "Fechado. Abre segunda às 8h", sem nenhuma palavra sobre urgência.

## Comparação com sites de manutenção e assistência que funcionam

- As redes americanas de reparo de piscina, como a ASP (America's Swimming Pool Co.), têm uma página de reparos para cada cidade. Pelo que conheço desses sites, o telefone fica no topo e a página lista os reparos que fazem (bomba, filtro, aquecedor, vazamento), com um botão de "pedir serviço". A pessoa reconhece o próprio problema em segundos. Na Pool House, nenhum problema é citado.
- Algumas empresas de assistência publicam uma "política de atendimento de emergência" curta. Num exemplo de Long Beach (EUA), o texto diz que atendem o telefone de segunda a sábado no horário comercial e que, no domingo, só recebem recado e retornam na segunda. Não é plantão 24h, mas a regra é clara e o cliente decide na hora. Na Pool House, eu só descubro o "fechado" no fim da página.
- Bons sites de piscineiro e assistência no Brasil costumam ter "Ligar" e "WhatsApp" lado a lado, numa barra fixa no celular, e uma pergunta pronta do tipo "qual é o problema?". A Pool House tem a mensagem pronta (o que é bom), mas sem o problema e sem a ligação.

Fontes consultadas:
- [ASP – pool repairs (página por cidade)](https://www.asppoolco.com/broken-arrow/tulsa/pool-repairs/)
- [Exemplo de política de atendimento de emergência (Long Beach)](https://adamspoolandspa-website.pages.dev/emergency-service-policy/)
- [Reclame Aqui: cobrança de visita técnica e prazos (piscinas)](https://www.reclameaqui.com.br/simlazer-piscinas-e-acessorios-ltda/vicio-do-produto-vazamento-na-piscina-descumprimento-de-prazos-e-cobranca-indevida-de-visita-tecnica_Uem9Cxahw4c9gGpU/)
- [Reclame Aqui: bomba levada para conserto e não devolvida](https://www.reclameaqui.com.br/piscinas-e-cia/levaram-minha-bomba-da-piscina-para-consertar-e-nao-retornaram-tecnico-natalino-mal-profissional-ou_WaA-wGVuBMlJXj1-/)

## O que pedir ao cliente (para corrigir sem inventar)

1. O (34) 99181-0005 recebe ligação? Existe telefone fixo da loja?
2. Vocês atendem piscina construída por outra empresa?
3. Quais problemas a assistência resolve (bomba, filtro, aquecimento, tratamento de água, vazamento...)?
4. Há atendimento de urgência ou no fim de semana? O WhatsApp é respondido fora do horário da loja? Qual é o prazo médio de uma visita?
5. Como funciona a visita técnica: há cobrança? E qual é a garantia do conserto?
6. O que a loja vende (categorias e, se puder, marcas)? Dá para reservar ou separar pelo WhatsApp? Fazem entrega?
7. Atendem quais bairros ou cidades da região (para trocar o "Uberaba e região" por algo concreto)?
