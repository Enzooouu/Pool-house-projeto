# Avaliação — Diretor de arte (rodada 3)

**Nota: 8/10** (rodada 1: 5; rodada 2: 7)

Veredito: o site agora é coerente e calmo. O topo é marinho limpo, com a logo como imagem principal à esquerda e o texto à direita. Os serviços viraram cards com ícone, a tipografia e os botões formam um sistema, e todos os cantos concêntricos fecham. Quase todos os 12 pontos da rodada 2 foram resolvidos. O que impede o 9 é um defeito que **quebra o layout entre 1000 e 1279px**: o mapa fica com 55px de largura. Somam-se dois acabamentos do topo. Com essas três correções, eu aprovaria.

Como medi: Playwright em 390 (DPR 2, toque), 768, 1024×768, 1280×720/800, 1366×768 e 1440×900, com barra de rolagem clássica. Medidas com getComputedStyle e getBoundingClientRect, varredura automática de cantos concêntricos, detector de palavra sozinha e de quebra em hífen. Testei hover com o mouse real, foco, menu aberto, a barra fixa e a barra inferior, e as dobras em notebooks.

## Solução visual sem fotos (como foi pedido julgar)
- **Topo:** fundo marinho com dois brilhos radiais suaves, sem textura, e a logo grande como "imagem" à esquerda. É limpo, honesto e reconhecível. É a melhor solução possível sem foto.
- **Serviços:** cards brancos com ícone de linha num quadrado marinho de 56px. Funciona e é consistente, mas é a linguagem mais comum de site de software (ícone + título + texto + botão). Não parece alto padrão; parece organizado. Os ícones também têm tamanho ótico desigual (o desenho da automação mede 22×40px, os outros ~40×38px dentro do mesmo quadrado). Aceitável como provisório.

## Cantos concêntricos
Todos OK em 390/768/1024/1280/1440 (raio externo 40 = interno 28 + folga 12):
- card de serviço › botão;
- **ícone do card (raio 16, a 24px do canto: 16 + 24 = 40)**;
- formulário › botão;
- card da loja › botões;
- mapa › moldura (≥1280);
- menu aberto › links e botões.

Nenhuma falha real. As únicas linhas marcadas pela varredura vêm do menu fechado e não valem; com o menu aberto, a folga é 12/12.

## Status dos problemas da rodada 2
| # | Problema | Status | Evidência |
|---|---|---|---|
| 1 | Fundo do topo sujo / logo como foto | **Corrigido** | Marinho limpo; cards com ícones (`computador-00`, `computador-02`) |
| 2 | Botões fixos repetidos | **Parcial** | Sem atalho flutuante a partir de 1280; no celular o "Ligar" da barra some quando a barra inferior aparece. Entre 1000 e 1279 a barra inferior repete o WhatsApp do cabeçalho (problema 4) |
| 3 | Topo com 7 níveis, nota abaixo da dobra | **Corrigido em grande parte** | 6 níveis, status da loja fora do topo. O 5,0 termina em 674px a 1024×768, 681 a 1280×720, 693 a 1366×768: sempre visível. Sobram os botões desalinhados (problema 2) |
| 4 | Menu fora do eixo | **Corrigido** | Centro do menu 713 = centro da página a 1440 (−28px a 1280, −50 a 1024, imperceptível) |
| 5 | Barra fixa apertada a 1024 | **Corrigido** | Entre 1000 e 1199 o telefone vira "Ligar" |
| 6 | Hover dos chips | **Corrigido** | Borda vai de #6F8399 para #0D2238 com o mouse real |
| 7 | Botão do formulário fora da coluna | **Corrigido** | Largura total, concêntrico (`computador-03`) |
| 8 | Rodapé desalinhado | **Corrigido** | Primeira linha das 4 colunas na mesma altura (6036px a 1280) |
| 9 | Lista ímpar e "5,O" | **Corrigido** | O último item ocupa as 2 colunas; número em Figtree 300 (`computador-04`) |
| 10 | Quebras de linha | **Parcial** | FAQ e "(opcional)" resolvidos; sobra o problema 6 |
| 11 | Véu do menu apagando o fechar | **Corrigido** | Botão de fechar acima do véu; 8px entre WhatsApp e Ligar (`celular-01`) |
| 12 | Coluna vazia na FAQ | **Corrigido** | Título fixo ao rolar (`computador-05`) |

## Problemas atuais

