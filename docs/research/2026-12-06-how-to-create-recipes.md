---
title: "Como criar receitas, com que modelo, e o que a comunidade espera"
date: 2026-12-06
kind: report
cameras:
  - x-m5
topics:
  - recipes
  - ai
language: pt-BR
---
# Como criar receitas, com que modelo, e o que a comunidade espera

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-06, profundidade completa, 6 ângulos coletados em paralelo, mais uma conferência das afirmações decisivas.
- **Anterior:** continua [2026-12-06-x-m5-control-and-market.md](2026-12-06-x-m5-control-and-market.md).
- **Pergunta:** "Como o Dialed cria 200+ receitas próprias e boas para a X-M5 de forma sistemática (à mão, por regras, com o Foundation Models da Apple ou com um modelo próprio embutido), e que recursos de descoberta e comunidade (mais usados, populares, tendências) um app iOS de 2027 precisa ter?"
- **Decisão que destrava:** o método de criação do catálogo e a arquitetura de geração do app.

## Resposta curta

Nenhuma fonte sozinha cria boas receitas. LLMs puros erram a simulação e propõem combinações que a câmera recusa (alta). O caminho é um **motor determinístico no centro**, com três fontes de receita:

1. looks autorais × adaptação à luz, que é o catálogo;
2. o **Foundation Models do iOS 27**, que interpreta texto e foto de referência e sai em formato tipado, sempre passando pelo validador;
3. depois da 1.0, um **modelo Core ML próprio**, treinado com fotos que a própria câmera renderiza.

Ler a receita do EXIF de uma foto Fujifilm é barato: há um tag para cada ajuste (alta), mas falta confirmar que a X-M5 grava todos (média, fase 1). "Populares" de verdade exige coletar uso e tira o rótulo "Dados não coletados" (alta). Por isso a 1.0 começa com coleções editoriais e "os seus mais usados", e a comunidade fica opcional, com consentimento.

## Achados

### Como se cria uma receita (o ofício)

