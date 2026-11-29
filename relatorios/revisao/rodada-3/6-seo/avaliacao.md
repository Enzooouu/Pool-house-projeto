# Avaliação SEO local e GEO — rodada 3 (final) — prévia do site Pool House

Persona: especialista em SEO local e GEO, a mesma das rodadas 1 e 2.

**O que foi lido:**
- Todo o `site/`: `index.html`, `404.html`, `_headers`, `robots.txt`, `sitemap.xml`, `llms.txt`, `site.webmanifest`, `og.jpg`, `logo-pool-house.png` e os ícones.
- `netlify.toml`, `tools/lancar.py` (testado numa cópia do site no scratchpad, sem tocar em `site/`) e `README.md`.

**O que foi medido:**
- Lighthouse 12.8.2 no celular e no computador.
- Navegação com Playwright a 390 px e 1440 px, sem erros de console e sem nenhuma requisição 4xx.
- Comparação do FAQ visível com o JSON-LD, feita por script.
- Formatos de endereço extraídos com textContent e innerText.
- Contagem de termos no texto e medição de título e descrição em pixels.

## Nota: 8/10

**Tudo o que dava para corrigir sem o cliente foi corrigido.**
- Lighthouse 100 nas quatro categorias, no celular e no computador.
- A prévia está com noindex e o lançamento roda com um comando que avisa e lista os passos seguintes.
- JSON-LD sem Product órfão.
- H2 visível na seção de avaliações.
- Descrição dentro do limite.
- NAP sem nenhum número divergente.

**Por que não 9:**
- Restaram 6 detalhes técnicos reais, todos pequenos (lista abaixo).
- A página continua sem conteúdo para ranquear ou ser citada nas buscas de serviço, como "construção", "aquecimento" ou "hidromassagem em Uberaba". Também não tem fotos nem link do Perfil da Empresa. Isso depende do cliente, mas a nota é sobre o site como está: hoje ele vence buscas pela marca e pelo contato, não por serviço.

## Medições

### Lighthouse (servidor local sem compressão nem cache; throttling simulado)

| | Desempenho | Acessib. | Boas práticas | SEO | FCP | LCP | TBT | CLS | Transferido |
|---|---|---|---|---|---|---|---|---|---|
| Celular | **100** (R2: 97, R1: 99) | 100 | 100 | 100 | 0,9 s | **1,9 s** (R2: 2,6 s); elemento: logo do topo | 0 ms | 0 | **157 KiB**, 7 arquivos (R2: 302) |
| Computador | **100** | 100 | 100 | 100 | 0,3 s | 0,4 s (logo) | 0 ms | 0 | 157 KiB, 7 arquivos (R2: 399) |

- **Página inteira rolada:** cerca de 159 KB em 6 arquivos locais, mais o mapa do Google (que o sandbox bloqueia).
- **Na Netlify:** o HTML de 63,5 KB cai para uns 15 KB com gzip, e o `_headers` aplica cache de 1 ano em `/img` e `/assets`. Somem os únicos alertas que restam, que são de compressão e cache. O "SEO 100" vai cair por causa do `X-Robots-Tag: noindex`, e é o certo enquanto for prévia.
- **Relatórios:** `lighthouse-celular.report.html/.json`, `lighthouse-computador.report.html/.json`, `lighthouse-*-notas.jpg`, `lighthouse-*-metricas.jpg`.

### Título, descrição e headings
- **Título:** "Piscinas, SPA e Manutenção em Uberaba-MG | Pool House". São 53 caracteres, cerca de 530 de 600 px. Bom.
- **Descrição:** "Piscinas e SPA de alto padrão em Uberaba-MG. Nota 5,0 no Google. Automação, manutenção, conserto e loja. Orçamento no WhatsApp." São 127 caracteres, cerca de 855 px: cabe no computador e, no celular, corta só depois da nota e dos serviços. Screenshot: `evidencia-04-titulo-descricao-serp.jpg`.
- **Headings:** H1 "Piscinas e SPA de alto padrão em Uberaba"; H2 "Serviços para piscinas em Uberaba", "O que os clientes mais destacam nas avaliações do Google", "Peça seu orçamento", "Perguntas frequentes", "Loja e contato em Uberaba"; H3 com os 4 serviços, "Como funciona" e as 6 perguntas. Não há mais heading escondido.
- **Texto visível:** 697 palavras.