### 1. CRÍTICO — O mapa vira uma tira de 55px entre 1000 e 1279px
- **Onde:** seção "Loja e contato", a 1024 (iPad na horizontal, notebook pequeno) e em qualquer largura de 1000 a 1279.
- **O quê:** a grade de 12 colunas começa em 1000px, mas o mapa só recebe posição (`grid-column: 6 / 13`) a partir de 1280. No meio do caminho ele cai numa única coluna: o cartão tem 55px de largura e a moldura do mapa 31×23px. O resultado é uma tira vertical vazia ao lado do card da loja.
- **Por que importa:** é o único elemento quebrado do site, e numa largura comum.
- **Screenshot:** `w1024-01-mapa-espremido.jpg`
- **Sugestão:** dar `grid-column: 6 / 13` ao mapa já no bloco `min-width: 1000px` (ou manter tudo empilhado até 1280).

### 2. IMPORTANTE — Botões do topo sempre empilhados e com larguras diferentes
- **Onde:** topo, de 1000 a 1440.
- **O quê:** "Pedir orçamento no WhatsApp" (340px) e "Manutenção ou conserto" (292px) não cabem lado a lado na coluna de texto (628px a 1440). O `flex-wrap` joga o 2º para baixo e as duas pílulas ficam desalinhadas à direita, empilhadas sem intenção. Acontece em todas as larguras de computador que medi (topos 535/603 a 1440, 482/550 a 1024).
- **Screenshot:** `computador-01-topo-botoes-e-ligar.jpg`, `computador-00-primeira-tela.jpg`
- **Sugestão:** ou lado a lado (textos mais curtos, por exemplo "Pedir orçamento" e "Manutenção", ou uma coluna de texto mais larga), ou empilhados de propósito com a mesma largura.

### 3. DETALHE — "Ligar (34) 99181-0005" com dois sublinhados separados
- **Onde:** topo, celular e computador.
- **O quê:** o link é `inline-flex` com `gap: 8px`, então "Ligar" e o número viram itens separados, cada um com seu sublinhado e um buraco entre eles. Parecem dois links.
- **Screenshot:** `computador-01-topo-botoes-e-ligar.jpg`, `celular-00-primeira-tela.jpg`
- **Sugestão:** pôr o texto num único `span` (o gap só entre o ícone e o texto) ou tirar o sublinhado e usar peso/cor.

### 4. DETALHE — Barra inferior aparece no computador de 1000 a 1279
- **Onde:** 1024 e 1280 menos a barra de rolagem.
- **O quê:** a barra de celular (Ligar + WhatsApp, 48px) ocupa toda a largura de um notebook pequeno, enquanto o cabeçalho fixo já mostra WhatsApp: dois WhatsApp na mesma tela.
- **Screenshot:** `w1024-02-dock-no-computador.jpg`
- **Sugestão:** esconder a barra inferior a partir de 1000px, como já é feito a partir de 1280.

### 5. DETALHE — Card de manutenção com vazio e ícones desiguais
- **Onde:** serviços, a partir de 700px.
- **O quê:**
  - Na 2ª linha, o card de manutenção tem 105px entre o texto e o botão (os outros têm 28px), porque o card da loja ao lado é mais alto por causa do endereço e do horário.
  - O ícone da automação (celular) é visivelmente mais fino e estreito que os outros três.
- **Screenshot:** `computador-02-cards-icones.jpg`
- **Sugestão:** alinhar o botão por baixo de propósito (é o que já ocorre, então ok) ou equilibrar o conteúdo; redesenhar o ícone de automação na mesma caixa ótica dos outros (~36–40px).

### 6. DETALHE — Endereço do card da loja quebra no hífen a 768
- **Onde:** card "Loja de equipamentos", 768.
- **O quê:** "Av. Cap. Manoel Prata, 1009 -" / "São Benedito": o separador fica no fim da linha.
- **Screenshot:** `w768-01-servicos.jpg`
- **Sugestão:** usar vírgula no lugar de " - " ou `.nw` em "1009 - São Benedito".

## Depende do cliente
- Fotos reais das obras e da loja (para trocar os ícones dos cards e dar uma imagem ao topo).
- Número de avaliações no Google.
- Trechos literais de avaliações com nome autorizado.
- Logo em vetor.
- Quais obras podem aparecer com cidade ou bairro.

## Screenshots (nesta pasta)
`celular-00-primeira-tela.jpg`, `celular-99-pagina-inteira.jpg`, `computador-00-primeira-tela.jpg`, `computador-99-pagina-inteira.jpg`, `w1024-00-primeira-tela.jpg`, `w1024-01-mapa-espremido.jpg`, `w1024-02-dock-no-computador.jpg`, `computador-01-topo-botoes-e-ligar.jpg`, `computador-02-cards-icones.jpg`, `computador-03-orcamento.jpg`, `computador-04-avaliacoes.jpg`, `computador-05-duvidas.jpg`, `computador-06-loja.jpg`, `celular-01-menu-aberto.jpg`, `celular-02-cards-e-dock.jpg`, `celular-03-formulario.jpg`, `celular-04-duvidas.jpg`, `w768-01-servicos.jpg`.
