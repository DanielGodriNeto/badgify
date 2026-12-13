# Critica dos badges feitos a mao vs. oficiais

Base: PNG 1200x1200 lidos em tamanho cheio, SVGs lidos e medidos. Mockup a 110px conferido.

## 0. O que os oficiais fazem (referencia)

| Badge | Texto | Fonte | Cores | Tracos | Gradiente | Respiro |
|---|---|---|---|---|---|---|
| Google AI (x8) | 2 linhas + 1 filete (titulo ~100px, "COURSE COMPLETION" ~60px) | Google Sans (geometrica, desenhada) | 3 (azul->teal, lavanda, tinta) + logo G | 1 filete de 2px; aro de 28px | 1, so no aro | Conteudo ocupa ~58% da largura; ~35% do disco e vazio |
| Databricks | 2 linhas (logo + titulo 2 linhas) | Sans de marca, outline | 1 matiz (teal) em 4 tons + preto | 0 tracos finos; tudo e massa chapada | 0 | Margem constante; padrao so no terco inferior |
| Claude Academy | 4 linhas (arco, titulo 3 linhas, "Presented to", nome) | Serifada editorial | 2 + tinta | 1 peso so (~6px, contorno da bussola) | 0 | Forma organica ocupa 4-95%, texto ocupa 60% |

Regra comum: **uma ideia por badge, uma fonte desenhada, um peso de traco, no maximo 1 gradiente, 3 cores + tinta, logo vetorial nitido, texto nunca encosta em borda.** A forma e simples e o conteudo flutua com folga.

## 1. Metricas dos feitos a mao (medido nos SVG)

| Badge | Tamanhos de fonte | Larguras de traco | Cores | Shapes | Gradientes | Raster | Fonte declarada |
|---|---|---|---|---|---|---|---|
| aws | 190/104/104/50 (4 tamanhos, 4 linhas + logo) | 22, 5 | 5 | 6 + logo | 1 | 0 | Arial |
| hackerrank rest | 300/150/64/50 | 30, 5 (tracejado) | 5 | 5 | 1 | 0 | Consolas |
| hackerrank sql | 190/50 | 30, 5 | 5 | 19 | 1 | 0 | Consolas |
| tau intro/adv | 92/78 | 30, 22, 6 | 6 | 10 | 2 | 1 PNG | Segoe UI Black / Arial Black |
| ef set | 300/110/64 | 5, 2.2 (x16 aneis) | 5 | 25 | 1 radial + sombra | 1 PNG | Arial |
| puc jokenpo | 110/108 | 14, 5 | 6 | 58 | 0 | logo recortado | Arial Black |
| puc batalha | 110/82 | 14, 12, 5 | 7 | 54 | 0 | logo recortado | Arial Black |

Nenhuma fonte declarada existe no renderizador (fc-list: 0 hits para Consolas/Arial Black). O PNG usa fallback (DejaVu/Liberation/Open Sans), entao o que o usuario ve nao e o que o SVG diz. Isso e a causa raiz de "estranho".

## 2. Problemas compartilhados (ordenados por impacto)