### NAP, JSON-LD e FAQ
- **Nome, telefone e horário:** idênticos em todo o site. Há 6 links `tel:+5534991810005`, e o JSON-LD traz `+55 34 99181-0005`.
- **Endereço:** o número, o CEP e o bairro batem em todos os lugares. A pontuação diverge: há "1009," e "1009 -" na mesma página (problema 1).
- **FAQ JSON-LD × FAQ visível:** batem palavra por palavra, 6 de 6 perguntas e 6 de 6 respostas, na mesma ordem.
- **JSON-LD:**
  - parse OK;
  - `Store` + `HomeAndConstructionBusiness`;
  - 4 `Service`, todos com `description` igual ao texto visível;
  - o `Product` sem preço saiu;
  - `logo` em PNG 512×512 sobre fundo marinho.
  - O Teste de pesquisa aprimorada não abre no sandbox. Ele já está no checklist pós-lançamento do README.

## Status dos problemas da rodada 2

| # | Problema (R2) | Status | Evidência |
|---|---|---|---|
| 1 | LCP de 2,6 s causado pelo fundo decorativo | **Corrigido.** O fundo virou degradê CSS. O LCP voltou para a logo (1,9 s no celular), a nota foi para 100 e o peso caiu de 302 para 157 KiB. Sobra um detalhe mínimo (problema 4). | `lighthouse-celular-notas.jpg` |
| 2 | `Product` sem preço; Services sem `description` | **Corrigido.** Agora são 4 `Service`, todos com `description`. | — |
| 3 | Endereço vira texto colado quando extraído | **Corrigido** em "Loja e contato": o textContent sai "Pool House Av. Cap. Manoel Prata, 1009, São Benedito…". Mas a correção introduziu outro formato de endereço, e o cartão novo da loja gruda o bairro ao horário (problemas 1 e 2). | `evidencia-01-endereco-dois-formatos.jpg` |
| 4 | H2 escondido nas avaliações | **Corrigido.** O H2 visível é "O que os clientes mais destacam nas avaliações do Google". | `computador-04-avaliacoes.jpg` |
| 5 | Descrição cortando a nota no celular | **Corrigido** (127 caracteres, cerca de 855 px). | `evidencia-04-titulo-descricao-serp.jpg` |
| 6 | `lancar.py` silencioso e checklist incompleto | **Corrigido.** O script avisa quando não troca nada e imprime os passos de Netlify, Search Console e Perfil da Empresa. O README tem o checklist em 4 passos. Testado numa cópia. Sobram o `lastmod` e um comentário velho (problema 3). | `evidencia-03-sitemap-lastmod-comentario.jpg` |
| 7 | "5,0 no Google" gravado em 8 lugares, inclusive na og.jpg | **Não corrigido.** A og.jpg foi regerada nesta rodada e continua com o selo (problema 6). | `evidencia-02-nota-5-em-8-lugares.jpg` |

Dos itens da rodada 1 que dependem do cliente, nada mudou: construção e serviços exatos, cidades atendidas, `geo`, `sameAs`, `priceRange`, número de avaliações, fotos e analytics. Estão na lista do fim. As ilustrações agora saíram todas. O site é honesto, mas não tem nenhuma imagem além da logo.

## O que funcionou bem
- **Velocidade:** 100/100/100/100 nos dois perfis, LCP de 1,9 s no celular e 157 KiB. Melhor que nas três rodadas anteriores.
- **Prévia e lançamento:** a prévia não indexa e o lançamento é seguro, com aviso de execução repetida e checklist de Netlify, Search Console, Perfil da Empresa e Teste de pesquisa aprimorada.
- **NAP:** sem nenhum número divergente. "Ligar" e WhatsApp aparecem em todos os pontos de contato, inclusive no 404.
- **FAQ:** igual ao JSON-LD e com perguntas que pessoas realmente fazem a IAs ("abre sábado?", "fazem conserto na piscina que já tenho?"). As respostas são diretas.
- **Dados estruturados:** limpos, sem `aggregateRating` próprio e sem `Product` órfão. Os Services estão descritos com o mesmo texto da página.
- **Honestidade:** não há citação nem imagem inventada. O rodapé deixou de precisar do aviso "Imagens ilustrativas".
- **Leitura por IA:** todo o conteúdo está no HTML estático, legível por robôs de IA sem JS, e o robots.txt e o llms.txt estão coerentes.

