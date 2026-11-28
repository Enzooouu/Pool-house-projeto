# Avaliação SEO local e GEO — prévia do site Pool House (rodada 1)

Persona: especialista em SEO local e GEO (Google AI Overviews, ChatGPT, Perplexity) que atende negócios locais no Brasil e audita o site antes de ir ao ar.

Fontes lidas: `site/index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `site.webmanifest`, `_headers`, `og.jpg`, ícones, `netlify.toml` e `README.md`. Navegação real com Playwright (celular 390 px e computador 1440 px), Lighthouse 12.8.2 nos dois perfis, medição de título/descrição em pixels (Arial/Liberation Sans) e comparação automática do FAQ visível com o JSON-LD.

## Nota: 5/10

A parte técnica está muito boa: velocidade, HTML limpo, dados estruturados válidos e NAP consistente. Eu não aprovaria a ida ao ar por três motivos. O site está configurado para indexar um endereço de prévia. A página não diz o que a empresa faz com piscinas (constrói? vende? reforma?). E há conteúdo de menos para ranquear ou ser citado por IA em qualquer busca de serviço além de "Pool House Uberaba".

## Medições

### Lighthouse (servidor local, throttling simulado)

| | Desempenho | Acessibilidade | Boas práticas | SEO | FCP | LCP | TBT | CLS | Transferido (carga inicial) |
|---|---|---|---|---|---|---|---|---|---|
| Celular | **99** | 100 | 100 | 100 | 0,9 s | **2,3 s** (elemento: logo do topo) | 0 ms | 0 | 251 KiB, 9 arquivos |
| Computador | **100** | 100 | 100 | 100 | 0,3 s | 0,6 s (logo) | 0 ms | 0 | 336 KiB, 10 arquivos |

- Página inteira rolada até o fim (computador): 513 KB em 14 arquivos locais, mais o mapa do Google, que o sandbox bloqueia e por isso não foi medido.
- Alertas que só existem por causa do servidor local: sem compressão (o HTML tem 52 KB; com gzip ficaria em 13,4 KB, medido) e sem cache.
- Alertas reais e pequenos: a logo de 560 px aparece em 280 px no celular, e a foto do topo de 900 px aparece em 623 px no computador. A economia possível é de cerca de 60 KiB. O CSS não está minificado (4 KiB).
- O LCP de 2,3 s no celular está perto do limite de 2,5 s. 61% desse tempo é "render delay" da logo.
- Na Netlify: o Brotli/gzip automático e o cache de `_headers` (1 ano em `/img` e `/assets`) eliminam os alertas de compressão e cache. Em compensação, o TTFB deixa de ser 0 ms. Espero nota de celular entre 95 e 100. O site não terá dados de campo (CrUX) por ter pouco tráfego, então o Search Console vai mostrar "dados insuficientes" nos Core Web Vitals.
- Atenção: o "SEO 100" do Lighthouse só confere o básico (title, description, canonical, alt, robots). Não mede conteúdo, intenção de busca nem SEO local.
- Arquivos: `lighthouse-celular.report.html/.json`, `lighthouse-computador.report.html/.json`, `lighthouse-celular-notas.jpg`, `lighthouse-celular-metricas.jpg`, `lighthouse-computador-notas.jpg`, `lighthouse-computador-metricas.jpg`.

### Título e descrição

| | Texto | Caracteres | Pixels | Limite de referência |
|---|---|---|---|---|
| `<title>` | Piscinas e SPA em Uberaba \| Pool House | 38 | ~370 px (Arial 20) | ~600 px. Sobram ~230 px sem uso |
| meta description | Pool House em Uberaba-MG: piscinas e SPA de alto padrão, automação de piscinas, manutenção e assistência técnica. Nota 5,0 no Google. Peça orçamento no WhatsApp. | 161 | ~1073 px (Arial 14) | ~920 px no computador (corta em "Peça …") e ~680 px no celular (corta em "assistên…") |

### Headings

- H1 "Piscinas e SPA de alto padrão em Uberaba": bom.
- H2: "Serviços para piscinas em Uberaba", "5,0 de nota no Google", "Galeria de piscinas", "Peça seu orçamento", "Perguntas frequentes", "Onde estamos".
- H3: os 3 serviços e as 6 perguntas.
- Texto visível da página inteira: **575 palavras**.

### Palavras-chave locais no texto visível (`evidencia-03-palavras-chave.jpg`)

| Termo | Vezes | Termo | Vezes |
|---|---|---|---|
| Uberaba | 8 | construção / construir | **0** |
| piscina(s) | 18 | hidromassagem | **0** |
| manutenção | 7 | aquecimento / aquecedor | **0** |
| assistência técnica | 7 | limpeza / tratamento da água | **0** |
| automação | 6 | reforma | **0** |
| loja | 5 ("loja de piscinas" só dentro de uma citação) | produtos / acessórios | **0** |
| sábado | 3 | cidades atendidas | **0** (só "e região") |

### NAP (nome, endereço, telefone) e horário

| Onde | Nome | Endereço | Telefone | Horário |
|---|---|---|---|---|
| Onde estamos | Pool House | Av. Cap. Manoel Prata, 1009 · São Benedito, Uberaba - MG, 38022-120 (em 2 linhas; o " - " entre elas fica oculto) | WhatsApp (34) 99181-0005 | Seg a sex 8h–18h / Sábado 8h–12h / Domingo fechado |
| Rodapé | © 2026 Pool House | Av. Cap. Manoel Prata, 1009 - São Benedito, Uberaba - MG, 38022-120 | (34) 99181-0005 | igual |
| FAQ (visível e JSON-LD) | Pool House | igual | (34) 99181-0005 | "De segunda a sexta, das 8h às 18h, e aos sábados, das 8h às 12h…" |
| JSON-LD | Pool House | "Av. Cap. Manoel Prata, 1009 - São Benedito", Uberaba, MG, 38022-120, BR | +55 34 99181-0005 | Mo–Fr 08:00–18:00, Sa 08:00–12:00 |
| llms.txt | Pool House | igual ao rodapé | (34) 99181-0005 + wa.me | igual |
| Links do Maps (4 links + iframe) | Pool House + endereço completo na busca | ok | — | — |
| og.jpg | logo | — | WhatsApp (34) 99181-0005 | — |

**Não há nenhuma divergência de número, CEP, bairro ou horário.** As únicas diferenças são de formatação: "Uberaba-MG" (meta description, og, manifest, llms.txt, JSON-LD `description`) contra "Uberaba - MG" (endereços), e o telefone em formato internacional no JSON-LD, que é o correto. Falta confirmar o nome e o endereço exatos do Perfil da Empresa no Google (veja o problema 9).

### Dados estruturados

- O JSON é válido (parse OK). Os tipos e propriedades conferem com o vocabulário do schema.org: `Store` + `HomeAndConstructionBusiness`, `PostalAddress`, `OpeningHoursSpecification`, `City`/`AdministrativeArea`, `OfferCatalog`/`Service`, `ContactPoint`, `WebSite`, `FAQPage`.
- O FAQ do JSON-LD bate **palavra por palavra** com o FAQ visível: 6 de 6 perguntas e 6 de 6 respostas, conferido por script.
- O Rich Results Test e o validator.schema.org não abrem no sandbox. Rodar os dois depois do deploy.

## O que funcionou bem

- Velocidade excelente: 99 no celular e 100 no computador, CLS 0, TBT 0, 251 KiB na carga inicial do celular. As imagens têm width/height e lazy-load, a fonte tem preload e não há JS de terceiros na carga.
- NAP e horário idênticos em todos os lugares, inclusive no JSON-LD e no llms.txt. Os links do Maps buscam por nome + endereço completo.
- FAQ visível igual ao JSON-LD. **Não** usaram `aggregateRating` próprio em LocalBusiness (avaliação "self-serving" não gera estrela e viola as diretrizes). Correto.
- Todo o conteúdo está no HTML estático. As animações só escondem conteúdo depois que o JS roda, então crawlers de IA que não executam JS (GPTBot, ClaudeBot, PerplexityBot) leem tudo. O robots.txt libera esses robôs e existe um llms.txt coerente.
- O H1 tem serviço + cidade. Há canonical, `lang="pt-BR"`, og:locale e og:image 1200×630 com 77 KB (dentro do limite de 300 KB do WhatsApp).
- Toda mensagem de WhatsApp sai com "Vim pelo site" e o serviço escolhido. Isso já permite contar os leads do site manualmente.

## Problemas

### 1. CRÍTICO: o site está configurado para indexar o endereço de prévia
- **Onde:** `index.html` (canonical, og:url, og:image, twitter:image, 8 URLs no JSON-LD), `robots.txt`, `sitemap.xml`, `llms.txt`. São 17 ocorrências de `poolhouse-previa.netlify.app`, mais `<meta name="robots" content="index, follow">`.
- **O que está errado:** a página manda o Google indexar e consolidar tudo numa URL que tem "previa" no nome. Se o cliente depois usar um domínio próprio, o canonical e o JSON-LD vão apontar para uma URL que redireciona, e as citações e links (de IA inclusive) terão ficado na URL temporária. O README já lista a troca como pendência, mas nada impede publicar antes dela.
- **Por que importa:** é a URL que vai para o Perfil da Empresa no Google, para o Search Console e para as respostas de IA. Trocar depois custa sinal e retrabalho.
- **Screenshot:** `evidencia-01-dominio-previa.jpg`
- **Sugestão:** decidir o domínio antes de ir ao ar (perguntar ao cliente se já tem domínio no registro.br). Enquanto for só prévia, servir `X-Robots-Tag: noindex` ou `<meta name="robots" content="noindex">`. No lançamento, trocar as 17 URLs de uma vez, de preferência gerando todas a partir de uma única variável num script de build, e só então cadastrar no Search Console e no Perfil da Empresa.

### 2. CRÍTICO: a página não diz o que a empresa faz com piscinas
- **Onde:** H1, serviços, FAQ e JSON-LD (celular e computador).
- **O que está errado:** "Piscinas e SPA de alto padrão" não diz se a Pool House constrói, vende, instala ou reforma. Construção, hidromassagem, aquecimento, limpeza e tratamento da água, reforma e produtos aparecem **0 vezes**. "Loja de piscinas" só aparece dentro de uma citação. Até o FAQ menciona "depois da obra" sem nunca dizer que faz obra.
- **Por que importa:** as buscas que trazem dinheiro ("construção de piscina Uberaba", "aquecimento de piscina Uberaba", "loja de piscina Uberaba") e as perguntas a IA ("quem constrói piscina em Uberaba?") não têm o que encontrar. Uma IA não vai afirmar que a Pool House constrói piscinas com base neste texto.
- **Screenshot:** `evidencia-03-palavras-chave.jpg`, `computador-03-servicos.jpg`, `celular-03-servicos.jpg`
- **Sugestão:** não escrever nada disso por conta própria. Perguntar ao cliente, item a item: constrói piscinas? de quais tipos (alvenaria, vinil, fibra)? faz reforma? SPA pronto ou construído? instala aquecimento (de que tipo)? o que a loja vende? Só depois disso usar os termos confirmados no H1, nos H3, no title, no JSON-LD (`knowsAbout`, `Service`) e no llms.txt.

### 3. IMPORTANTE: pouco conteúdo e uma página só para todos os serviços (GEO fraco)
- **Onde:** seção Serviços (uma frase de 15 a 20 palavras por serviço) e FAQ ("Qual é o prazo?" responde "Depende…"). São 575 palavras no total.
- **Teste das perguntas que alguém faria a uma IA:**

| Pergunta | O site responde de forma citável? |
|---|---|
| Endereço / telefone / horário da Pool House Uberaba | **Sim**: completo e consistente |
| Quem constrói piscina em Uberaba? | **Não**: nunca diz que constrói |
| Manutenção de piscina em Uberaba aberta no sábado? | **Parcial**: diz que faz manutenção e que a loja abre sábado das 8h às 12h, mas não diz se a manutenção atende sábado, se é visita em casa, avulsa ou mensal |
| Loja de piscinas em Uberaba | **Parcial**: é `Store`, mas não diz o que vende |
| SPA / hidromassagem em Uberaba | **Fraco**: "hidromassagem" não aparece |
| Aquecimento de piscina em Uberaba | **Não** |
| O que a automação faz? | **Não**: "mais conforto e menos preocupação" não informa nada |
| Prazo / custo | **Não**: "Depende" |

- **Por que importa:** o Google ranqueia uma página por intenção de busca, e as IAs citam trechos que respondem de forma direta. Uma página com uma frase por serviço basta para a busca pelo nome da marca, não para as buscas de serviço.
- **Screenshot:** `computador-03-servicos.jpg`, `computador-05-faq.jpg`, `celular-05-faq.jpg`
- **Sugestão:** com as respostas do cliente, criar uma página por serviço confirmado (por exemplo `/manutencao-de-piscinas-uberaba/`, `/automacao-de-piscinas/`, `/spa/` e, se confirmado, `/construcao-de-piscinas-uberaba/`). Cada página deve ter o que está incluído, como funciona, as cidades atendidas, fotos reais, FAQ próprio e o botão de WhatsApp. Reescrever as respostas do FAQ começando pela resposta direta, em 1 ou 2 frases. Não criar páginas por cidade que a empresa não atende (doorway pages).

### 4. IMPORTANTE: avaliações e prova social com risco
- **Onde:** seção Avaliações, hero, meta description, og:description, og.jpg, llms.txt.
- **O que está errado:** os trechos aparecem entre aspas e assinados como "Cliente, avaliação no Google", mas a nota diz que são "trechos que resumem", e o README confirma que precisam ser trocados por frases literais. O llms.txt afirma que "uma cliente chamou" a Pool House de "a melhor loja de piscinas de luxo…", o que precisa ser confirmado como literal. O "5,0" aparece sem número de avaliações em 7 lugares, um deles gravado dentro da imagem og.jpg. O link "Ver avaliações no Google" é uma busca no Maps, não o perfil.
- **Por que importa:** paráfrase apresentada como depoimento é um problema de confiança e de publicidade. Uma IA pode repetir essas frases como se fossem avaliações reais. Se a nota cair para 4,9, sete lugares ficam desatualizados.
- **Screenshot:** `celular-04-avaliacoes.jpg`, `computador-04-avaliacoes.jpg`
- **Sugestão:** usar só trechos literais, com autorização, nome ou inicial e mês/ano. Ou tirar as aspas e manter a frase "Os clientes destacam…", que já existe. Pedir ao cliente o número atual de avaliações e o link de compartilhamento do Perfil da Empresa. Não adicionar `aggregateRating`.

### 5. IMPORTANTE: JSON-LD incompleto para SEO local
- **Onde:** bloco `Store`/`HomeAndConstructionBusiness`.
- **O que falta:**
  - `geo` (latitude e longitude), recomendado pelo Google.
  - `sameAs`: nenhum perfil listado, nem o Perfil da Empresa.
  - `priceRange`, também recomendado.
  - `hasMap` usa uma URL de busca, não a URL do lugar.
  - `image` é a arte og.jpg com texto, não uma foto da loja.
  - Os `Service` não têm `description` nem `provider`.
  - O `logo` (webp transparente com letras prateadas) quase some sobre fundo branco, que é como o Google exibe logos.
- **Por que importa:** o JSON-LD é o que liga o site à entidade do Perfil da Empresa e ao Knowledge Graph.
- **Screenshot:** `evidencia-04-logo-jsonld-sobre-branco.jpg`
- **Sugestão:**
  - Pedir ao cliente o link do Perfil da Empresa (e usar no `sameAs` e no `hasMap`), as redes sociais, a faixa de preço que aceita divulgar e uma foto da fachada.
  - Copiar as coordenadas do pino no Maps.
  - Gerar uma versão da logo sobre fundo marinho (PNG ou JPG quadrado) só para o `logo`.

### 6. IMPORTANTE: título curto e descrição que corta
- **Onde:** `<title>` e meta description.
- **O que está errado:** o título usa 370 de cerca de 600 px, sem "MG" e com só um serviço. A descrição tem 161 caracteres (~1073 px): no computador perde "orçamento no WhatsApp", no celular perde metade do texto. Antes da cidade vem a marca, que o usuário já vê na URL.
- **Screenshot:** `evidencia-02-titulo-descricao-serp.jpg`
- **Sugestão (só com dados conhecidos):**
  - Título: "Piscinas, SPA e Manutenção em Uberaba-MG | Pool House" (53 caracteres, ~530 px). Se a construção for confirmada: "Construção de Piscinas e SPA em Uberaba-MG | Pool House" (55 caracteres, ~544 px).
  - Descrição: "Piscinas e SPA de alto padrão em Uberaba-MG: automação, manutenção e assistência técnica. Sábado até 12h. Orçamento no WhatsApp." (128 caracteres, ~866 px).

### 7. IMPORTANTE: todas as fotos são ilustrações geradas por código
- **Onde:** topo, serviços e galeria (alts com "(imagem ilustrativa)").
- **Por que importa:** não há nenhum sinal de experiência real (o E-E-A-T do Google), nenhuma chance no Google Imagens e nada para reaproveitar no Perfil da Empresa. "Galeria de piscinas" sem nenhuma piscina da empresa enfraquece a prova social.
- **Screenshot:** `computador-09-galeria-ilustrativa.jpg`, `celular-01-primeira-tela.jpg`
- **Sugestão:** pedir fotos reais das obras, da loja, da fachada e da equipe, com cidade e ano de cada uma. Escrever alts descritivos e verdadeiros. Não lançar com a galeria ilustrativa: melhor esconder a seção até as fotos chegarem.

### 8. IMPORTANTE: cache "immutable" de 1 ano conflita com "troque as fotos mantendo o nome"
- **Onde:** `netlify.toml` e `site/_headers` (`/img/*` com max-age=31536000, immutable), contra o README e o comentário da galeria ("mantenha os nomes dos arquivos").
- **Por que importa:** quem já visitou o site (o próprio dono, por exemplo) vai continuar vendo as ilustrações por até um ano depois da troca pelas fotos reais.
- **Screenshot:** `evidencia-06-cache-imutavel.jpg`
- **Sugestão:** ao trocar uma foto, trocar também o nome do arquivo (`-v2` ou um hash). Outra opção é usar um `max-age` curto em `/img/*`. Manter os cabeçalhos num lugar só (hoje estão duplicados em `netlify.toml` e `_headers`).

### 9. DETALHE: NAP consistente, mas faltam confirmações e o "toque para ligar"
- **Onde:** Onde estamos, rodapé e FAQ.
- **O que está errado:**
  - Não existe nenhum link `tel:` no site (0 encontrados): o número só abre o WhatsApp.
  - A formatação alterna entre "Uberaba-MG" e "Uberaba - MG".
  - O nome e o endereço do Perfil da Empresa no Google não foram conferidos. Pode ser "Av. Cap." ou "Avenida Capitão", "Pool House" ou outra variação.
  - Não há razão social nem CNPJ no rodapé.
- **Screenshot:** `celular-06-onde-estamos.jpg`, `computador-06-onde-estamos.jpg`, `computador-07-rodape.jpg`, `celular-07-rodape.jpg`
- **Sugestão:** pedir ao cliente um print do Perfil da Empresa e copiar nome e endereço letra por letra. Perguntar se o número aceita ligação; se aceitar, adicionar um link `tel:+5534991810005` ao lado do WhatsApp. Pedir razão social e CNPJ para o rodapé. Padronizar "Uberaba - MG".

### 10. DETALHE: arquivos de apoio com sobras da paleta antiga
- **O que está errado:**
  - `site.webmanifest` usa `theme_color`/`background_color` #0D2A31, enquanto o site usa #0D2238.
  - O `404.html` está todo na paleta antiga (verde-petróleo, botão #5BE3D4), sem logo, sem WhatsApp e sem endereço.
  - Não existe `/favicon.ico`, então os pedidos automáticos caem no 404.
  - O H2 das avaliações ("5,0 de nota no Google") não tem nenhuma palavra útil.
  - `changefreq`/`priority` do sitemap são ignorados pelo Google (inofensivo).
- **Screenshot:** `evidencia-05-cores-manifest-404.jpg`, `celular-08-pagina-404.jpg`, `computador-08-pagina-404.jpg`
- **Sugestão:**
  - Alinhar as cores do manifest e do 404 com `--bg` e `--accent`.
  - Colocar no 404 a logo, o botão de WhatsApp e links para os serviços.
  - Adicionar `favicon.ico` com 48×48.
  - Trocar o H2 por "Avaliações dos clientes no Google", mantendo o "5,0" grande como destaque visual.

### 11. IMPORTANTE: não há como medir o resultado
- **Onde:** o site inteiro. Não há analytics, nem evento de clique no WhatsApp, nem UTM para o link do Perfil da Empresa.
- **Por que importa:** sem medição não dá para provar ao cliente que o SEO traz contatos, nem separar o que vem do Google do que vem do Maps.
- **Sugestão:** instalar uma ferramenta sem cookies (Plausible ou Umami) ou o GA4 com aviso de LGPD. Medir os cliques em `wa.me`. Usar `?utm_source=google&utm_medium=organic&utm_campaign=perfil` no site cadastrado no Perfil. Configurar o Search Console no domínio final.

## O que pedir ao cliente (sem inventar nada)
1. Domínio próprio (já tem? em nome de quem?).
2. Serviços exatos:
   - Construção (quais tipos de piscina)
   - Reforma
   - SPA (pronto ou construído; marcas)
   - Aquecimento (de que tipo)
   - Automação (o que controla, quais sistemas)
   - Manutenção (avulsa ou mensal, visita em casa, atende sábado?)
   - O que a loja vende
3. Lista das cidades atendidas.
4. Link do Perfil da Empresa no Google, as categorias cadastradas, o nome exato e o número atual de avaliações.
5. Trechos literais de avaliações, com autorização para publicar.
6. Fotos reais (obras, loja, fachada, equipe), com cidade e ano.
7. Redes sociais, razão social e CNPJ, e-mail, e se o número aceita ligação.
8. Prazos e faixas de preço, se quiser divulgar, e as formas de pagamento.
9. O arquivo vetorial da logo.
