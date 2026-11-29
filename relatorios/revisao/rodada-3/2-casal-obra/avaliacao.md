# Avaliação da prévia da Pool House: rodada 3, persona "casal com obra"

**Persona:** casal de Uberaba (ela advogada, ele médico, 40 e poucos anos) que quer construir uma piscina, talvez com SPA, na casa nova do condomínio. Pesquisam no celular à noite e comparam 3 ou 4 empresas.

**Como testei:**
- Celular de 390px: rolagem gradual, menu, âncoras, todos os chips do formulário e o envio. Interceptei a URL do wa.me, incluindo um texto com `& + ? %`, acento e quebra de linha.
- Horário simulado numa terça às 22h40 e às 10h15.
- Computador de 1440px.
- Teste extra em larguras de notebook com zoom do Windows: 1280, 1152 e 1093px.

## Nota: 7/10 (era 6 na rodada 2 e 4 na rodada 1)

**O que melhorou:**
- O topo agora fala de projeto novo.
- O aviso "Loja fechada" saiu da primeira tela.
- O formulário monta frases corretas e o link usa `%20`: testado com `& + ? %` e quebra de linha, chega idêntico à prévia.
- Saíram as texturas ilustrativas e a logo usada como foto.

**O que ainda impede a nota máxima:**
- **Do site:** uma regressão (a barra de baixo volta a ficar sobre o formulário, com um WhatsApp genérico), o mapa espremido em notebooks de 1000 a 1279px e o telefone que some da barra no computador.
- **Para a persona:** o site não tem nenhuma foto de piscina, nenhuma garantia e nada sobre como é a obra. Isso depende do cliente. Mandaríamos a mensagem pelo formulário, mas ainda não fecharíamos sem ver obras.

## Respostas às perguntas da persona
- **Primeiros 5 segundos:** "Piscinas e SPA de alto padrão em Uberaba. Para o seu projeto novo e para a piscina que você já tem". Agora fica claro que atendem projeto novo. Construir do zero continua implícito.
- **Confiança:** nada parece fabricado e há loja física, horário e nota 5,0. Mas não há uma única foto de piscina: o único visual é a logo. Também não há número de avaliações, garantia nem CNPJ.
- **Como contratar:** "Como funciona" tem 3 passos, que explicam como pedir orçamento, não como é a obra.
- **WhatsApp:** 1 toque leva à mensagem genérica. Pelo formulário são 4 toques (Menu, Pedir orçamento, Piscina com SPA, Enviar). A mensagem sai com nome, bairro e detalhes. Mandaríamos.
- **O que nos faria desistir:** procurar obras e não achar nenhuma. Ou tocar em "Ler as avaliações no Google" e cair no Google, ao lado da concorrente.

## Status dos problemas da rodada 2

| # | Problema da rodada 2 | Status |
|---|---|---|
| 1 | IMPORTANTE: o topo fala com quem já tem piscina | **Parcialmente corrigido.** O topo agora menciona "projeto novo", mas a lista depois dos dois-pontos não inclui piscina e SPA, e o 2º botão é "Manutenção ou conserto" (problema 4 abaixo). |
| 2 | IMPORTANTE: "Loja fechada" no topo à noite | **Corrigido.** À noite o aviso não aparece no topo; de dia aparece "Loja aberta agora, até 18h". A seção da loja mantém "Você pode deixar sua mensagem no WhatsApp". |
| 3 | DETALHE: o topo leva à mensagem genérica e o formulário fica escondido | **Parcialmente corrigido.** Entrou o link "Monte seu pedido de orçamento" depois dos cartões de serviço, mas o topo continua sem caminho para o formulário (problema 5). |
| 4 | DETALHE: frases estranhas no formulário | **Corrigido.** Agora sai "orçamento para colocar SPA na piscina que já tenho" e "orçamento para a piscina que já tenho". |
| 5 | DETALHE: botões de contato duplicados | **Corrigido em 390 e 1440px.** O "Ligar" do topo some quando a barra de baixo aparece, e não há botão flutuante em 1440px. A correção criou o problema 3, e a duplicação persiste entre 1000 e 1279px (problema 6). |
| 6 | DETALHE: logo usada como foto no cartão da loja | **Corrigido** (agora é um ícone, com endereço e horário). |

O link do formulário, que a rodada 2 deixou para testar, também está **corrigido**: usa `encodeURIComponent`, os espaços viram `%20` e `& + ? %`, acentos e quebras de linha chegam iguais à prévia.

## Problemas atuais (do site)

### 1. IMPORTANTE: regressão — a barra fixa volta a aparecer sobre o formulário, com um WhatsApp genérico
- **Onde:** celular, seção "Peça seu orçamento".
- **O que está errado:**
  - Com o formulário preenchido, aparecem dois botões de WhatsApp: "Enviar no WhatsApp", do formulário, e "WhatsApp", na barra de baixo, que fica na zona do polegar.
  - O da barra envia "Olá, Pool House! Vim pelo site e quero falar com vocês." e descarta tudo o que foi digitado. Testei: o toque enviou exatamente essa frase.
  - Na rodada 2 a barra sumia sobre o formulário. Agora o código esconde a barra só na loja e no rodapé: `hideDock = '#loja, [data-foot]'`.
