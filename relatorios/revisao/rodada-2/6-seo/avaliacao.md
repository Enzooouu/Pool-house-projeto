# Avaliação SEO local e GEO, rodada 2: prévia do site Pool House

Persona: especialista em SEO local e GEO (Google AI Overviews, ChatGPT, Perplexity) que atende negócios locais no Brasil. É a mesma auditoria da rodada 1, refeita sobre o site corrigido.

**O que foi lido:**
- `site/index.html`, `404.html`, `_headers`, `robots.txt`, `sitemap.xml`, `llms.txt`, `site.webmanifest`
- `og.jpg`, `logo-pool-house.png`, `favicon.ico`/`.svg`
- `netlify.toml`, `tools/lancar.py` (testado numa cópia do site no scratchpad, sem tocar em `site/`), `tools/deploy.py`, `README.md`

**O que foi medido:**
- Lighthouse 12.8.2 no celular e no computador. O do celular rodou duas vezes, com o mesmo resultado.
- Navegação com Playwright a 390 px e 1440 px.
- Título e descrição medidos em pixels.
- FAQ visível comparado com o JSON-LD por script.
- Contagem de termos no texto visível.

## Nota: 7/10

A base técnica agora está pronta para ir ao ar:
- A prévia tem `noindex`, e um script troca o domínio em todos os arquivos e libera a indexação (testado e funcionando).
- O título está bom e há link para ligar.
- As citações inventadas, a galeria ilustrativa, a paleta antiga do manifest e do 404 e o conflito de cache foram resolvidos.

Não dou 9 por três razões:
1. O LCP no celular piorou e passou de 2,5 s. A causa é uma imagem que só decora o fundo.
2. Sobraram detalhes técnicos novos (Product sem preço no JSON-LD, endereço que vira texto colado, H2 escondido).
3. O site continua sem conteúdo para ranquear ou ser citado nas buscas de serviço. A maior parte disso depende de dados do cliente (lista separada no fim).

## Medições

### Lighthouse (servidor local sem compressão nem cache; throttling simulado)

| | Desempenho | Acessib. | Boas práticas | SEO | FCP | LCP | TBT | CLS | Transferido |
|---|---|---|---|---|---|---|---|---|---|
| Celular | **97** (R1: 99) | 100 | 100 | 100 | 1,0 s | **2,6 s** (R1: 2,3 s), elemento: imagem decorativa do fundo | 0 ms | 0 | 302 KiB, 11 arquivos (R1: 251) |
| Computador | **100** | 100 | 100 | 100 | 0,3 s | 0,6 s (mesma imagem de fundo, versão de 1400 px) | 0 ms | 0 | 399 KiB, 11 arquivos (R1: 336) |

- **Página inteira rolada (computador):** 406 KB em 10 arquivos locais. Diminuiu porque a galeria saiu. O mapa do Google não foi medido (bloqueado no sandbox).
- **Na Netlify:** o HTML de 61 KB cai para 14,8 KB com gzip (medido) e o `_headers` aplica cache de 1 ano em `/img` e `/assets`. Isso elimina os alertas de compressão e cache. O LCP tende a cair um pouco, mas a imagem decorativa continua sendo o elemento de LCP e continua sem prioridade.
- **`X-Robots-Tag: noindex`:** o `python http.server` não aplica o `_headers`, então o Lighthouse local não vê o noindex. Na Netlify o "SEO 100" vai cair por causa dele, o que é o comportamento certo para uma prévia.
- **Arquivos:** `lighthouse-celular.report.html/.json`, `lighthouse-computador.report.html/.json`, `lighthouse-celular-notas.jpg`, `lighthouse-computador-notas.jpg`, `lighthouse-*-metricas.jpg`.

### Título, descrição e headings