1. **Tipografia de sistema, com fallback imprevisivel.** Consolas, Arial, Arial Black, Segoe UI Black. Nos PNG aparecem DejaVu Sans Mono Bold, Liberation Sans, Open Sans ExtraBold. Cada badge tem "cara" diferente, e nenhuma e desenhada para display. Os oficiais usam uma familia geometrica ou serifada da marca. Este e o problema numero 1.
2. **Texto esticado a forca.** AWS usa `textLength` com `lengthAdjust="spacingAndGlyphs"` (CLOUD 190px em 690px, PRACTITIONER 104px em 900px): os glifos do Arial sao distorcidos horizontalmente. Parece "imprecisao" mesmo sem o olho saber nomear.
3. **Texto demais e em tamanhos demais.** AWS: logo + 4 linhas em 4 tamanhos. REST: GET + {} + REST API + INTERMEDIATE + logo. Oficiais: 2 linhas. A 110px, tudo abaixo de ~70px vira borrao e ainda disputa atencao.
4. **Texto toca ou cruza a moldura interna.** AWS "PRACTITIONER" (x 155-1045) atravessa o filete interno laranja; logo AWS (y 190) passa do filete (y 158). REST: "INTERMEDIATE" encosta nos tracos do tracejado. Batalha Naval: "BATALHA NAVAL" (x 250-945) encosta no filete interno do escudo. Safe area inexistente.
5. **Pesos de traco sem escala.** 30 / 22 / 14 / 12 / 6 / 5 / 2.2 convivem. Nos oficiais ha 1 peso (Claude), 1 filete (Google) ou zero (Databricks). Filetes finos (5-6px a 0.35-0.45 de opacidade) somem a 110px e so geram ruido ao redor.
6. **Decoracao sem funcao.** Filete interno duplicado em todos (7 de 7), tracejado HackerRank, 16 aneis hairline do EF, escadinha de 7 barras do EF, estrelas TAU, "GET" dentro das chaves. Nada comunica o credito; so aumenta a contagem de elementos (54-58 shapes nos PUC contra ~6 nos AWS/REST).
7. **Hierarquia sem um herói.** Dois ou tres elementos grandes brigam: logo + icone + titulo + medalha. Nos oficiais ha exatamente um foco (o titulo) e um selo de marca pequeno.
8. **Logo raster ou recortado.** TAU e EF embutem PNG em base64 (pixelado ao ampliar, fundo creme do TAU abre uma 3a paleta). PUC e um viewBox recortado de um logo maior (`viewBox="85 11 99 20"` com `overflow=hidden`), com dezenas de paths do texto pequeno que nunca aparecem. HackerRank: o "H" e um glifo de 24px escalado 6.25x, sem espaco de respiro.
9. **Geometria de forma imprecisa e assimetrica.** TAU: escudo 155-1045 e fita 90-1110, bounding box assimetrica (topo 95, base 1165), margem esquerda diferente da do escudo. EF: octagrama com cantos retos, nao estrela regular. Hex AWS achatado (1160 x 970) e pointy-side, HackerRank pointy-top: orientacoes diferentes para o mesmo conceito.
10. **Gradientes demais e de tipo errado.** TAU tem 2 gradientes diagonais; EF radial roxo->magenta + sombra; HackerRank/AWS gradiente vertical quase imperceptivel (so suja o plano). Oficiais: Google 1 gradiente so no aro; Databricks e Claude chapados.
11. **Icones desenhados de cabeca.** Maos do Jokenpo sao retangulos arredondados: a pedra parece luva, o papel tem 4 dedos, a tesoura e um V. Tabela SQL com 9 retangulos e 5 barrinhas. Grade da Batalha Naval: 25 celulas + 4 X + 3 pontos + navio-seta + pilula. Oficiais usam 1 simbolo simples e reconhecivel.
12. **Alinhamento optico.** Icones das maos deslocados com `translate(9,12)` dentro do circulo; "Q" do SQL desce sobre o filete (y 890 vs 895); "{ }" e glifo de texto (peso desigual, nao centralizado no espaco do "GET"); MEDALHA do PUC cobre o filete do escudo e deixa pontas do filete saindo atras.
13. **Legibilidade a 110px.** Mockup: Google le "G + forma + titulo curto"; Databricks le "logo + titulo"; os proprios lemos "C2", "SQL", "aws" bem, mas os subtitulos (INTERMEDIATE, AWS TRAINING, BASIC, PROFICIENT) e todo o PUC viram manchas.

## 3. Correcoes por badge

### aws-cloud-practitioner-essentials
- Manter logo AWS (vetorial, ja nitido) mas reduzir para 36% da largura util e dar 1x de respiro acima e abaixo.
- Texto: so "Cloud Practitioner" em 2 linhas (Cloud / Practitioner) mesmo tamanho; "Essentials" vira etiqueta pequena OU sai e vai para o README. Remover "AWS TRAINING · 2026" (a data ja esta no texto do README).
- Remover `textLength`/`spacingAndGlyphs`; usar uma fonte com largura natural e escolher o tamanho para caber (PRACTITIONER ~ 640px de largura, nao 900).
- Hexagono regular pointy-top (igual HackerRank) ou manter o hex achatado, mas nunca deixar o texto sair do filete: usar so 1 contorno (22px laranja) e apagar o filete interno.
- Cores: navy #232F3E, laranja #FF9900, branco. Tirar cinza #C7CED8 e o gradiente.