## Problemas restantes (rodada 3)

### 1. DETALHE: o endereço aparece em dois formatos na mesma página
- **Onde:** seção "Loja e contato", nos dois tamanhos de tela.
- **O que está errado:** ali está "Av. Cap. Manoel Prata, 1009, São Benedito", com vírgula. O cartão da loja, o rodapé, o FAQ, o JSON-LD, o llms.txt e a busca do Maps usam "1009 - São Benedito".
- **Por que importa:** consistência de NAP é sinal local, e eu pedi para listar até divergência de pontuação. É pequeno, mas foi introduzido nesta correção.
- **Screenshot:** `evidencia-01-endereco-dois-formatos.jpg`, `computador-06-loja-contato.jpg`, `celular-06-loja-contato.jpg`
- **Sugestão:** usar `<span>Av. Cap. Manoel Prata, 1009 -</span> <span>São Benedito, …</span>`, que mantém as duas linhas visuais e o mesmo texto do resto do site.

### 2. DETALHE: no cartão "Loja de equipamentos", o bairro gruda no horário e o endereço fica incompleto
- **Onde:** `.card__facts`.
- **O que está errado:** em texto puro sai "…1009 - São BeneditoSegunda a sexta…", porque há um `<br>` sem espaço. O endereço também não traz "Uberaba - MG" nem o CEP.
- **Por que importa:** robôs de IA que extraem texto puro leem um endereço truncado e colado a outra informação. O mesmo tipo de problema já tinha sido corrigido em outra seção na rodada 2.
- **Screenshot:** `evidencia-01-endereco-dois-formatos.jpg`, `computador-03-servicos.jpg`
- **Sugestão:** pôr um espaço ou um separador oculto antes do `<br>` (por exemplo `São Benedito, Uberaba - MG.<br>`) ou separar endereço e horário em dois `<p>`.

### 3. DETALHE: sitemap com data antiga e comentário de prévia que sobra depois do lançamento
- **Onde:** `site/sitemap.xml` e `site/_headers`.
- **O que está errado:** o `lastmod` diz 2026-11-28, mas o `index.html` mudou em 2026-11-29, e o `lancar.py` não atualiza esse campo. Depois do `lancar.py`, o `_headers` continua com a linha "# PRÉVIA: o X-Robots-Tag noindex abaixo…", sem noindex nenhum embaixo (testado numa cópia).
- **Por que importa:** o Google só considera o `lastmod` se ele for confiável. E um comentário falso confunde quem mantiver o site depois.
- **Screenshot:** `evidencia-03-sitemap-lastmod-comentario.jpg`
- **Sugestão:** fazer o `lancar.py` gravar a data do dia no `lastmod` e remover ou reescrever o comentário da prévia junto com a linha do noindex.

### 4. DETALHE: a logo da barra é baixada no início, 4,5 vezes maior que o exibido
- **Onde:** `header .bar__logo img`, no celular e no computador.
- **O que está errado:** o arquivo `logo-pool-house-320.webp` (20 KB) é exibido a 70 px e fica invisível até a pessoa rolar. Ele ganhou `fetchpriority="low"`, mas não `loading="lazy"` nem `srcset`. A logo do topo (560 px) aparece a 260 px. O Lighthouse estima 30 KiB de desperdício.
- **Por que importa:** quase nada, porque a nota já é 100. Registro para completar a auditoria.
- **Screenshot:** `evidencia-06-logo-barra-lighthouse.jpg`
- **Sugestão:** gerar uma versão de 160 px da logo para a barra (ou usar o SVG da marca) e adicionar `loading="lazy"`.

### 5. DETALHE: o README manda regerar imagens que o site não usa mais
- **Onde:** `README.md`. A linha 18 diz que o gerador produz "antigas ilustrações… não usadas na prévia atual". A seção "Regerar as imagens" (linhas 79 a 86) continua mandando rodar `render.mjs` e `export.py`.
- **Por que importa:** quem seguir o README pode recriar e republicar as ilustrações que foram retiradas justamente por parecerem obra inventada.
- **Sugestão:** apagar a seção ou marcá-la como "não usar até chegarem as fotos reais".

