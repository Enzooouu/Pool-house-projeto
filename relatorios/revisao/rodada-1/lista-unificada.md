# Rodada 1: lista única de problemas

Notas da rodada 1: dono 5, casal que quer construir 4, cliente de manutenção 4, pessoa mais velha 5, designer 5, SEO local 5.

Problemas repetidos entre personas foram unidos. Entre colchetes estão as personas que apontaram cada um (1 dono, 2 casal, 3 manutenção, 4 pessoa mais velha, 5 designer, 6 SEO). A ordem é por prioridade.

## Críticos

| # | Problema | Quem | O que foi feito |
|---|---|---|---|
| C1 | Não dá para ligar: nenhum link `tel:`, todo número abre o WhatsApp | 3, 4, 6, 1 | "Ligar" no topo, na barra fixa, no menu, no contato e no rodapé |
| C2 | Imagens são texturas de água geradas por código; a galeria tem 6 imagens quase iguais e um recado interno à mostra | 1, 2, 5, 6 | Galeria retirada até chegarem as fotos reais; textura do topo vira fundo atmosférico; ficaram só 3 imagens ilustrativas nos serviços |
| C3 | Avaliações: paráfrases entre aspas assinadas "Cliente", admitidas como resumo | 1, 2, 5, 6 | Aspas retiradas; os elogios viraram a lista "o que os clientes mais destacam", sem citação inventada |
| C4 | Nada sobre urgência ou fim de semana; aviso de aberto/fechado só no fim da página | 3 | Aviso no topo e no contato; fora do horário, "você pode deixar sua mensagem no WhatsApp"; FAQ sobre sábado |
| C5 | Domínio de prévia gravado como definitivo e indexável | 6 | Prévia com `X-Robots-Tag: noindex` na Netlify; `tools/lancar.py` troca o domínio em todos os arquivos e retira o noindex no lançamento |

## Importantes

| # | Problema | Quem | O que foi feito |
|---|---|---|---|
| I1 | Formulário: troca a escolha sem avisar, combinações sem sentido, caixas de 27 px, contraste 1,19:1, rótulos escondidos, quebra com letra 150% | 1, 2, 3, 4, 5 | Formulário refeito: opções grandes (52 px) com rótulos visíveis, 2ª pergunta muda conforme o serviço, nome/bairro/detalhe opcionais e a mensagem exata aparece antes de enviar |
| I2 | Manutenção parece só para quem construiu; mensagens não servem para conserto | 3, 2 | "Para a piscina que você já tem", "Piscina com problema? Pedir manutenção ou conserto" na primeira tela, mensagens de conserto, FAQ própria |
| I3 | A loja não aparece | 1, 3 | Cartão "Loja de equipamentos", "Loja e contato" no menu |
| I4 | Menu some ao rolar; cabeçalho sem marca | 1, 2, 3, 5 | Barra fixa com logo pequena (aparece quando a logo grande sai da tela), telefone e WhatsApp |
| I5 | Botão flutuante cobre conteúdo | 1, 3, 4, 5 | Barra "Ligar / WhatsApp" no celular e botão no computador aparecem só depois do topo e somem sobre o orçamento, o contato e o rodapé |
| I6 | Palavras que acendem sozinhas e outras animações (cortina, blocos subindo) | 1, 4, 5 | Todo movimento automático retirado |
| I7 | Letra de 14 px e alvos de toque pequenos (rodapé, FAQ, links) | 4, 3 | Mínimo de 16 px; corpo em 18 px; links do rodapé e da FAQ com 44 px de altura |
| I8 | Quebras em 768/1024/1280 e com zoom: botão em 2 linhas, abaixo da dobra; telefone partido | 4, 5 | Botões sem quebra, topo centralizado em coluna única, rodapé em 2×2 no tablet |
| I9 | Hierarquia achatada (H1 = H2, título do card = texto) | 5 | Escala nova: H1 > H2 > H3 > corpo |
| I10 | Fonte com cara de startup, não combina com a logo | 1, 5 | Marcellus (serifa clássica, como a logo) nos títulos e Figtree no texto |
| I11 | Cantos concêntricos falham (card 28 com botão 28; orçamento 42 com botão 30); 7 raios | 5 | Sistema único: raio interno 28 + padding 12 = raio externo 40 em cartões, mapa, menu e formulário |
| I12 | Botões inconsistentes: 4 alturas, 2 formatos, WhatsApp em 3 cores e sem ícone | 5, 3 | 2 alturas (56 e 44), sempre pílula, todo WhatsApp na mesma cor e com ícone |
| I13 | Ritmo de template, cartões em 3 cores sem relação, espaço vazio no card | 5 | Cartões brancos iguais, botão encostado no fim do cartão, orçamento e dúvidas na mesma faixa clara |
| I14 | Título e descrição fracos; H2 "5,0" sem palavra útil | 6 | Título "Piscinas, SPA e Manutenção em Uberaba-MG", descrição de 138 caracteres, H2 "Avaliações da Pool House no Google" |
| I15 | Logo do JSON-LD some em fundo branco | 6 | `logo-pool-house.png` com fundo marinho |
| I16 | Cache "immutable" com troca de foto mantendo o nome; cabeçalhos duplicados | 6 | `_headers` removido (fica só o netlify.toml); README manda trocar o nome do arquivo ao trocar a foto |
| I17 | Textos com afirmações não confirmadas ("do começo ao fim", "mesma equipe", "depois da obra") | 1 | Retiradas |
| I18 | Links do número sem mensagem pronta | 1 | Todo link de WhatsApp sai com "Vim pelo site" |

## Detalhes corrigidos

Manifest e 404 na paleta antiga (404 agora com logo, WhatsApp e Ligar); falta de `/favicon.ico`; foco quase invisível nas seções claras; menu do celular sem fundo escurecido; quebras de linha feias; "Onde estamos" com cara de planilha; vírgula do "5,0" colada na legenda.

## Ficaram de fora (dependem do cliente, sem inventar dados)

- Fotos reais das obras, da loja e da equipe (e voltar com a galeria).
- Número de avaliações e trechos literais com autorização; link do Perfil da Empresa no Google.
- Se a empresa constrói piscinas do zero, de que tipos, se faz projeto e reforma.
- Processo de obra, garantia, prazos médios, visita técnica (cobrada ou não).
- Se o número recebe ligação (o site usa o telefone do perfil do Google) e se há telefone fixo.
- Atendimento de urgência ou fora do horário; se atende piscina feita por outra empresa.
- Produtos e marcas da loja; o que a automação controla.
- Cidades e bairros atendidos; Instagram, CNPJ, tempo de mercado, e-mail.
- Coordenadas (`geo`), `sameAs` e `priceRange` no JSON-LD; páginas por serviço; analytics (precisa de conta e aviso de cookies).
- Domínio próprio e logo em vetor.