| | Texto | Car. | Pixels | Situação |
|---|---|---|---|---|
| title | Piscinas, SPA e Manutenção em Uberaba-MG \| Pool House | 53 | ~530 de ~600 | bom |
| description | Piscinas e SPA de alto padrão em Uberaba-MG: automação, manutenção, assistência técnica e loja. Nota 5,0 no Google. Orçamento no WhatsApp. | 138 | ~918 (limite ~920 no computador; ~680 no celular) | no limite; no celular corta em "Nota 5," |

- **Headings:**
  - H1: "Piscinas e SPA de alto padrão em Uberaba".
  - H2: "Serviços para piscinas em Uberaba", "Avaliações da Pool House no Google" (escondido), "Peça seu orçamento", "Perguntas frequentes", "Loja e contato em Uberaba".
  - H3: os 4 serviços (agora inclui "Loja de equipamentos") e as 6 perguntas.
- **Texto visível:** 683 palavras (R1: 575).

### NAP, JSON-LD e FAQ
- **NAP sem nenhuma divergência:** nome, endereço, telefone e horário batem no topo, na seção "Loja e contato", no rodapé, no FAQ, no JSON-LD, no llms.txt, no 404 e nos links do Maps. O telefone aparece como (34) 99181-0005, `tel:+5534991810005` (6 links) e `+55 34 99181-0005` no JSON-LD, todos corretos. "Uberaba-MG" só aparece em títulos e descrições, nunca dentro de um endereço.
- **FAQ JSON-LD × FAQ visível:** batem palavra por palavra, 6 de 6 perguntas e 6 de 6 respostas, conferido por script. A ordem também bate.
- **JSON-LD:** o parse está OK e os tipos são válidos. O `logo` agora é um PNG 512×512 sobre fundo marinho. O Teste de pesquisa aprimorada e o validator.schema.org não abrem no sandbox; rodar os dois depois do deploy.

## Status dos problemas da rodada 1

| # | Problema (R1) | Status | Evidência |
|---|---|---|---|
| 1 | Domínio de prévia indexável | **Corrigido.** `X-Robots-Tag: noindex` em `_headers` para todo o site, e o robots.txt continua permitindo o rastreio, então o Google enxerga o noindex. O `tools/lancar.py` troca o domínio em 4 arquivos e retira o noindex (testei numa cópia: sobra só um comentário). Ressalvas no problema novo 6. | `evidencia-01-noindex-e-lancar.jpg` |
| 2 | Não diz o que a empresa faz (construção etc.) | **Parcial.** Entraram "loja de equipamentos", "conserto" e "para a piscina que você já tem". Construção, aquecimento, hidromassagem, limpeza, reforma e produtos continuam em 0, e isso **depende do cliente**. | `evidencia-07-palavras-chave.jpg` |
| 3 | Pouco conteúdo, uma página só | **Parcial.** O FAQ agora responde de forma direta "abrem aos sábados?" e "fazem manutenção na piscina que eu já tenho?". Os serviços continuam com uma frase cada, e a resposta sobre prazo continua "Depende". As páginas por serviço **dependem do cliente**. | `computador-03-servicos.jpg`, `celular-05-faq.jpg` |
| 4 | Citações parafraseadas e "5,0" sem contexto | **Corrigido** nas citações: agora é uma lista "O que os clientes mais destacam" e o llms.txt não afirma mais citação. Continuam sem número de avaliações e sem link do perfil (**cliente**). O "5,0" está gravado em 8 lugares (problema novo 7). | `computador-04-avaliacoes.jpg` |
| 5 | JSON-LD incompleto | **Parcial.** A logo foi corrigida. Faltam `geo`, `sameAs`, `priceRange`, `hasMap` do lugar e foto da fachada (**cliente**). Os Services seguem sem `description`. Entrou um `Product` sem preço (problema novo 2). | `evidencia-05-jsonld-product.jpg` |
| 6 | Título curto e descrição cortando | **Corrigido** no título. **Parcial** na descrição (problema novo 5). | `evidencia-02-titulo-descricao-serp.jpg` |
| 7 | Fotos ilustrativas | **Parcial.** A galeria saiu e o fundo do topo virou decorativo (`alt=""`). Os 3 cards de serviço continuam com ilustrações; fotos reais dependem do **cliente**. | `computador-03-servicos.jpg` |
| 8 | Cache immutable × trocar foto mantendo o nome | **Corrigido.** README e `_headers` mandam usar nome novo. Os cabeçalhos agora ficam só em `_headers`. | `evidencia-01-noindex-e-lancar.jpg` |
| 9 | NAP: sem `tel:`, sem CNPJ | **Corrigido** o `tel:` (6 links, inclusive no 404). Pendente: CNPJ, nome exato do Perfil da Empresa e confirmar que o número recebe ligação (**cliente**). | `celular-06-loja-contato.jpg`, `celular-07-rodape.jpg` |
| 10 | Manifest e 404 com paleta antiga, sem favicon.ico | **Corrigido.** Manifest em #0D2238; 404 com a paleta nova, logo, WhatsApp e "Ligar"; `favicon.ico` com 16, 32 e 48 px. O H2 das avaliações foi trocado, mas por um H2 escondido (problema novo 4). | `computador-08-pagina-404.jpg`, `celular-08-pagina-404.jpg` |
| 11 | Sem medição | **Não corrigido. Depende do cliente** (conta de analytics e do Search Console). | — |

