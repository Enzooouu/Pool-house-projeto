# Pool House — prévia do site

Site de uma página para a Pool House, loja e empresa de serviços para piscinas em Uberaba-MG.
HTML, CSS e JS puros, sem build: a pasta publicada é `site/`.

## Estrutura

```
site/
  index.html          página inteira (CSS e JS embutidos)
  img/                imagens WebP (ilustrações provisórias e logo)
  assets/fonts/       Marcellus (títulos) e Figtree (texto), licença OFL
  _headers            cabeçalhos da Netlify: segurança, cache e o noindex da prévia
  og.jpg              imagem de compartilhamento (WhatsApp, redes)
  logo-pool-house.png logo em fundo marinho (usada nos dados estruturados)
  robots.txt, sitemap.xml, llms.txt, site.webmanifest, 404.html, favicon.ico
tools/
  render/             gera as imagens ilustrativas de água (WebGL + Playwright)
  logo/               recorte da logo a partir do print enviado
  og.html             modelo da imagem de compartilhamento
  deploy.py           publica site/ na Netlify (poolhouse-previa)
  lancar.py           troca o domínio da prévia pelo definitivo e libera a indexação
netlify.toml          pasta publicada
relatorios/revisao/   revisão por personas (avaliações, screenshots e lista unificada)
```

## Imagens

As imagens de piscina são ilustrações geradas por código ("imagem ilustrativa" no texto alternativo e no rodapé).
A galeria foi retirada até chegarem as fotos reais das obras: ilustração em galeria passa a impressão de obra inventada.

Onde as ilustrações aparecem hoje:

| Onde | Arquivos | Proporção |
| --- | --- | --- |
| Fundo do topo | `hero-dia-900.webp`, `hero-dia-1400.webp` | 4:5 |
| Serviço: Piscinas e SPA | `servico-spa-700.webp`, `servico-spa-1200.webp` | 4:3 |
| Serviço: Automação | `servico-automacao-700.webp`, `servico-automacao-1200.webp` | 4:3 |
| Serviço: Manutenção | `servico-manutencao-700.webp`, `servico-manutencao-1200.webp` | 4:3 |

Para trocar por fotos reais, use **nomes de arquivo novos** (por exemplo `servico-spa-obra-700.webp`) e atualize o `src`,
o `srcset` e o `alt` no `index.html`: as imagens ficam em cache por 1 ano, então reaproveitar o nome faria quem já visitou
continuar vendo a ilustração. Retire "(imagem ilustrativa)" dos textos alternativos e o aviso do rodapé.
Com as fotos das obras, vale voltar com uma galeria (seção entre Avaliações e Orçamento) e com o item "Galeria" no menu.

Para converter fotos em WebP leve (exemplo com Python/Pillow):

```bash
python3 -c "from PIL import Image; im=Image.open('foto.jpg'); im.thumbnail((1200,1200)); im.save('servico-spa-obra-1200.webp', quality=72)"
```

## Antes de lançar de verdade

Confirmar com o cliente (nada disso foi inventado no site):

- Fotos reais das obras, da loja e da equipe.
- Número de avaliações no Google, trechos literais com autorização e o link do Perfil da Empresa.
- Se a empresa constrói piscinas do zero, de que tipos, se faz projeto e reforma; processo, prazos médios e garantia.
- Se o número (34) 99181-0005 recebe ligação (o site tem botões "Ligar" com esse número, que é o telefone do perfil do Google).
- Atendimento de urgência ou fora do horário; se atende piscina feita por outra empresa.
- Produtos e marcas da loja; o que a automação controla; cidades e bairros atendidos.
- Instagram, CNPJ, tempo de mercado, e-mail; logo em vetor (a atual foi recortada de um print).

Quando houver domínio próprio:

```bash
python3 tools/lancar.py https://www.dominio-da-pool-house.com.br
python3 tools/deploy.py
```

Depois de publicar no domínio próprio:

1. Na Netlify, adicionar o domínio e marcar como principal (o endereço `netlify.app` passa a redirecionar).
2. No Google Search Console, cadastrar o domínio e enviar `sitemap.xml`.
3. No Perfil da Empresa no Google, trocar o site para o domínio novo.
4. Rodar o Teste de pesquisa aprimorada do Google na página para conferir os dados estruturados.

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
