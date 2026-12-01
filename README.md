# Pool House — prévia do site

Site de uma página para a Pool House, loja e empresa de serviços para piscinas em Uberaba-MG.
HTML, CSS e JS puros, sem build: a pasta publicada é `site/`.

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

## Antes de lançar de verdade

- Trocar as fotos ilustrativas pelas fotos das obras.
- Substituir os três trechos de avaliação por frases literais das avaliações do Google.
- Pedir ao cliente o arquivo vetorial da logo (a atual foi recortada de um print e aparece no topo, no rodapé e na imagem de compartilhamento).
- Trocar o domínio `poolhouse-previa.netlify.app` em `index.html`, `sitemap.xml`, `robots.txt` e `llms.txt`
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