| Achado | Confiança | Fontes |
| --- | --- | --- |
| Método de 13 passos publicado no Fuji X Weekly (Anders Lindborg, 2023-12-21): simulação-base pelo caráter geral; DR pela curva do filme; WB em Kelvin pela cor da base; WB Shift para a camada dominante; Highlight, Shadow e Clarity pelas curvas de densidade; teste em várias fotos de referência, comparação com scans reais, iteração | média | [How to create film simulation recipes](https://fujixweekly.com/2023/12/21/how-to-create-film-simulation-recipes/) |
| Nenhuma fonte quantifica as curvas (mired por passo de WB, forma de Highlight/Shadow, efeito do CCE); só há descrições qualitativas | média | [Fujifilm, film simulation](https://www.fujifilm-x.com/en-us/film-simulation/), [Emulsion 86](https://fujixweekly.com/2023/01/07/creating-your-own-film-simulation-recipe-for-a-unique-look-emulsion-86-a-fujifilm-x-t5-x-trans-v-film-simulation-recipe) |
| X-Trans IV → V: o azul muda em Classic Chrome, Classic Neg, Eterna e Eterna Bleach Bypass; para converter, baixe o Color Chrome FX Blue um passo (Strong→Weak, Weak→Off) | média | [Using X-Trans IV recipes on X-Trans V cameras, 2026-01-26](https://fujixweekly.com/2026/01/26/using-x-trans-iv-recipes-on-x-trans-v-cameras/) |
| O Fuji X Weekly trata a X-M5 como X-Trans V para receitas | média | [Are the X-M5 and X-S20 X-Trans IV or V?, 2025-07-08](https://fujixweekly.com/2025/07/08/are-the-fujifilm-x-m5-and-x-s20-x-trans-iv-or-v-yes/) |
| O WB Shift não faz laranja e azul-esverdeado ao mesmo tempo: R+ puxa para o laranja, R− para o azul-esverdeado | baixa | [Emulsion 86](https://fujixweekly.com/2023/01/07/creating-your-own-film-simulation-recipe-for-a-unique-look-emulsion-86-a-fujifilm-x-t5-x-trans-v-film-simulation-recipe) |
| Para medir objetivamente: ColorChecker e ΔE94/ΔE2000 comparando só a croma (o erro de exposição infla o ΔE). Não há estudo aplicado às simulações Fuji | média | [Imatest ColorCheck](https://imatest.com/support/docs/5-2/colorcheck_ref), [Kasson](https://blog.kasson.com/?p=30282) |

### Ler e renderizar receitas

| Achado | Confiança | Fontes |
| --- | --- | --- |
| Os MakerNotes da Fujifilm têm um tag para cada ajuste da receita, com a codificação documentada no exiftool: FilmMode 0x1401, grão 0x1047/0x104c, CCE 0x1048, FX Blue 0x104e, WB fine tune 0x100a (÷20 nas câmeras novas), Highlight 0x1041 e Shadow 0x1040 (−16 = +1), Saturation 0x1003, Sharpness 0x1001, NR 0x100b e 0x100e (dois IDs, valores diferentes), Clarity 0x100f (÷1000), DR 0x1402. Saturation, Sharpness e DR podem vir como "Film Simulation" (0x8000), valor herdado da simulação | alta (tags), média (receita completa na X-M5: a página não diz quais câmeras gravam cada tag) | [exiftool, FujiFilm tags](https://www.exiftool.org/TagNames/FujiFilm.html), [fuji-recipes (MIT)](https://app.unpkg.com/fuji-recipes@1.0.2/files/README.md) |
| Fotos que passaram por apps de mensagem perdem os metadados (aviso do FxjiMate) | média | [FxjiMate](https://apps.apple.com/us/app/id6469689080) |
| O X RAW Studio converte RAW no processador da câmera conectada, em lote, só para RAW do mesmo modelo. O perfil d185 dessa troca já foi decifrado no libfuji (MIT) | alta | [X RAW Studio, guia](https://www.fujifilm-x.com/en-au/stories/fujifilm-x-raw-studio-features-users-guide/), [libfuji/fp](https://github.com/petabyt/libfuji) |

### Modelos: Apple e próprio

| Achado | Confiança | Fontes |
| --- | --- | --- |
| Foundation Models: modelo on-device de ~3B parâmetros. `@Generable` usa constrained decoding; `@Guide` restringe faixas e enums | alta | [Apple ML Research, 2025-06-09](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates), [WWDC25 286](https://developer.apple.com/videos/play/wwdc2025/286/) |
| Relato de um `anyOf` que não foi imposto: valide sempre no código | baixa | [Developer Forums 812501](https://developer.apple.com/forums/thread/812501) |
| WWDC26 (iOS 27): o modelo on-device aceita imagem como entrada (`Attachment` com UIImage, CGImage, pixel buffer ou URL; imagem maior gasta mais tokens e aumenta a latência). Há um protocolo `LanguageModel`, adotado por `SystemLanguageModel` e `PrivateCloudComputeLanguageModel`, e a Apple vai abrir o código de `MLXLanguageModel` e `CoreAILanguageModel` para modelos locais próprios. O framework passa a ser open source. O Private Cloud Compute tem contexto de 32 mil tokens, sem custo de API para quem tem menos de 2 milhões de primeiros downloads, e cota diária por usuário | alta | [WWDC26 241](https://developer.apple.com/videos/play/wwdc2026/241/) |
| O tamanho do contexto on-device no iOS 27 não foi afirmado. O 8192 aparece só como saída de exemplo de `model.contextSize`: consulte em tempo de execução | média | [WWDC26 241](https://developer.apple.com/videos/play/wwdc2026/241/) |
| O toolkit de adapters 26.0.0 é o último e só vale para os sistemas 26; não é compatível com o 27. Cada adapter vale para uma versão do modelo e ocupa ~160 MB, e a Apple recomenda entregá-lo por Background Assets, fora do bundle | alta | [Foundation Models adapter](https://developer.apple.com/apple-intelligence/foundation-models-adapter/) |
| ChatGPT, Claude e Gemini, em 20 testes com fotos de receitas conhecidas, nunca acertaram a simulação de uma foto em Provia. O ChatGPT ainda propôs DR200 com ISO 160, que a câmera recusa | média (uma fonte, teste informal) | [Fuji X Weekly, AI recipes, 2026-06-29](https://fujixweekly.com/tag/ai-film-simulation-recipe/) |
| Pesquisa acadêmica: modelos que preveem ajustes legíveis a partir da imagem (Exposure, por aprendizado por reforço), LUTs adaptativas pequenas (<600K parâmetros), texto→LUT (CLIPtone 2024, AceTone CVPR 2026) e agentes VLM que geram sliders do Lightroom (JarvisArt, PhotoArtAgent 2025). Nenhum trabalho prevê receita Fujifilm | média | [Exposure](https://arxiv.org/abs/1709.09602v2), [3D LUT](https://arxiv.org/abs/2009.14468), [CLIPtone](https://arxiv.org/html/2404.01123v1), [AceTone](https://cvpr.thecvf.com/virtual/2026/poster/37036), [JarvisArt](https://arxiv.org/abs/2506.17612) |
| Os datasets de referência têm ~5 mil imagens (MIT-Adobe FiveK, só para pesquisa; FilmSet com 3 estilos Fuji). Não há dataset público de fotos Fuji com receita | média | [FiveK](https://data.csail.mit.edu/graphics/fivek), [FilmSet](https://arxiv.org/pdf/2301.08880) |

### Mercado e comunidade

| Achado | Confiança | Fontes |
| --- | --- | --- |
| FUJISTYLE: comunidade grátis com envio público ou privado, link e QR, filtros por sensor, simulação e câmera, e atribuição. Nota 4,8 com 417 avaliações; Pro de US$14,99/ano. Reclamações: envio por USB-C que falha sem aviso, falta de importação em lote | alta | [FUJISTYLE](https://apps.apple.com/app/id6504739559) |
| Fuji Frame: receita com IA a partir de foto ou texto e gravação em C1–C7; Pro a €8,99/mês | média | [Fuji Frame](https://apps.apple.com/pt/app/id6780652234) |
| Film Recipes (Gould): 800+ receitas, US$24,99, nota 3,9. Reclamam de preço, busca e filtros fracos e de não enviar para a câmera | média | [Film Recipes](https://apps.apple.com/us/app/id6741566252) |
| Nenhum concorrente documenta um ranking de populares ou tendências. O Fuji X Weekly publica listas anuais pelo tráfego do site | média | [FUJISTYLE](https://apps.apple.com/app/id6504739559), [26 most popular of 2026](https://fujixweekly.com/tag/film-simulation-recipe/page/4/) |
| Os looks mais procurados se baseiam em Classic Chrome, Classic Negative e Reala Ace, e os nomes de filmes Kodak puxam a audiência | média | [Top 25 of 2025](https://fujixweekly.com/tag/recipes/), [X100VI tag](https://fujixweekly.com/tag/fujifilm-x100vi/page/3/) |
| Dores citadas: digitar receitas na ordem das telas da câmera, WB automático que esquenta interiores, compatibilidade entre gerações de sensor, paywall | média | [Fuji X Weekly app](https://apps.apple.com/us/app/id1539047257), [WB versatility](https://fujixweekly.com/2024/01/16/white-balance-film-simulation-recipe-versatility/) |
| Ricoh (GR World, oficial) e GR Mate leem a receita da foto e compartilham como pôster | média | [GR World](https://apps.apple.com/us/app/-/id6743932022), [GR Mate](https://apps.apple.com/us/app/id6737233121) |

### Riscos

| Achado | Confiança | Fontes |
| --- | --- | --- |
| Fatos não têm direito autoral; uma compilação só protege a seleção e a arrumação (Feist). Na UE, base de dados com investimento substancial tem direito sui generis de 15 anos | alta | [Emory, copyright data](https://libraries.emory.edu/research/copyright/copyright-data), [Diretiva 96/9/CE](https://eur-lex.europa.eu/eli/dir/1996/9/oj/eng) |
| Guidelines 5.2.1 e 4.1(c): nada de marca de terceiros no nome ou no ícone. Caso GoPro: aprovado com "for GoPro" e aviso de não afiliação; outro relato foi rejeitado por controlar hardware sem autorização | alta (regra), baixa (casos) | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [fórum 791158](https://developer.apple.com/forums/thread/791158), [fórum 718427](https://developer.apple.com/forums/thread/718427) |
| A Fujifilm proíbe "Fuji" como nome e exige "FUJIFILM" numa palavra | média | [Fujifilm, guia de marca](https://www.fujifilm-x.com/en-us/?p=51563) |
| Enviar "usei a receita X" a um servidor, mesmo sem ID, é Product Interaction: tira o "Data Not Collected" e exige consentimento, mesmo anônimo (5.1.1(ii)). Não há API pública de differential privacy para terceiros | alta | [App Privacy details](https://developer.apple.com/app-store/app-privacy-details/), [Guidelines 5.1.1](https://developer.apple.com/app-store/review/guidelines/), [Apple DP overview](https://apple.com/privacy/docs/Differential_Privacy_Overview.pdf) |
| Uso aceitável do Foundation Models: 20 usos proibidos, entre eles violar PI de terceiros. Não exige rótulo de IA nem restringe uso comercial. Receita compartilhada entre usuários pode cair na 1.2 (conteúdo de usuário: filtro, denúncia, bloqueio) | média | [Acceptable use](https://developer.apple.com/apple-intelligence/acceptable-use-requirements-for-the-foundation-models-framework/), [Guidelines 1.2](https://developer.apple.com/app-store/review/guidelines/) |

**Conferência (2026-12-06).** As cinco afirmações decisivas foram relidas na fonte primária:

- confirmadas: WWDC26 241 (imagem, protocolo `LanguageModel`, open source, PCC), o toolkit de adapters, o teste do Fuji X Weekly e o lote do X RAW Studio;
- parciais: o contexto de 8192 tokens (só exemplo) e a "receita completa" lida do EXIF (inferência).

Ninguém buscou uma segunda fonte independente.

## Referências do mercado

| Produto | O que faz bem | O que trazer |
| --- | --- | --- |
| Fuji X Weekly | Acervo e método publicados, conversão IV→V | O método de 13 passos como guia de autoria; a regra de conversão do FX Blue na importação |
| FUJISTYLE | Comunidade, QR, atribuição, nota 4,8 | Compartilhar por link e QR com atribuição; evitar a falha silenciosa no USB |
| Fuji Frame | Foto ou texto → receita → câmera | O fluxo curto, mas com o validador que ele não mostra ter |
| FxjiMate, GR World, GR Mate | Receita lida da foto | "Ler receita da foto" via MakerNotes, com aviso de metadados perdidos |
| JarvisArt, AceTone | Texto ou imagem → parâmetros | A ideia de IA que gera parâmetros legíveis, não uma LUT opaca |

## O que trazer para o produto

1. **Um motor só, que valida tudo.** Toda receita, seja autoral, gerada, de IA, importada ou lida de foto, passa pelas `constraints` e faixas do catálogo antes de ir para a tela ou para a câmera. Os LLMs propõem combinações inválidas, como DR200 com ISO 160.
2. **Catálogo = looks autorais × adaptação à luz.**
   - Cada look segue o método de 13 passos, resumido no `docs/recipe-method.md`.
   - Cada condição de luz aplica ajustes explícitos.
   - As 232 receitas geradas são a base de comparação de qualquer modelo.
3. **Foundation Models no iOS 27 para "descreva o que você quer" e "use esta foto como referência".**
   - Saída tipada com faixas e enums.
   - Tool calling para buscar o look mais próximo no catálogo e ajustar, em vez de inventar do zero.
   - Validador depois.
   - Sem adapter, porque o toolkit não funciona no iOS 27.
   - Sem Apple Intelligence: o app cai para a busca por facetas.
4. **Ler a receita do EXIF** de JPEGs Fujifilm, pelos tags do exiftool, com aviso quando os metadados sumiram. É barato e alimenta a importação; na fase 1, conferir com fotos da própria X-M5 que todos os tags vêm preenchidos.
5. **Importar receitas X-Trans IV com conversão automática** (FX Blue um passo abaixo nas 4 simulações) e um selo de geração do sensor.
6. **Modelo Core ML próprio depois da 1.0.**
   - Dados: a câmera renderiza os mesmos RAWs com centenas de receitas do catálogo, pelo protocolo de conversão RAW já decifrado. Cada imagem sai com rótulo exato e sem direito de terceiros.
   - Arquitetura: backbone leve (~5 MB, estimativa) com saídas de classificação e regressão.
   - Uso: "receita a partir de qualquer foto", inclusive as sem EXIF.
7. **Descoberta sem coletar dados na 1.0:**
   - coleções editoriais por luz, lugar, estação e objetivo;
   - "os seus mais usados" contado só no aparelho;
   - "populares" vindo de curadoria, não de telemetria.
   Ranking de comunidade só depois, com opt-in e o rótulo de privacidade atualizado. Nenhum concorrente documenta ranking, então é uma brecha.
8. **Compartilhar por link e QR, com atribuição.** A receita compartilhada é um JSON validado.
9. **Mostrar a receita na ordem das telas da câmera** quando ela for digitada à mão (fallback sem cabo).

## O que não trazer

- **Gerar receitas só com LLM:** o teste de 2026 mostra erro na simulação e combinações inválidas.
- **Adapter do Foundation Models:** o toolkit 26.0.0 é o último, não serve no iOS 27, e cada adapter tem ~160 MB por versão do modelo.
- **Nomes de filme (Portra, Kodachrome, CineStill) no nome das receitas:** use nomes próprios e, se for o caso, "inspirada em" só na descrição.
- **Telemetria escondida para montar "populares":** exige consentimento e muda o rótulo de privacidade.
- **"Fuji" no nome ou no ícone.**

## Contradições e incertezas

- **WB Shift ±9 nas câmeras novas.** O exiftool fala em dividir por 20 e um fórum mostra Red +20 / Blue −120 numa X-T5. A unidade e a faixa reais da X-M5 só se confirmam lendo o EXIF de fotos dela (fase 1).
- **"Populares".** Os rankings públicos medem tráfego de site, não uso real.
- **Foundation Models com imagem.** A qualidade para "receita a partir de foto" não foi medida por ninguém. É preciso testar contra as receitas renderizadas pela câmera.
- **Renderização em massa pela câmera.** Ninguém relatou fazer isso em escala; o lote do X RAW Studio e o perfil d185 sugerem que dá. É experimento da fase de modelo.

## O que não foi pesquisado

- Reddit, YouTube e DPReview não apareceram nas buscas, então o ângulo de público ficou fraco. Repetir com acesso direto.
- film.recipes por dentro, Huginn, Color X, Lightroom, Nikon Imaging Recipes e Sony Creative Look.
- Latência real do Foundation Models e de um modelo Core ML no iPhone. Medir no aparelho.
