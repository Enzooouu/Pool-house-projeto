# Pool House — prévia do site

Site de uma página para a Pool House, loja e empresa de serviços para piscinas em Uberaba-MG.
HTML, CSS e JS puros, sem build: a pasta publicada é `site/`.

## Como abrir e testar

- **Mais simples:** dois cliques em `site/index.html`. Abre no navegador e tudo funciona; só o mapa e o WhatsApp precisam de internet.
- **Ainda mais simples:** `relatorios/previa-pool-house.html` é um arquivo único, com tudo embutido. Dá para mandar no WhatsApp e abrir no celular.
- **Igual a um site de verdade:** dentro da pasta `site`, rode o comando abaixo e abra http://localhost:8000.

```bash
python3 -m http.server 8000
```

## O que tem na página

- **Cabeçalho:** fica no alto ao rolar; fora do topo ganha fundo e a logo pequena. No celular, os links ficam no Menu.
- **Topo:** logo da Pool House, "Piscinas e SPA de alto padrão em Uberaba", botão do WhatsApp, nota 5,0 e aberto/fechado agora.
- **Serviços:** Piscinas e SPA, Automação, Manutenção e assistência técnica. O botão de cada um já marca o serviço no orçamento.
- **Avaliações:** 5,0 no Google, os pontos elogiados e três trechos resumidos.
- **Galeria:** seis imagens ilustrativas que abrem grandes ao tocar.
- **Do primeiro contato ao pós-venda:** quatro etapas.
- **Peça seu orçamento:** opções de tocar (nada vem marcado), tamanho aproximado, nome, bairro e recado; a mensagem monta ao vivo e abre pronta no WhatsApp.
- **Perguntas frequentes:** o mesmo texto está no bloco `FAQPage` do `<head>`. Mudou um, mude o outro.
- **Onde estamos:** endereço, horário com o dia de hoje marcado, aberto/fechado, WhatsApp, Como chegar, Ligar e mapa.
- **WhatsApp flutuante:** some quando outro botão de contato está na tela ou enquanto a pessoa digita.

## Estrutura

```
site/
  index.html          página inteira (CSS e JS embutidos)
  img/                imagens WebP (placeholders e logo)
  assets/fonts/       Bricolage Grotesque (subconjunto latino, licença OFL)
  og.jpg              imagem de compartilhamento (WhatsApp, redes)
  robots.txt, sitemap.xml, llms.txt, site.webmanifest, 404.html
tools/
  render/             gera as imagens ilustrativas de água (WebGL + Playwright)
  logo/               recorte da logo a partir do print enviado
  og.html             modelo da imagem de compartilhamento
netlify.toml          publicação e cabeçalhos de cache
```

## Trocar as imagens ilustrativas pelas fotos reais

Todas as imagens de piscina são ilustrações geradas por código, marcadas como "imagem ilustrativa".
Para trocar, mantenha os nomes dos arquivos em `site/img/` (cada imagem tem dois tamanhos):

| Onde aparece | Arquivos | Proporção |
| --- | --- | --- |
| Topo (computador) | `hero-dia-900.webp`, `hero-dia-1400.webp` | 4:5 (vertical) |
| Topo (celular) | `hero-dia-m-800.webp`, `hero-dia-m-1200.webp` | 4:3 |
| Serviço: Piscinas e SPA | `servico-spa-700.webp`, `servico-spa-1200.webp` | 4:3 |
| Serviço: Automação | `servico-automacao-700.webp`, `servico-automacao-1200.webp` | 4:3 |
| Serviço: Manutenção | `servico-manutencao-700.webp`, `servico-manutencao-1200.webp` | 4:3 |
| Galeria 1 a 6 | `galeria-01-600.webp` … `galeria-06-1200.webp` | 4:5, 5:4, 3:2, 4:5, 1:1, 3:2 |

Os pontos a trocar estão marcados com `TROCAR` no `index.html`. Depois de trocar, atualize no `index.html` o `alt` e a legenda (`figcaption`) de cada foto,
retire "(imagem ilustrativa)" dos textos alternativos e o aviso "Imagens ilustrativas" da galeria e do rodapé.

Para converter fotos em WebP leve (exemplo com Python/Pillow):

```bash
python3 -c "from PIL import Image; im=Image.open('foto.jpg'); im.thumbnail((1200,1200)); im.save('galeria-01-1000.webp', quality=72)"
```

## Confirmar com o dono

Procure por `CONFIRMAR COM O DONO` no `index.html`: as quatro etapas de "Do primeiro contato ao pós-venda" foram escritas a partir do que a empresa e os clientes contam, e precisam de confirmação. Também confirme se o número (34) 99181-0005 atende ligação, além do WhatsApp (há um botão Ligar).

## Velocidade (Lighthouse, celular)

| Desempenho | Acessibilidade | Boas práticas | SEO |
| --- | --- | --- | --- |
| 99 | 100 | 100 | 100 |

Relatórios completos em `relatorios/`. A configuração de cache está pronta para Netlify (`netlify.toml` e `site/_headers`), Vercel (`vercel.json`) e Apache/Hostinger (`site/.htaccess`).

## Antes de lançar de verdade

- Trocar as fotos ilustrativas pelas fotos das obras.
- Substituir os três trechos de avaliação por frases literais das avaliações do Google.
- Pedir ao cliente o arquivo vetorial da logo (a atual foi recortada de um print e aparece no topo, no rodapé e na imagem de compartilhamento).
- Trocar o domínio `pool-house-previa.cqua-rime--rojeto.workers.dev` em `index.html`, `sitemap.xml`, `robots.txt` e `llms.txt`
  quando houver domínio próprio.

## Prévia em arquivo único

`relatorios/previa-pool-house.html` tem tudo embutido e abre direto no celular ou no computador, sem servidor.
Para gerar de novo depois de mexer no site:

```bash
python3 tools/build_preview.py
```

## Regerar as imagens

```bash
node tools/render/render.mjs
```

```bash
python3 tools/render/export.py
```