### hackerrank-rest-api-intermediate
- Tirar "GET" e o tracejado. O heroi e `{ }` desenhado como path (2 chaves com mesma espessura), com `REST` / `API` dentro ou abaixo; nao os dois.
- Titulo "REST API" em fonte sans geometrica bold, nao Consolas. Mono so se for uma fonte mono embutida (JetBrains Mono Bold) e entao tambem no SQL.
- "INTERMEDIATE" -> 3 pontinhos/barras de nivel (1 de 3, 2 de 3) em vez de palavra de 12 letras; ou texto curto "INTERMEDIATE" em 40px com padding > 60px do contorno.
- Logo "H" HackerRank: usar o quadrado oficial em 120px, centralizado, 70px abaixo do topo interno; hoje esta a 135px do vertice e visualmente solto.

### hackerrank-sql-basic
- Mesmos ajustes. Tabela: reduzir para 2x2 ou 3x2 sem barrinhas; 9 retangulos com raios 10 e traco 5 sao "ruido de UI". Ou substituir por cilindro de banco (3 elipses, 1 peso de traco).
- Corrigir colisao do "Q" com o filete: remover o filete (o Q com cauda fica livre) ou subir o texto 25px.
- Gemeo do REST: mesmo grid, mesma fonte, mesmo tamanho de titulo (hoje 150 vs 190 e Mono vs Sans).

### tau-introduction-to-playwright / tau-advanced-playwright
- Escudo e fita dentro da mesma bounding box (margem 90 em todos os lados) ou tirar a fita para fora e centralizar o conjunto. Hoje a fita invade a margem esquerda/direita.
- Trocar o PNG embutido do TAU por SVG vetorial do logo (simplificado) ou por wordmark "TAU" em fonte; remover a placa creme (terceira paleta).
- Remover estrelas/filete interno/segundo gradiente. Um gradiente so no aro (ciano->azul para Intro, ambar->laranja para Advanced), resto chapado.
- Olho + check: manter, e o unico icone bom. Normalizar traco do olho = traco do check = aro (mesma espessura, 24px).
- Texto: "PLAYWRIGHT" e "INTRO"/"ADVANCED" em Poppins/Montserrat ExtraBold, nao Arial Black. Trocar "INTRO" por "INTRODUCTION" nao: manter "INTRO".