## O que funcionou bem
- A prévia não vai mais para o índice. O lançamento ficou num comando só e testado.
- NAP perfeito e `tel:` em todo lugar, inclusive no 404 e na barra fixa.
- FAQ igual ao JSON-LD. O FAQ novo cobre duas perguntas que pessoas de fato fazem a IAs ("abre sábado?", "fazem conserto na piscina que já tenho?").
- O título está no tamanho certo e com serviço + cidade + UF. O H2 "Loja e contato em Uberaba" é um bom sinal local.
- A prova social ficou honesta: sem citação inventada e com a galeria ilustrativa retirada.
- Todo o conteúdo está no HTML estático, legível por robôs de IA sem JS. O robots.txt e o llms.txt estão coerentes.
- O formulário inclui "Bairro ou cidade" na mensagem do WhatsApp, o que ajuda o cliente a descobrir de onde vêm os leads.

## Problemas novos (rodada 2)

### 1. IMPORTANTE: o LCP do celular piorou (2,6 s) por causa de uma imagem que só decora
- **Onde:** topo, celular e computador.
- **O que está errado:**
  - O elemento de LCP agora é o `<img>` do `.hero__bg`, que tem `alt=""`, `aria-hidden` e aparece com 50% de opacidade embaixo de um degradê.
  - Esse `<img>` não tem `fetchpriority="high"`, enquanto o preload com prioridade alta continua apontando para a logo. O Lighthouse marca "fetchpriority=high should be applied", e 69% do LCP é "render delay".
  - No computador, `sizes="100vw"` baixa a versão de 1400 px (181 KB) para esse fundo. O Lighthouse estima 131 KiB de economia.
  - A nota de desempenho do celular caiu de 99 para 97, e o peso inicial subiu de 251 para 302 KiB.
- **Por que importa:** o LCP é o único Core Web Vital fora da faixa "bom" (≤ 2,5 s), e o motivo é um enfeite.
- **Screenshot:** `evidencia-03-lcp-fundo-decorativo.jpg`, `lighthouse-celular-notas.jpg`
- **Sugestão:**
  - Gerar uma versão bem leve do fundo (por exemplo 800 px com qualidade baixa ou desfoque, já que aparece a 50%) e dar a ela `fetchpriority="high"`, ou trocar o fundo por um degradê CSS.
  - Ajustar o `sizes`/`srcset` para não servir 1400 px a um fundo esmaecido.
  - A logo pequena da barra (`logo-pool-house-320.webp`, 20 KB) fica invisível até a pessoa rolar, mas carrega já no início. Pode ganhar `loading="lazy"`.

