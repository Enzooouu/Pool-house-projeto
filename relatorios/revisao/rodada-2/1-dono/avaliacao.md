# Avaliação da prévia: o dono da Pool House (rodada 2)

Abri de novo no celular (390 px), como abro um link do WhatsApp, e no computador da loja (1440 px). Também abri o arquivo direto (file://) e ele se comporta igual (`arquivo-01-primeira-tela-celular.jpg`).

## Nota: 7/10

Melhorou muito. Agora eu mostraria a um cliente sem passar vergonha: não tem mais depoimento inventado, a loja aparece, o formulário manda a mensagem certa e a cara ficou mais de empresa de alto padrão.

Não chega a 9 por dois motivos. Os cartões de serviço continuam com texturas de água e um deles usa a logo no lugar de foto. E a primeira tela anuncia "Loja fechada agora" à noite e no fim de semana, que é justamente quando o meu cliente navega.

## O que melhorou / o que funcionou bem

- **Depoimentos honestos.** As frases entre aspas sumiram. No lugar ficou a lista do que os clientes destacam, com o botão "Ler as avaliações no Google" (`celular-08-avaliacoes.jpg`, `computador-04-avaliacoes.jpg`).
- **A loja aparece.** Está no subtítulo do topo, tem cartão próprio ("Loja de equipamentos — Loja física no São Benedito"), item "Loja e contato" no menu e a opção "Produto da loja" no formulário.
- **O formulário de orçamento ficou bom.** Testei as 13 combinações:
  - a mensagem mostrada na tela é sempre igual à que vai para o WhatsApp, e o site não troca mais a escolha do cliente;
  - manutenção e conserto perguntam "Em quê? Piscina / SPA";
  - nome, bairro e detalhe entram na mensagem. Enviei um teste e chegou "…preciso de conserto (assistência técnica) na minha piscina. / Meu nome: Carlos / Bairro ou cidade: Mercês / A bomba está fazendo barulho." (`celular-07-orcamento-mensagem-que-chega.jpg`).
- **A marca conversa com a logo.** Os títulos agora usam uma fonte serifada, clássica, que combina com o letreiro prateado da logo (`computador-01-primeira-tela.jpg`).
- **Navegação melhor.**
  - A barra do topo fica fixa e mostra a logo pequena depois que a logo grande sai da tela.
  - O menu fecha ao escolher uma seção (`celular-02-menu-aberto.jpg`).
  - No celular aparece uma barra embaixo com "Ligar" e "WhatsApp", e no computador o botão de WhatsApp some na seção da loja.
- **Os 14 links de WhatsApp vão para o número certo, todos com mensagem pronta.** Os do FAQ trazem o assunto, por exemplo "quero saber se vocês atendem na minha cidade".
- **As afirmações que eu não tinha confirmado sumiram:** "com a mesma equipe", "do começo ao fim" e "depois da obra". A galeria de texturas e o recado interno também saíram.
- **O aviso de aberto/fechado está certo.** Simulei os horários: terça às 10h aparece "Loja aberta agora, até 18h"; domingo à tarde, "Abre amanhã às 8h". A seção da loja ainda acrescenta "Você pode deixar sua mensagem no WhatsApp" (`celular-14-loja-status.jpg`).
- **Básico em ordem:** não tem rolagem para o lado, nenhuma imagem quebrada e endereço, horário e nota 5,0 estão corretos.

## Status dos problemas da rodada 1

| # | Problema da rodada 1 | Status |
|---|---|---|
| 1 | Fotos sem alto padrão (CRÍTICO) | **Parcialmente corrigido.** A galeria e o recado interno saíram e o topo usa a textura bem apagada no fundo. Os 3 cartões de serviço continuam com texturas e o da loja usa a logo como foto: ver problema 1 abaixo. Fotos reais: depende do cliente. |
| 2 | Depoimentos entre aspas que não eram frases dos clientes (CRÍTICO) | **Corrigido.** |
| 3 | A loja não aparecia | **Corrigido** no que dá sem mim. Foto da loja e marcas: depende do cliente. |
| 4 | Textos genéricos e afirmações não confirmadas | **Parcialmente corrigido.** As afirmações não confirmadas saíram. O conteúdo concreto depende de mim, e sobrou repetição: ver problema 5. |
| 5 | Formulário com mensagens sem sentido e escolha trocada | **Corrigido em grande parte.** Sobraram 2 frases redundantes: ver problema 6. |
| 6 | Falta de sinais de confiança (Instagram, CNPJ etc.) | **Depende do cliente** (lista no fim). |
| 7 | Cara de aplicativo | **Corrigido.** |
| 8 | Elogios apagados | **Corrigido.** |
| 9 | "Fechado" em destaque e botão flutuante cobrindo conteúdo | **Parcialmente corrigido.** A seção da loja ficou boa. Mas o "Loja fechada agora" subiu para a primeira tela (problema 2) e, no computador, o botão flutuante ainda cobre texto dos cartões (problema 7). |
| 10 | Número no FAQ e no rodapé abria o WhatsApp sem mensagem | **Corrigido.** |
| 11 | Menu sumia ao rolar | **Corrigido.** |

## Problemas (rodada 2)

### 1. IMPORTANTE: os cartões de serviço ainda têm texturas de água, e a loja tem a logo no lugar da foto (celular e computador, Serviços)
- **O que está errado:** sem a galeria, as únicas imagens da página são três texturas de água vistas de cima e, no cartão "Loja de equipamentos", a própria logo sobre fundo marinho. A logo aparece 4 vezes no celular: topo, barra, cartão e rodapé. No cartão ela parece enchimento.
- **Por que importa:** é o primeiro bloco depois do topo, e o cliente de alto padrão julga pelo olho. A textura parece descanso de tela, não obra minha.
- **Screenshots:** `computador-03-cartoes-texturas-e-logo.jpg`, `celular-04-cartao-loja.jpg`, `celular-03-servico-automacao.jpg`.
- **Sugestão, até as minhas fotos chegarem:**
  - cartões só com título, frase e botão, ou com um ícone discreto;
  - tirar a logo do cartão da loja e usar um ícone ou o endereço.
  - Prefiro sem imagem a imagem que não é minha.

### 2. IMPORTANTE: "Loja fechada agora" na primeira tela, sem dizer que dá para mandar mensagem (celular e computador, topo)
- **O que está errado:** à noite, no domingo e no sábado à tarde, logo abaixo dos botões aparece "Loja fechada agora. Abre segunda às 8h". Na seção da loja vem junto "Você pode deixar sua mensagem no WhatsApp", mas no topo não. O código só acrescenta essa frase ao segundo aviso (index.html, linha 957).
- **Por que importa:** é exatamente quando o meu cliente olha o celular com calma. A primeira tela diz "fechada" bem embaixo do botão de WhatsApp, que funciona a qualquer hora, e isso desanima o contato.
- **Screenshots:** `celular-09-topo-fechada-e-conserto.jpg`, `celular-01-primeira-tela.jpg`, `computador-01-primeira-tela.jpg`.
- **Sugestão:** no topo, mostrar o aviso só quando a loja estiver aberta. Quando estiver fechada, não mostrar nada, ou usar a mesma frase da seção da loja, com "Você pode deixar sua mensagem no WhatsApp".

### 3. DETALHE: primeira tela carregada, e "Piscina com problema? Pedir conserto" puxa para assistência técnica popular (topo)
- **O que está errado:** embaixo do título há três ações (WhatsApp, Ligar e "Piscina com problema? Pedir conserto"), mais a nota e o aviso de horário.
- **Por que importa:** a promessa é alto padrão, mas a primeira impressão termina em "piscina com problema".
- **Screenshot:** `celular-09-topo-fechada-e-conserto.jpg`.
- **Sugestão:** deixar no topo só o orçamento no WhatsApp (e "Ligar", se eu confirmar). O atalho de conserto já existe no cartão de manutenção, no formulário e no FAQ.

### 4. DETALHE: "Ligar" em 6 lugares, sem eu ter confirmado que o número atende ligação (barra, topo, menu, loja, rodapé)
- **O que está errado:** o dado que eu passei é "WhatsApp (34) 99181-0005". O site virou esse número em botão de ligação em 6 lugares. No celular, a barra fixa do topo mostra "Ligar", e não WhatsApp.
- **Por que importa:** se quem cuida do WhatsApp não puder atender ligação, o cliente liga, ninguém atende, e ele desiste.
- **Screenshots:** `celular-01-primeira-tela.jpg` (barra do topo), `celular-02-menu-aberto.jpg`.
- **Sugestão:** me perguntar. Enquanto isso, a barra do celular deveria mostrar o WhatsApp, que é o canal principal do site.

### 5. DETALHE: texto repetido e de instrução no lugar de apresentar a empresa (Serviços, Orçamento, FAQ)
- **O que está errado:**
  - "Piscinas e SPA de alto padrão, com equipamentos de qualidade e uma equipe capacitada" se repete no título, no primeiro cartão e no FAQ, e "equipamentos de qualidade" aparece 4 vezes.
  - A instrução "a mensagem sai pronta no WhatsApp" aparece 4 vezes: na abertura de Serviços, na abertura do Orçamento, no passo 1 e na dica do formulário.
  - A abertura da seção Serviços é instrução de uso, não apresentação.
- **Por que importa:** parece que faltou o que dizer, e o espaço nobre da seção fica desperdiçado.
- **Screenshots:** `celular-10-instrucao-servicos.jpg`, `celular-11-instrucao-orcamento.jpg`, `celular-12-cartao-piscinas-spa.jpg`, `celular-13-faq-servicos.jpg`.
- **Sugestão:** dar a instrução uma vez só, no formulário. Na abertura de Serviços, usar só o que já se sabe, por exemplo "Da piscina e do SPA à manutenção, com loja física no São Benedito". O resto entra quando eu passar os detalhes.

### 6. DETALHE: duas combinações do formulário ainda saem estranhas (Orçamento)
- **O que está errado:** "Piscina" + "A piscina que já tenho" gera "quero um orçamento de piscina para a piscina que já tenho". "SPA" + "O SPA que já tenho" gera "quero um orçamento de SPA para o SPA que já tenho".
- **Por que importa:** eu não sei o que o cliente quer (reforma? equipamento?) e tenho que perguntar de novo.
- **Screenshots:** `celular-05-orcamento-spa-para-spa.jpg`, `celular-06-orcamento-piscina-para-piscina.jpg`.
- **Sugestão:** quando for "a que já tenho", escrever "quero um orçamento para a piscina que já tenho" e incentivar o campo de detalhe ("conte o que quer fazer"). Uma opção "Reforma" só entra se eu confirmar que faço.

### 7. DETALHE: no computador, o botão flutuante do WhatsApp cobre o texto dos cartões (Serviços)
- **O que está errado:** o botão fixo no canto direito fica por cima do fim da frase do cartão "Automação de piscinas" ("…mais conforto e").
- **Screenshot:** `computador-02-servicos.jpg`.
- **Sugestão:** escondê-lo também sobre os cartões, como já acontece na seção da loja, ou reservar margem à direita.

## Depende do cliente (não pode ser inventado; preciso mandar)
- Fotos reais:
  - obras: piscina inteira com a casa, de dia e à noite, SPA e acabamentos, com autorização dos clientes;
  - fachada e showroom da loja;
  - equipe.
- A logo em arquivo vetorial (a atual veio de um print).
- Quantidade de avaliações no Google e frases literais, se eu quiser depoimentos.
- Instagram, e-mail, CNPJ ou razão social e anos de mercado.
- O que a Pool House faz exatamente: constrói, reforma, vende e instala? Quais tipos de piscina? E o que a automação cobre.
- Marcas e categorias de produtos da loja.
- Confirmar se o (34) 99181-0005 atende ligação e se a gente responde o WhatsApp fora do horário.
- Cidades atendidas além de Uberaba.
- Domínio próprio. Hoje o site aponta para poolhouse-previa.netlify.app.

## Resposta curta do dono
- **Me reconheço?** Sim: logo, cores, letra e dados estão certos, e o tom não promete o que eu não faço.
- **Gera pedido no WhatsApp?** Sim, e agora as mensagens chegam com sentido e com nome e bairro.
- **Está no nível dos concorrentes?** Na estrutura e no atendimento pelo WhatsApp, sim. Em portfólio, ainda não, e isso depende das minhas fotos.
- **Pagaria?** Sim. Fecharia na faixa de R$ 2.500 a R$ 4.000 pela página única, com os problemas 1 e 2 resolvidos, as minhas fotos e o domínio próprio publicados.
