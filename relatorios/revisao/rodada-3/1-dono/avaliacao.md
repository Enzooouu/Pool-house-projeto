# Avaliação da prévia: o dono da Pool House (rodada 3)

Abri de novo no celular (390 px), como abro um link do WhatsApp, e no computador da loja (1440 px). Também abri o arquivo direto (file://): funciona igual, com as fontes e a logo carregando (`arquivo-01-primeira-tela-celular.jpg`).

## Nota: 8/10

O site está honesto, com a minha cara, e gera pedido de orçamento com a mensagem certa. Tiraram as texturas que pareciam descanso de tela, e o "Loja fechada" saiu da primeira tela.

Não dou 9 por um motivo concreto: no celular, a barra fixa de baixo ("Ligar / WhatsApp") voltou a ficar por cima do formulário de orçamento. Ela esconde opções, um toque perto do pé da tela pode virar ligação, e o botão de WhatsApp da barra manda uma mensagem genérica que perde tudo o que o cliente preencheu. O resto são detalhes, ou depende do material que eu tenho que mandar.

## O que funcionou bem

- **Imagens honestas.** As texturas de água e a logo usada como foto saíram. Os cartões de serviço agora têm ícones discretos, e não aparece nenhuma imagem que pareça obra sem ser minha (`computador-02-servicos.jpg`).
- **Primeira tela limpa no fim de semana e à noite.** O aviso só aparece no topo quando a loja está aberta. Simulei os horários:
  - terça às 10h aparece "Loja aberta agora, até 18h" (`celular-04-topo-loja-aberta.jpg`);
  - sábado às 15h, domingo de madrugada e segunda às 7h, o topo não mostra nada, e a seção da loja diz "Loja fechada agora… Você pode deixar sua mensagem no WhatsApp" (`celular-13-loja-status.jpg`).
- **Topo com cara de alto padrão.** No computador, a logo grande fica à esquerda e o título serifado à direita (`computador-01-primeira-tela.jpg`). O link "Piscina com problema?" virou um botão sóbrio, "Manutenção ou conserto". Ele leva direto ao cartão de manutenção, que para logo abaixo da barra (`celular-03-botao-manutencao-leva-ao-cartao.jpg`).
- **Formulário certo em todas as combinações.** Testei tocando de verdade:
  - aparece "quero um orçamento para a piscina que já tenho", "…para o SPA que já tenho" e "…para colocar SPA na piscina que já tenho";
  - a prévia é igual ao que chega. Mandei um teste e chegou "…colocar SPA na piscina que já tenho. / Meu nome: Marina / Bairro ou cidade: Olinda / Quero colocar um SPA ao lado da piscina…" (`celular-07-formulario-mensagem-que-chega.jpg`).
- **A loja aparece de verdade.** O cartão da loja traz endereço e horário, e a abertura de Serviços diz "Do projeto novo à manutenção da piscina que você já tem, com loja própria em Uberaba".
- **Básico em ordem.**
  - Os 14 links de WhatsApp levam ao número certo e têm mensagem pronta.
  - O menu do celular fecha ao escolher uma seção (`celular-02-menu-aberto.jpg`).
  - Não há rolagem lateral nem imagem quebrada.
  - Endereço, horário e nota 5,0 estão certos.
  - "Imagens ilustrativas" saiu do rodapé, porque não há mais imagens ilustrativas.

## Status dos problemas da rodada 2

| # | Problema da rodada 2 | Status |
|---|---|---|
| 1 | Cartões com texturas de água e logo no lugar da foto da loja (IMPORTANTE) | **Corrigido.** Fotos reais: depende do cliente. |
| 2 | "Loja fechada agora" na primeira tela (IMPORTANTE) | **Corrigido** (testado em 4 horários). |
| 3 | Topo carregado e "Piscina com problema? Pedir conserto" | **Corrigido.** Agora é o botão "Manutenção ou conserto". O topo ainda tem nota e "Ligar", mas está aceitável. |
| 4 | "Ligar" em vários lugares sem confirmação; a barra do celular mostra "Ligar" e não WhatsApp | **Não corrigido.** Depende da minha confirmação: ver problema 5. |
| 5 | Texto repetido e instrução no lugar de apresentação | **Parcialmente corrigido.** A abertura de Serviços foi reescrita e a dica repetida saiu. O cartão "Piscinas e SPA" ainda repete o título e o FAQ: ver problema 4. |
| 6 | Duas frases estranhas no formulário | **Corrigido.** |
| 7 | Botão flutuante cobrindo texto no computador | **Corrigido.** Não há mais botão flutuante a 1440 px. |

## Problemas (rodada 3)

### 1. IMPORTANTE: no celular, a barra fixa de baixo voltou a cobrir o formulário de orçamento (novo; na rodada 2 ela sumia ali)
- **O que está errado:** a barra "Ligar / WhatsApp" fica visível o tempo todo enquanto o cliente preenche o pedido.
  - Quando a opção "A piscina que já tenho" está no pé da tela, ela fica escondida atrás da barra. No ponto em que o cliente tocaria, o elemento que recebe o toque é o botão "Ligar" da barra (`celular-15-barra-de-baixo-cobre-opcao.jpg`). Ou seja, quem tenta escolher a opção pode acabar ligando.
  - Com o formulário preenchido, aparecem dois botões de WhatsApp da mesma cor, um embaixo do outro (`celular-05-dois-botoes-whatsapp-no-formulario.jpg`). O "Enviar no WhatsApp" do formulário manda tudo certo. O "WhatsApp" da barra manda só "Olá, Pool House! Vim pelo site e quero falar com vocês." e perde nome, bairro e detalhes (`celular-06-dock-manda-mensagem-generica.jpg`).
  - Causa: o código só esconde a barra na seção da loja e no rodapé (`hideDock = '#loja, [data-foot]'`, index.html, linha 941). Na rodada 2 o formulário também estava na lista.
- **Por que importa:** o formulário é o que traz o pedido mais completo. Um toque errado vira ligação, ou vira uma mensagem vazia que eu tenho que perguntar tudo de novo.
- **Sugestão:** esconder a barra de baixo enquanto o formulário estiver na tela, como na rodada 2, ou pelo menos enquanto algum campo estiver em uso. Também deixar espaço embaixo para nada ficar coberto.

### 2. DETALHE: no computador, o telefone some e volta na barra do topo conforme a rolagem (novo)
- **O que está errado:** no topo da página e perto da loja, a barra mostra "(34) 99181-0005" ao lado do WhatsApp (`computador-06-barra-no-topo.jpg`). Em Serviços, Avaliações e Orçamento o número some e fica um buraco no lugar (`computador-07-barra-sem-telefone-ao-rolar.jpg`, `computador-02-servicos.jpg`).
  - Causa: a regra `.js .bar.dock-on .bar__call { visibility: hidden; }`, feita para o celular (onde a barra de baixo já tem "Ligar"), também vale no computador, onde a barra de baixo nem aparece.
- **Por que importa:** quem está no computador costuma copiar o número para ligar do celular. O número aparece e desaparece sem motivo.
- **Sugestão:** aplicar essa regra só nas larguras em que a barra de baixo existe.

### 3. DETALHE: o ícone da automação promete controle pelo celular (novo)
- **O que está errado:** o ícone do cartão "Automação de piscinas" é um celular com sinal de Wi-Fi (`celular-09-cartao-automacao.jpg`).
- **Por que importa:** o cliente entende "controlo minha piscina pelo celular". Eu não confirmei que a automação que eu faço inclui isso, e o site não deve prometer pela figura o que não promete no texto.
- **Sugestão:** usar um ícone neutro (engrenagem, painel ou relógio) até eu confirmar o que a automação cobre.

### 4. DETALHE: o cartão "Piscinas e SPA" repete o título e o FAQ, e ficou o mais genérico dos quatro (remanescente)
- **O que está errado:**
  - O texto do cartão, "Piscinas e SPA de alto padrão, com equipamentos de qualidade e uma equipe capacitada", repete o título da página e é igual à resposta "Quais serviços a Pool House faz?" do FAQ (`celular-10-cartao-piscinas-spa.jpg`, `celular-16-faq-repete-cartao.jpg`).
  - "Equipamentos de qualidade" aparece 4 vezes na página.
  - Os cartões de manutenção e da loja ganharam uma linha dizendo para quem são ("Para a piscina que você já tem", "Loja física em Uberaba"). Os de piscina e automação não.
- **Por que importa:** sem foto, o cartão vira "ícone, título, frase", o formato mais de modelo pronto que existe, e a frase repetida reforça isso.
- **Sugestão:** dar aos cartões de piscina e automação a mesma linha de "para quem", por exemplo "Para o seu projeto novo", e trocar a frase repetida por algo que o formulário já oferece: piscina, SPA ou piscina com SPA, projeto novo ou na piscina que já tem. Nada inventado.

### 5. DETALHE: "Ligar" continua em 6 lugares sem eu ter confirmado que o número atende ligação (não corrigido)
- **O que está errado:** são 6 links de ligação: barra do topo, link no topo, menu, seção da loja, rodapé e barra de baixo. O passo 1 de "Como funciona" diz "…ou liga para a loja" (`celular-12-como-funciona.jpg`). No celular, a barra do topo, na primeira tela, mostra "Ligar" e não WhatsApp (`celular-01-primeira-tela.jpg`).
- **Por que importa:** o dado que eu passei é "WhatsApp (34) 99181-0005". Se esse aparelho não atender ligação, o cliente liga, ninguém atende, e ele desiste.
- **Sugestão:** me perguntar. Até lá, mostrar WhatsApp na barra do celular.

### 6. DETALHE: no cartão da loja, o horário de sábado quebra no meio (novo)
- **O que está errado:** no celular, a linha fica "Segunda a sexta, 8h às 18h · Sábado, 8h" e "às 12h" cai sozinho na linha de baixo (`celular-08-cartao-loja.jpg`).
- **Por que importa:** é pequeno, mas lê como "sábado 8h", e parece descuido logo no cartão da loja.
- **Sugestão:** um horário por linha, ou impedir a quebra dentro de "8h às 12h".

## Depende do cliente (não pode ser inventado; preciso mandar ou confirmar)
- Fotos reais:
  - obras: piscina inteira com a casa, de dia e à noite, SPA e acabamentos, com autorização dos clientes;
  - fachada e showroom da loja;
  - equipe.
  Sem elas, os cartões continuam no formato genérico e não há portfólio.
- A logo em arquivo vetorial (a atual veio de um print).
- Quantidade de avaliações no Google e frases literais, se eu quiser depoimentos.
- Instagram, e-mail, CNPJ ou razão social e anos de mercado.
- O que a Pool House faz exatamente: constrói, reforma, vende e instala? Quais tipos de piscina? E o que a automação cobre, inclusive se tem controle pelo celular.
- Marcas e categorias de produtos da loja.
- Confirmar se o (34) 99181-0005 atende ligação e se a gente responde o WhatsApp fora do horário.
- Cidades atendidas além de Uberaba.
- Domínio próprio. Hoje o site aponta para poolhouse-previa.netlify.app.

## Resposta curta do dono
- **Me reconheço?** Sim: logo, cores, letra, dados e tom estão certos, e nada promete o que eu não faço, fora o ícone da automação.
- **Gera pedido no WhatsApp?** Sim, com mensagens claras e com nome e bairro. Só falta a barra de baixo não atrapalhar o formulário.
- **Está no nível dos concorrentes?** Em estrutura, clareza e atendimento, sim. Em portfólio, não, e isso depende das minhas fotos.
- **Pagaria?** Sim, fecho, na faixa de R$ 2.500 a R$ 4.000 pela página única, com o problema 1 corrigido e as minhas fotos e o domínio próprio publicados.