### ef-set-english-c2
- Apagar os 16 aneis hairline, a sombra, o gradiente radial e a escadinha de barras. Fundo: roxo chapado (#5B3DF0) + um borda de 12px.
- Forma: octagrama regular verdadeiro (2 quadrados girados 45 graus) ou um circulo/rosa. O poligono atual tem cantos cortados e parece erro.
- Texto: logo EF SET (vetorial se possivel) + "C2" enorme + "Proficient". Remover "73/100" do badge (vai para o README) ou colocar como unica linha secundaria.
- Remover `letter-spacing=-8` do "C2" (kerning forcado em Arial deixa o 2 colado); usar fonte display com C2 bem espacado.

### puc-pr-jokenpo-1st-place
- Trocar o conjunto de 3 maos por 1 simbolo: um punho OU as 3 formas pedra/papel/tesoura como glifos de 1 traco (24px de espessura), ou so o "1º" gigante. 58 shapes -> <12.
- Remover a medalha sobreposta ao escudo: colocar "1º" como numero grande na faixa inferior, no mesmo escudo, sem circulo.
- "PUCPR": usar o wordmark oficial vetorial completo (nao recortado), 380px de largura, 1 cor creme.
- JOKENPÔ com o circunflexo precisa de linha propria com 40px de folga; hoje fica a 10px das maos.

### puc-pr-batalha-naval-2nd-place
- Grade 5x5 com 4 X, 3 pontos, navio e pilula e confusa. Reduzir para grade 3x3 com 1 X e 1 ponto, ou so 1 navio simples + 1 X.
- "BATALHA NAVAL" em 2 linhas (BATALHA / NAVAL), nao em 1 linha de 700px que toca o filete.
- Mesmo escudo, mesmo "PUCPR", mesmo grid do Jokenpo (titulo na mesma posicao e mesmo tamanho). Medalha prata so como numero "2º", sem 4 cores extras.

## 4. Sistema de design compartilhado (regras para os redesenhos)

**Canvas e render**
- SVG 1200x1200, viewBox 0 0 1200 1200, saida PNG 1200x1200 transparente; versao de teste a 110px e 220px.
- Render com **resvg** (`resvg --skip-system-fonts --font-file X.ttf in.svg out.png -w 1200`) ou Inkscape/cairosvg com fontes locais. Nunca depender de fonte do sistema.
- **Texto convertido em paths no SVG final** (fontTools/`opentype.js`, ou Inkscape `--export-text-to-path`). Assim o SVG fonte e o PNG sao identicos em qualquer maquina.
- Sem `textLength`/`lengthAdjust`, sem `filter`, sem `<image>` raster. Logos so como path SVG.

**Grade e area segura**
- Caixa da forma: x/y de 80 a 1120 (margem 80 em todos os lados; tudo centralizado em 600,600 por bounding box, nao pelo ponto de texto).
- **Area segura do conteudo**: 160px para dentro da borda da forma (conteudo textual dentro de um circulo inscrito de raio 330 para hex/estrela/escudo).
- Coluna central unica; 3 faixas: marca (topo, 18%), heroi (meio, 45%), rotulo (base, 20%), 17% de folga.
- Nada em offset "magico" (`translate(9,12)`): centralizar por bounding box medida.

**Texto**
- Maximo **2 linhas de titulo + 1 linha de rotulo (opcional)**. Maximo 3 niveis de tamanho: titulo 120-150px, rotulo 52-60px, micro proibido (<48px nao e permitido).
- Largura maxima de uma linha: 65% da largura da forma. Entrelinha 1.05 para display.
- Caixa alta so em rotulo, com tracking +4% a +8%. Titulo em Title Case ou caixa alta com tracking 0.
- **Fontes gratuitas (SIL OFL), baixar o TTF e embutir como path:**
  - Sans geometrica para titulo: **Poppins** ExtraBold/Bold (ja combina com o wordmark PUCPR), alternativas Sora ou Plus Jakarta Sans.
  - Rotulo: **Poppins** Medium, ou Inter SemiBold (tabular, bom para numeros).
  - Mono (so HackerRank e so se usar): **JetBrains Mono** Bold, mesma fonte nos dois badges.
  - Serif (so se quiser editorial, nao e preciso): Newsreader/Fraunces.
- Um unico par por badge: titulo + rotulo, no maximo 2 familias na colecao toda (Poppins + JetBrains Mono).

**Traco e geometria**
- Escala de traco: **24px** (contorno externo e icones), **12px** (detalhe) e nada abaixo disso. Sem filetes de 5/6px, sem tracejado, sem opacidade <0.6 em linhas.
- Cantos: raio 24px para retangulos; `stroke-linejoin="round"`, `stroke-linecap="round"` em todos.
- Formas regulares: hexagono regular (raio 520, pointy-top), escudo com 3 curvas simetricas, octagrama de 2 quadrados. Calcular por trigonometria, nao por pontos a olho.
- Maximo 12 shapes por badge, fora o logo da marca. Maximo 1 icone heroi, bounding box 320-420px.

**Cor**
- Maximo **4 cores por badge**: fundo, destaque, texto claro, texto escuro (+ cores originais do logo de marca, que contam a parte).
- **Zero ou 1 gradiente** (so no aro/borda, 2 paradas, mesma matiz). Fundo chapado.
- Paleta por marca: AWS #232F3E/#FF9900; HackerRank #0E141E/#00EA64; TAU #0B2447/#2FD4E8 (ambar #FFA726 para Advanced); EF #5B3DF0; PUC #8A0538/#F6E9D2.
- Contraste texto/fundo >= 4.5:1.

**Logo**
- Vetorial (path). Largura minima **200px** em 1200 (17%) para ser legivel a 110px; maxima 40%.
- Espaco livre ao redor igual a altura da letra "H" do logo. Nunca recortar um logo maior com viewBox.
- Fundo do logo: se precisar de placa, usar a cor de destaque da propria paleta, nao uma nova cor.

**Familia de pares (consistencia)**
- Badges irmaos (REST/SQL, Intro/Advanced, Jokenpo/Batalha) compartilham grade, fontes, tamanhos e posicao; so mudam o icone e o texto.
- Orientacao de forma por marca: AWS e HackerRank hexagono pointy-top; TAU escudo; PUC escudo; EF estrela.

**Teste de aceite**
1. Renderizar a 110px e 55px: deve dar para ler o titulo ou reconhecer o icone.
2. Medir: nenhum glifo a menos de 60px da borda interna; nenhum elemento fora da area segura.
3. Contar: <=12 shapes, <=4 cores, 2 tamanhos de fonte + 1 rotulo, 0 raster, 0 filter, 0 textLength.
4. Comparar lado a lado com `google-ai-fundamentals.png` e `claude-academy-ai-fluency.png`: o novo badge nao pode parecer mais carregado.