### 2. DETALHE: `Product` sem preço no JSON-LD
- **Onde:** `hasOfferCatalog`, item "Equipamentos para piscinas".
- **O que está errado:** um `Product` sem `offers`, `review` ou `aggregateRating`. O Google valida qualquer Product que encontra no JSON-LD, e esse caso costuma virar erro de "Snippets de produto" no Search Console. Os `Service` continuam sem `description` e sem `provider`.
- **Screenshot:** `evidencia-05-jsonld-product.jpg`
- **Sugestão:** trocar por `"@type": "Service", "name": "Venda de equipamentos para piscinas"`, ou simplesmente remover; o `Store` + `knowsAbout` já cobrem a loja. Nos Services, usar como `description` as frases que já estão visíveis nos cards. Confirmar no Teste de pesquisa aprimorada depois do deploy.

### 3. DETALHE: o endereço da seção "Loja e contato" vira texto colado quando extraído
- **Onde:** `<address class="info__addr">`.
- **O que está errado:** o `<strong>` só vira bloco via CSS e a quebra é um `<br>`. Extraído por `textContent`, o endereço fica "Pool HouseAv. Cap. Manoel Prata, 1009São Benedito…". Muitos robôs de IA e ferramentas de citação extraem texto assim. Na rodada 1 havia um separador justamente para evitar isso. O rodapé e o FAQ estão corretos.
- **Screenshot:** `evidencia-04-endereco-texto-colado.jpg`, `celular-06-loja-contato.jpg`
- **Sugestão:** pôr um espaço ou separador real entre as partes (por exemplo `</strong> ` e `1009<span class="vh"> - </span><br>`), de modo que o texto puro fique "Pool House Av. Cap. Manoel Prata, 1009 - São Benedito, Uberaba - MG, 38022-120".

### 4. DETALHE: na seção de avaliações, o H2 está escondido e o título visível é um `<p>`
- **Onde:** `#avaliacoes`.
- **O que está errado:** o H2 "Avaliações da Pool House no Google" tem a classe `vh` (invisível). O título grande "O que os clientes mais destacam nas avaliações" é um `<p class="h2">`.
- **Por que importa:** a hierarquia que os robôs leem não corresponde à que as pessoas veem, e a frase com mais conteúdo não conta como heading.
- **Screenshot:** `evidencia-06-h2-oculto-avaliacoes.jpg`, `computador-04-avaliacoes.jpg`
- **Sugestão:** transformar o título visível em `<h2>` (por exemplo "Avaliações no Google: o que os clientes mais destacam") e retirar o H2 escondido.

### 5. DETALHE: a descrição está no limite e, no celular, corta no meio da nota
- **Onde:** meta description (918 de ~920 px).
- **O que está errado:** no celular (~680 px), o texto termina em "…e loja. Nota 5,".
- **Screenshot:** `evidencia-02-titulo-descricao-serp.jpg`
- **Sugestão:** "Piscinas e SPA de alto padrão em Uberaba-MG. Nota 5,0 no Google. Automação, manutenção, conserto e loja. Orçamento no WhatsApp." Tem 127 caracteres e ~855 px; no celular o corte cai depois da nota e dos serviços principais.

### 6. DETALHE: o lançamento por script tem dois pontos cegos
- **Onde:** `tools/lancar.py` e README.
- **O que está errado:**
  - Rodar o script uma segunda vez não troca nada e não avisa. Na cópia de teste, `lancar.py https://pool-house.com.br/` não imprimiu nada. Quem digitar o domínio errado na primeira vez não percebe que precisa voltar ao `poolhouse-previa` manualmente.
  - O checklist do README termina no `deploy.py`. Faltam:
    - adicionar o domínio como principal no painel da Netlify, para o `netlify.app` redirecionar com 301;
    - cadastrar o domínio e enviar o sitemap no Search Console;
    - atualizar o campo "site" do Perfil da Empresa no Google.