- **Por que importa:** é o caminho principal do casal. Um toque no botão errado manda a mensagem genérica, sem "piscina com SPA", nome e condomínio.
- **Screenshot:** `celular-07-formulario-com-dock.jpg`
- **Sugestão:** voltar a incluir `#orcamento form` em `hideDock`. Outra opção: quando o formulário estiver visível, o WhatsApp da barra enviar o formulário.

### 2. IMPORTANTE: mapa espremido em notebooks de 1000 a 1279px
- **Onde:** computador em 1152px (tela de 1440 com zoom de 125%) e em 1093px (tela de 1366 com 125%), também iPad deitado; seção "Loja e contato".
- **O que está errado:** o mapa vira uma faixa de 61 a 65px de largura ao lado do cartão da loja. A causa: `.where__in` vira uma grade de 12 colunas a partir de 1000px, mas `.map { grid-column: 6 / 13 }` só existe a partir de 1280px. Em 1280px e em 1440px está certo.
- **Por que importa:** é exatamente o notebook que um dos dois abre para mostrar ao outro, e uma seção quebrada passa descuido.
- **Screenshots:** `computador-05-mapa-espremido-1152.jpg`, `computador-06-mapa-espremido-1093.jpg`
- **Sugestão:** levar `.map { grid-column: 6 / 13 }` (e a altura do mapa) para o bloco `@media (min-width: 1000px)`.

### 3. DETALHE: no computador, o telefone some da barra ao rolar
- **Onde:** computador de 1440px, na barra do topo.
- **O que está errado:**
  - No topo da página a barra mostra "(34) 99181-0005" e "WhatsApp". Depois de rolar, o botão do telefone some e deixa um buraco ao lado do WhatsApp. Ele só volta na seção da loja e no rodapé.
  - A causa: a classe `dock-on` esconde `.bar__call` mesmo quando a barra de baixo está com `display: none`, como acontece a partir de 1280px.
- **Screenshot:** `computador-04-telefone-some-da-barra.jpg`
- **Sugestão:** só aplicar `dock-on` quando a barra de baixo estiver de fato visível, por exemplo com `matchMedia('(max-width: 1279px)')`.

### 4. DETALHE: o subtítulo oferece ao projeto novo só automação, manutenção, conserto e loja (continua do problema 1 da rodada 2)
- **Onde:** celular e computador, no topo.
- **O que está errado:** o texto é "Para o seu projeto novo e para a piscina que você já tem: automação, manutenção, conserto e loja de equipamentos." Piscina e SPA ficam fora da lista justamente para quem vai construir. O 2º botão do topo é "Manutenção ou conserto", e o 2º item do menu é "Manutenção e conserto".
- **Screenshots:** `celular-01-primeira-tela-noite.jpg`, `computador-01-primeira-tela.jpg`
- **Sugestão:** "...: piscinas e SPA, automação, manutenção, conserto e loja de equipamentos." São serviços que o próprio título já anuncia.

### 5. DETALHE: quem vai construir não tem caminho próprio no topo (continua do problema 3 da rodada 2)
- **Onde:** celular, no topo.
- **O que está errado:** o botão principal abre o WhatsApp genérico ("quero pedir um orçamento") e o secundário vai para manutenção. O atalho para o formulário só aparece depois dos 4 cartões de serviço.
- **Screenshot:** `celular-01-primeira-tela-noite.jpg`
- **Sugestão:** fazer do botão secundário "Montar meu pedido de orçamento" (`#orcamento`) e deixar "Manutenção ou conserto" como link de texto.

### 6. DETALHE: dois botões de WhatsApp ao mesmo tempo entre 1000 e 1279px
- **Onde:** computador em 1152px.
- **O que está errado:** a barra do topo tem "WhatsApp" e a barra de baixo, que ocupa a largura inteira do notebook, tem "Ligar" e "WhatsApp".
- **Screenshot:** `computador-07-whatsapp-duplicado-1152.jpg`
- **Sugestão:** a partir de 1000px esconder a barra de baixo, ou esconder o WhatsApp do topo enquanto ela estiver visível.

## Depende do cliente (não pode ser inventado)
1. **Fotos reais:** o site agora não tem nenhuma imagem além da logo. Para esta persona é a maior falta. Pedir de 6 a 10 fotos de obras (concluídas, durante a obra, antes e depois, com bairro e ano) e uma da fachada da loja.
2. **Se constrói do zero:** que tipos de piscina faz (alvenaria, vinil, fibra) e se faz projeto.
3. **Como é a obra:** etapas depois do orçamento (visita, projeto, contrato, obra, entrega), prazo médio, garantia, custo da visita, formas de pagamento e responsável técnico. Hoje a resposta sobre prazo é "Depende" e a garantia não aparece.
4. **Avaliações:** o número de avaliações e trechos reais com o nome do autor. A lista de adjetivos é honesta, mas genérica.
5. **Dados da empresa:** CNPJ e razão social, ano de fundação, Instagram e equipe.

## Capturas gerais
`celular-00-pagina-inteira.jpg`, `celular-01-primeira-tela-noite.jpg`, `celular-02-primeira-tela-dia.jpg`, `celular-03-menu-aberto.jpg`, `computador-00-pagina-inteira.jpg`, `computador-01-primeira-tela.jpg`, `computador-03-orcamento.jpg`

## Observações
- O mapa do Google e o wa.me continuam bloqueados pelo sandbox; os links foram avaliados pela URL.
- Não houve erro de JavaScript e não há rolagem lateral em 390px nem em 1440px.
