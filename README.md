# Pool House — prévia do site

Site de uma página para a Pool House, loja e empresa de serviços para piscinas em Uberaba-MG.
HTML, CSS e JS puros, sem build: a pasta publicada é `site/`.

## Estrutura

```
site/
  index.html          página inteira (CSS e JS embutidos)
  img/                logo em WebP (três tamanhos)
  assets/fonts/       Marcellus (títulos) e Figtree (texto), licença OFL
  _headers            cabeçalhos da Netlify: segurança, cache e o noindex da prévia
  og.jpg              imagem de compartilhamento (WhatsApp, redes)
  logo-pool-house.png logo em fundo marinho (usada nos dados estruturados)
  robots.txt, sitemap.xml, llms.txt, site.webmanifest, 404.html, favicon.ico
tools/
  render/             gerador das antigas ilustrações de água (não usadas na prévia atual)
  logo/               recorte da logo a partir do print enviado
  og.html             modelo da imagem de compartilhamento
  deploy.py           publica site/ na Netlify (poolhouse-previa)
  lancar.py           troca o domínio da prévia pelo definitivo e libera a indexação
netlify.toml          pasta publicada
relatorios/revisao/   revisão por personas (avaliações, screenshots e lista unificada)
```

## Visual, imagens e animação

Direção "sala escura" (skill de taste, `.taste-skill/direction.json`): um campo marinho contínuo do topo ao rodapé,
onde as coisas acesas são a água, a logo e as fotos. Sem gradientes, sombras, linhas finas ou rótulos acima dos títulos.

- Topo: água animada em WebGL (cáusticas) com a logo no centro; começa depois do carregamento, pausa fora da tela
  e fica parada para quem ativou "reduzir movimento". A logo encolhe um pouco ao rolar.
- Fotos: blocos pretos no formato exato da foto (classe `slot`), com a descrição da foto que vai ali.
  - Serviços: no computador, uma foto alta fica parada à esquerda e troca conforme o serviço do lado direito
    (`data-photo` em cada `.svc__item` e o bloco `[data-stage]`); no celular cada serviço tem a sua foto 16:10.
  - Dúvidas: uma foto alta 4:5 (interior da loja) e uma quadrada sobreposta (detalhe de equipamento).
  Para pôr a foto real, troque o `<div class="slot ...">` por um `<img>` com as mesmas proporções e `border-radius: 28px`,
  usando nomes de arquivo novos (as imagens ficam em cache por 1 ano em `site/_headers`).
- Seções entram em sequência ao rolar (título, texto, foto); o "5,0" conta até a nota.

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