- **Screenshot:** `evidencia-01-noindex-e-lancar.jpg`
- **Sugestão:**
  - Fazer o script avisar com "nenhuma ocorrência do domínio de prévia encontrada" quando não trocar nada.
  - Completar o checklist com esses três passos e com o `lastmod` do sitemap.

### 7. DETALHE: "5,0 no Google" gravado em 8 lugares, um deles dentro de uma imagem
- **Onde:** meta description, og:description, hero, seção de avaliações (2 vezes), llms.txt (2 vezes) e og.jpg.
- **Por que importa:** se a nota cair para 4,9, oito lugares ficam desatualizados, inclusive a imagem que aparece no WhatsApp. As IAs citariam um número errado.
- **Sugestão:** manter a nota no hero e na seção de avaliações e tirar da og.jpg. Depois de saber o número de avaliações, incluir junto com a data de referência. Anotar no README uma conferência mensal.

## Conteúdo para GEO: a página responde de forma citável?

| Pergunta a uma IA | R1 | R2 |
|---|---|---|
| Endereço, telefone e horário da Pool House em Uberaba | Sim | Sim |
| Loja de piscina em Uberaba aberta no sábado? | Parcial | **Sim** (FAQ direto) |
| Conserto ou manutenção na piscina que já tenho em Uberaba | Parcial | **Sim** (FAQ e card) |
| Loja de equipamentos para piscina em Uberaba | Parcial | Parcial: não diz quais produtos ou marcas |
| Quem constrói piscina em Uberaba? | Não | Não (cliente) |
| Aquecimento de piscina / hidromassagem em Uberaba | Não | Não (cliente) |
| O que a automação controla? / prazo / preço | Não | Não (cliente) |

Uma página só segue suficiente para buscas pela marca e pelo contato. Não é suficiente para "construção", "manutenção" ou "aquecimento de piscina em Uberaba". As páginas por serviço só fazem sentido com conteúdo real do cliente.

## Depende do cliente (não pode ser inventado)
1. **Domínio próprio:** em seguida, rodar `lancar.py` e `deploy.py`, cadastrar no Search Console e atualizar o Perfil da Empresa.
2. **Serviços exatos:**
   - constrói piscinas? de quais tipos? faz projeto e reforma?
   - SPA pronto ou construído? hidromassagem?
   - instala aquecimento? de que tipo?
   - o que a automação controla?
   - manutenção avulsa ou mensal? atende sábado e fora do horário?
   - o que a loja vende e de quais marcas?
3. **Lista das cidades atendidas** (para trocar "Uberaba e região").
4. **Perfil da Empresa no Google:**
   - link de compartilhamento (vai para `sameAs`, `hasMap` e "Ler as avaliações")
   - nome e categorias exatos
   - número atual de avaliações
   - coordenadas do pino (`geo`)
5. **Para o JSON-LD e o rodapé:** faixa de preço, se aceita divulgar (`priceRange`); redes sociais (`sameAs`); razão social e CNPJ; e-mail.
6. **Confirmar que (34) 99181-0005 recebe ligação.** O site já tem 6 botões "Ligar" e o llms.txt afirma isso; o próprio README lista a confirmação como pendente.
7. **Fotos reais** (obras, loja, fachada, equipe), com cidade e ano, para os cards, para a imagem do JSON-LD e para voltar a ter galeria.
8. **Conteúdo para as páginas por serviço:** como funciona, prazos médios, garantia.
9. **Analytics e Search Console** com a conta do cliente, com evento de clique no WhatsApp e no "Ligar" e UTM no link do Perfil da Empresa.
10. **Trechos literais de avaliações**, com autorização, se ele quiser voltar a usar depoimentos.