### 6. DETALHE: "5,0 no Google" gravado em 8 lugares, um deles dentro da imagem (continua da rodada 2)
- **Onde:** meta description, og:description, hero, avaliações (2 vezes), llms.txt (2 vezes) e o selo da og.jpg, que foi regerada nesta rodada.
- **Por que importa:** se a nota mudar, oito lugares ficam desatualizados, inclusive a prévia do WhatsApp, e IAs citariam um número errado.
- **Screenshot:** `evidencia-02-nota-5-em-8-lugares.jpg`
- **Sugestão:** tirar o selo da og.jpg e manter a nota no HTML, onde é fácil atualizar. Anotar no README uma conferência mensal da nota.

### Ressalva principal (IMPORTANTE, depende do cliente): o conteúdo não dá para ranquear por serviço
- **O que falta:**
  - Construção, aquecimento, hidromassagem, limpeza e tratamento da água, reforma e produtos aparecem 0 vezes.
  - "Uberaba e região" não diz quais cidades são atendidas.
  - Cada serviço tem uma frase só, e a pergunta sobre prazo responde "Depende".
  - Não há nenhuma foto da empresa. O `image` do JSON-LD é a arte og.jpg.
- **Screenshot:** `evidencia-05-palavras-chave.jpg`, `computador-03-servicos.jpg`
- **Sugestão:** com as respostas do cliente, escrever os serviços confirmados e criar páginas por serviço com conteúdo real. Ver a lista abaixo.

## Conteúdo para GEO: a página responde de forma citável?

| Pergunta a uma IA | R1 | R2 | R3 |
|---|---|---|---|
| Endereço, telefone e horário da Pool House em Uberaba | Sim | Sim | Sim |
| Loja de piscina em Uberaba aberta no sábado? | Parcial | Sim | Sim |
| Conserto ou manutenção na piscina que já tenho | Parcial | Sim | Sim (o hero agora tem um botão "Manutenção ou conserto") |
| Loja de equipamentos para piscina em Uberaba | Parcial | Parcial | Parcial: tem endereço e horário no cartão, mas não diz quais produtos ou marcas |
| Quem constrói piscina em Uberaba? / aquecimento / hidromassagem | Não | Não | Não (cliente) |
| O que a automação controla? Prazo? Preço? | Não | Não | Não (cliente) |

## Depende do cliente (não pode ser inventado)
1. **Domínio próprio.** Depois dele: rodar `lancar.py` e `deploy.py` e seguir o checklist do README (Netlify, Search Console, Perfil da Empresa, Teste de pesquisa aprimorada).
2. **Serviços exatos:**
   - constrói piscinas? de quais tipos?
   - faz projeto e reforma?
   - SPA pronto ou construído? hidromassagem?
   - instala aquecimento? de que tipo?
   - o que a automação controla?
   - manutenção avulsa ou mensal? atende sábado e piscina feita por outra empresa?
   - produtos e marcas da loja.
3. **Lista das cidades atendidas.**
4. **Perfil da Empresa no Google:**
   - link de compartilhamento (vai para `sameAs`, `hasMap` e "Ler as avaliações");
   - nome e categorias exatos;
   - número de avaliações;
   - coordenadas do pino (`geo`).
5. **Para o JSON-LD e o rodapé:** `priceRange` (se aceitar divulgar), Instagram e outras redes (`sameAs`), razão social e CNPJ, e-mail.
6. **Confirmar que (34) 99181-0005 recebe ligação.** O site tem 6 links "Ligar" e o llms.txt afirma que dá para ligar. O README lista a confirmação como pendente.
7. **Fotos reais** de obras, loja, fachada e equipe, com cidade e ano. Servem para os cartões, para o `image` do JSON-LD e para uma galeria.
8. **Conteúdo para páginas por serviço:** processo, prazos médios, garantia.
9. **Analytics e Search Console** com a conta do cliente, com eventos de clique em WhatsApp e "Ligar" e UTM no link do Perfil da Empresa.
10. **Trechos literais de avaliações,** com autorização, se ele quiser depoimentos.
