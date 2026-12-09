---
title: "Software de edição: código aberto, pagos e MCP para RAF da X-M5"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - editing
  - workflow
  - ai
language: pt-BR
---

# Software de edição: código aberto, pagos e MCP para RAF da X-M5

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pergunta: que software de código aberto e pago edita bem o RAF da X-M5 e mantém o look Fujifilm? Como um app de iPhone se integra a eles? Que servidores MCP existem para editar com agente de IA? Complementa [Da X-M5 ao iPhone](2026-12-08-after-the-shot-iphone.md). A técnica de edição está em [Editar como profissional](2026-12-08-pro-editing.md).

## Resposta curta

1. **A X-M5 tem sensor X-Trans CMOS 4 de 26,1 MP e X-Processor 5** (alta, Fujifilm). O RAF é lido pelo sistema da Apple desde o iOS 26 e consta na lista do iOS 27 (alta). Para um app iOS, o Core Image (`CIRAWFilter`) é o motor viável, porque a LibRaw 0.22 ainda não lista a X-M5 (alta, conferido). O rawspeed do darktable já tem a X-M5, com RAF comprimido e sem compressão. O lensfun tem perfis da XC15-45 e da XF50 (alta, conferido).
2. **Código aberto:**
   - **darktable:** é o editor mais completo. O estável é o 5.6.2 (4 out 2026), com máscara por IA opcional e demosaico Markesteijn para X-Trans (alta).
   - **ART:** é a alternativa mais leve, com máscaras e HaldCLUT.
   - **Licenças:** são todos GPL, o que é problema para embutir num app da App Store (média, parecer antigo da FSF). Servem de referência e de destino da exportação, não de código dentro do app.
3. **Pagos:** nenhum aceita "empurrar" uma receita de fora, sem API pública nem URL scheme para isso (média). A integração possível é gerar arquivos que o usuário importa:
   - preset XMP ou DNG para o Lightroom;
   - LUT .cube para vídeo e para editores que aceitam. O Photomator importa .cube no iPhone (conferido).

   Os perfis Camera Matching Fujifilm da Adobe são aproximações. A Adobe lista a X-M5 com Camera Matching desde o Camera Raw 17.0, e o Classic Neg e o Nostalgic Neg chegaram depois, segundo a comunidade (média). O Capture One suporta a X-M5 desde a 16.5 e aplica as simulações Fujifilm só em RAF original. No app de iPad elas aparecem num seletor, mas isso não foi confirmado por fonte primária.
4. **MCP para edição já existe, mas fora do iPhone** (alta, conferido):
   - **Adobe:** tem conector oficial na nuvem para o Claude, com mais de 50 ferramentas de Photoshop, Lightroom e Firefly. Anunciou MCP local para o início de 2027.
   - **darktable:** o manual 5.8, ainda não lançado, descreve um `darktable-mcp` oficial, compilado só com `USE_MCP`.
   - **Affinity:** tem MCP nativo em beta.
   - **Apple:** não anunciou MCP no iOS; só nos plug-ins do Xcode 27.
5. **O que isso significa para o app:**
   - **Exportar** a receita como preset do Lightroom, LUT e cartão.
   - **Ler** a receita do RAF ou JPEG pelas tags do ExifTool.
   - **Ensinar** a editar mantendo o look.

   Editor próprio de RAW e MCP no app ficam fora da 1.0.

## Achados

### Código aberto e bibliotecas

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| A X-M5 tem X-Trans CMOS 4 de 26,1 MP, X-Processor 5, RAW de 14 bits e HEIF 4:2:2 de 10 bits. | alta | [Fujifilm, especificações da X-M5](https://fujifilm-x.com/en-gb/products/cameras/x-m5/specifications/), acesso 2026-12-08 |
| O darktable estável mais recente é o 5.6.2, de 2026-10-04. O 5.6.0 (2026-06-21, GPL-3) trouxe máscara por IA com SAM2.1 ou SegNext, desligada por padrão (`USE_AI`), o módulo neural restore e o colorharmonizer. | alta (conferida) | [darktable, notícias](https://www.darktable.org/news/) e [darktable 5.6.0](https://www.darktable.org/2026/06/darktable-5.6.0-released/), acesso 2026-12-08 |
| No darktable 5.8 (manual), o demosaico padrão do X-Trans é o Markesteijn 1-pass. O 3-pass é um pouco melhor e bem mais lento. | alta | [Manual do darktable 5.8, demosaic](https://docs.darktable.org/usermanual/5.8/en/module-reference/processing-modules/demosaic/), acesso 2026-12-08 |
| A X-M5 (comprimida) aparece como suporte básico no darktable 5.0, e o 5.4 trouxe perfil de ruído para ela. Fontes secundárias. | média | [Habr, changelog do 5.4](https://habr.com/ru/post/979100), 2025–2026 |
| O ART tem máscaras paramétricas, por cor e por área, e simulação de filme por HaldCLUT. Não lê .cube; as LUTs da Fujifilm precisam virar HaldCLUT. | média | [ART, LUTs](https://art.pixls.us/Luts) e [discuss.pixls.us](https://discuss.pixls.us/t/fujifilm-film-simulation-lut-in-art/55019), 2025-12 |
| A HaldCLUT só reproduz mudanças globais: não leva contraste local nem nitidez. | alta | [RawPedia, Film Simulation](https://rawpedia.rawtherapee.com/Film_Simulation), acesso 2026-12-08 |
| A página da LibRaw 0.22 não lista a X-M5 (só a X-M1 na linha X-M). | alta (conferida) | [LibRaw, câmeras suportadas](https://www.libraw.org/supported-cameras), acesso 2026-12-08 |
| O `cameras.xml` do rawspeed tem a FUJIFILM X-M5 em duas entradas: sem modo e com `mode="compressed"`. O mesmo vale para a X-T50 e a X-E5. | alta (conferida) | [rawspeed, cameras.xml](https://raw.githubusercontent.com/darktable-org/rawspeed/develop/data/cameras.xml), acesso 2026-12-08 |
| O lensfun tem "XC15-45mmF3.5-5.6 OIS PZ" (calibrada com uma X-T20, com distorção, TCA e vinheta) e "XF50mmF2 R WR". | alta (conferida) | [lensfun, mil-fujifilm.xml](https://raw.githubusercontent.com/lensfun/lensfun/master/data/db/mil-fujifilm.xml), acesso 2026-12-08 |
| A Pixelmator construiu o suporte a RAF comprimido sobre o motor RAW da Apple em 2023, no Photomator e no Pixelmator Pro. Antes, o motor da Apple não lia RAF comprimido. A lista atual da Apple não diz qual modo da X-M5 vale. | média | [PetaPixel, Photomator e RAF comprimido](https://petapixel.com/2023/07/21/photomator-and-pixelmator-now-support-fujifilm-compressed-raw), 2023-07-21 |
| Um usuário relata processamento errado de RAW X-Trans no Fotos, mas viu o mesmo artefato no RawTherapee. Não há teste do `CIRAWFilter` com X-Trans. | baixa | [Comunidade Apple](https://discussions.apple.com/thread/255624224), 2024 |
| A Apple lista a FUJIFILM X-M5 nos formatos RAW do iOS 27. | alta (conferida) | [Apple, formatos RAW](https://support.apple.com/127493), 2026-12-04 |
| O ExifTool lê as maker notes Fujifilm com estas tags: FilmMode 0x1401, GrainEffectRoughness 0x1047, ColorChromeEffect 0x1048, ColorChromeFXBlue 0x104e, Clarity 0x100f, HighlightTone 0x1041, ShadowTone 0x1040, WhiteBalanceFineTune 0x100a e DynamicRange 0x1400. | alta (conferida) | [ExifTool, tags FujiFilm](https://exiftool.org/TagNames/FujiFilm.html), 2026-12-04 |
| A GPLv2 conflitou com os termos da App Store no caso do VLC (2010). Há parecer de que a LGPL também não permite distribuição nas lojas. Discussão antiga, sem decisão judicial. | média | [Computerworld, VLC](https://www.computerworld.com/article/1347653/gplv2-blocks-vlc-from-apple-s-app-store.html) e [LWN](https://lwn.net/headlines/525718), 2010–2013 |
| O X RAW STUDIO suporta a X-M5, só no Windows e no macOS, com a câmera ligada por USB e usando o processador dela. A versão é a 1.28.0, de 2025-10-23. Não há versão para iPhone. | alta | [Fujifilm, X RAW STUDIO](https://www.fujifilm-x.com/ro-ro/support/download/software/x-raw-studio/), acesso 2026-12-08 |
| O X RAW STUDIO 1.28.0 é compatível com o macOS Tahoe 26, com dois problemas conhecidos em girar e cortar. Não há nota sobre o macOS 27. | alta | [Fujifilm, aviso do macOS Tahoe](https://www.fujifilm-x.com/global/news/notice_of_applications_software_macos_tahoe26/), 2025-10-23 |

### Pagos e pontos de integração

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O Lightroom mobile importa preset como DNG (abrir a foto e criar a predefinição) e exporta preset como DNG. A Adobe também cita .xmp e .lrtemplate. | média | [Adobe, importar preset DNG](https://helpx.adobe.com/ro/lightroom/mobile/work-with-presets/import-dng-preset.html), acesso 2026-12-08 |
| A Lightroom API (Firefly Services) aplica XMP e presets no servidor, por jobs assíncronos com OAuth e chave de API. É voltada a empresas. | média | [Adobe, aplicar XMP](https://developer.adobe.com/firefly-services/docs/lightroom/guides/apply-xmp), acesso 2026-12-08 |
| O Lightroom 1TB passou de US$ 11,99 para US$ 14,99/mês para novos assinantes desde 2026-03-20. | média | [Adobe, FAQ do plano 1TB](https://helpx.adobe.com/lightroom/desktop/kb/lightroom-1tb-plan-faq.html), acesso 2026-12-08 |
| Os perfis Camera Matching Fujifilm são aproximações da Adobe. Para a X-M5, Classic Neg, Nostalgic Neg e Bleach Bypass faltaram, apareceram e sumiram de novo em 2024–2025. | média-baixa | [Adobe Community, Camera Matching](https://community.adobe.com/t5/camera-raw-discussions/p-camera-matching-profiles-requests-and-information/m-p/15275225), acesso 2026-12-08 |
| O Capture One no iPhone e no iPad é grátis com assinatura no app. A ajuda do Capture One diz que o seletor de simulação Fujifilm fica na aba Adjust, só para RAF suportado. | média (página bloqueada, vista por busca) | [Capture One, iPad](https://support.captureone.com/hc/en-us/articles/5693514085405) e [App Store](https://apps.apple.com/us/app/id1514081672), acesso 2026-12-08 |
| O Capture One suporta a X-M5 desde a 16.5 (arquivos, tethering e Live View). Desde a 16.9, o RAF usa o "Fujifilm Color System", e as simulações valem só no RAF original, nunca em DNG ou JPG. | média (fonte secundária) | [Capture One, simulações Fujifilm](https://support.captureone.com/hc/en-us/articles/360002589937-Fujifilm-Film-Simulations), acesso 2026-12-08 |
| A Capture One aumentou 6% todos os preços em julho de 2026. O Pro perpétuo sairia por cerca de US$ 349, mas a página de preços não mostra o valor. Os estilos se importam como `.costylepack`. | média-baixa | [PetaPixel, aumento da Capture One](https://petapixel.com/2026/05/27/capture-one-to-increase-all-product-prices-by-6/), 2026-05-27 |
| A Adobe lista a X-M5 com Camera Matching a partir do Camera Raw 17.0, do Lightroom 8.0 e do Classic 14.0. Na mesma lista, o Reala Ace só aparece para X-H2S e X-S20. | média (página bloqueada, vista por busca) | [Adobe, câmeras suportadas](https://helpx.adobe.com/camera-raw/desktop/dng-and-file-formats/camera-raw-plug-supported-cameras.html), acesso 2026-12-08 |
| O Photomator no iPhone e no iPad importa LUT .cube, uma a uma ou por pasta. | alta (conferida) | [Pixelmator, aplicar LUTs](https://support.pixelmator.com/photomator-user-guide/color-adjustments/apply-luts), acesso 2026-12-08 |
| Nenhum URL scheme documentado foi achado para Lightroom, Photomator, VSCO, Darkroom ou Snapseed. O Lightroom mobile importa .xmp, .DNG e .lrtemplate pelo painel de presets. | baixa (ausência) | [Adobe, importar presets](https://helpx.adobe.com/lightroom/mobile/work-with-presets/import-and-export-presets.html), acesso 2026-12-08 |
| O Darkroom tem ações de Atalhos (Edit With Darkroom, Import e outras), e presets se instalam por link. Não há URL scheme documentado nem importação de .cube. | média | [Darkroom, Atalhos](https://darkroom.co/help/app/shortcuts-automation), acesso 2026-12-08 |
| O Pixelmator Pro no iPad importa LUT própria, com controle de intensidade. | alta | [Apple, Pixelmator Pro para iPad](https://support.apple.com/guide/pixelmator-pro-ipad/pixb0deeff19/ipados), acesso 2026-12-08 |
| O Affinity (Canva) é grátis para indivíduos no Mac e no Windows, e no iPad desde 2026-11-02. As funções de IA pedem Canva Premium. | média-alta | [9to5Mac, Affinity para iPad](https://9to5mac.com/2026/11/02/affinity-for-ipad-all-in-one-design-app-now-available-free-for-individuals/), 2026-11-02 |
| Desde 2025-04-15, a DxO só aplica as renderizações Fujifilm em RAF, a pedido da Fujifilm. O PureRAW não cobria o X-Trans V em abril de 2025. | média-baixa | [PetaPixel, DxO PureRAW](https://petapixel.com/2025/04/03/dxo-pureraws-promised-fujifilm-support-doesnt-include-the-latest-x-trans-sensor), 2025-04-03 |
| As LUTs oficiais da Fujifilm listam a X-M5. O pacote F-Log2 traz 10 simulações, sem Nostalgic Neg. | média (conferida em parte) | [Fujifilm, LUTs](https://fujifilm-x.com/global/support/download/lut/), acesso 2026-12-08 |
| A extensão de edição do Fotos (`PHContentEditingController` com `PHAdjustmentData`) é o meio oficial de reedição não destrutiva no iOS, e o Fotos guarda um só ajuste por foto. | alta | [Apple, canHandle(_:)](https://developer.apple.com/documentation/photosui/phcontenteditingcontroller/canhandle(_:)), acesso 2026-12-08 |
| O autor do Fuji X Weekly trata as receitas como obra protegida e reclama de cópias sem autorização. | média | [Fuji X Weekly, nov/2025](https://fujixweekly.com/2025/11/), 2025-11 |

### MCP e agentes

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O conector oficial da Adobe para o Claude ("Adobe for creativity") traz mais de 50 ferramentas de Photoshop, Lightroom, Firefly, Express e outros. | alta (conferida) | [Adobe Blog](https://blog.adobe.com/en/publish/2026/04/28/adobe-for-creativity-connector), 2026-04-28 |
| A Adobe anunciou no MAX um MCP local para Photoshop, Illustrator, Premiere e After Effects, com teste fechado no início de 2027. | alta (conferida) | [9to5Mac, Adobe MAX](https://9to5mac.com/2026/11/10/adobe-unveils-new-ai-tools-for-photoshop-premiere-and-more-with-mcp-support-coming-in-2027/), 2026-11-10 |
| O adb-mcp (comunidade, MIT, 757 estrelas) se apresenta como prova de conceito. Exige o Photoshop aberto e um plugin UXP. | alta | [GitHub, adb-mcp](https://github.com/mikechambers/adb-mcp), acesso 2026-12-08 |
| O manual do darktable 5.8 descreve o `darktable-mcp` oficial por stdio: módulos, render pelo histórico, estilos e exportação. Só existe com `USE_MCP`, e a interface precisa estar fechada num catálogo real. A versão 5.8 ainda não saiu como estável. | alta (conferida) | [Manual do darktable 5.8, darktable-mcp](https://docs.darktable.org/usermanual/5.8/en/special-topics/program-invocation/darktable-mcp/), acesso 2026-12-08 |
| Há MCPs comunitários para GIMP 3, Lightroom Classic (por plugin e com o app aberto), ExifTool, Apple Photos no Mac e ComfyUI. A maturidade varia e a maioria não foi auditada. | média-baixa | [Glama, gimp-mcp](https://glama.ai/mcp/servers/%40maorcc/gimp-mcp) e [PyPI, exiftool-mcp](https://pypi.org/project/exiftool-mcp/), acesso 2026-12-08 |
| Estado dos MCPs comunitários: gimp-mcp (GPL-3.0, 334 estrelas, commit em 2026-12-08), darktable-mcp de w1ne (MIT, 17, 2026-10-02), exiftool_mcp (MIT, 0, parado desde 2025-10-02), apple-photos-mcp (MIT, 67, 2026-12-08), comfy-mcp (AGPL-3.0 ou comercial, 397, 2026-12-02). | alta | [GitHub, gimp-mcp](https://github.com/maorcc/gimp-mcp), [darktable-mcp](https://github.com/w1ne/darktable-mcp), [exiftool_mcp](https://github.com/joshmsimpson/exiftool_mcp), [apple-photos-mcp](https://github.com/sweetrb/apple-photos-mcp) e [comfy-mcp](https://github.com/Comfy-Org/comfy-mcp), acesso 2026-12-08 |
| A página atual da Adobe chama o conector só de "Adobe". O nome "Adobe for creativity" ficou no parâmetro da URL. | média | [Adobe, conector para Claude](https://www.adobe.com/adobe-connectors/adobe-for-claude.html), acesso 2026-12-08 |
| O Affinity tem MCP nativo grátis durante o beta, local, a partir da versão 3.2. | média | [Affinity, conector de IA](https://affinity.studio/help/ai-connector-setup), acesso 2026-12-08 |
| O Capture One tem AppleScript e JXA só no macOS, sem MCP. O Pixelmator Pro tem AppleScript e cerca de 29 ações de Atalhos. | média | [Capture One, scripting](https://support.captureone.com/hc/en-us/articles/360002681418) e [Pixelmator, Atalhos](https://www.pixelmator.com/tutorials/automation-magic-with-shortcuts-and-pixelmator-pro/), acesso 2026-12-08 |
| O OWASP lista os riscos de MCP: injeção de prompt, envenenamento de ferramentas e cadeia de suprimentos. | alta | [OWASP, MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet), acesso 2026-12-08 |
| Na WWDC de jun/2026, a Apple citou MCP só nos plug-ins do Xcode 27. No iOS, o caminho para agentes é App Intents. | alta (conferida) | [Apple Newsroom, jun/2026](https://www.apple.com/newsroom/2026/06/apple-aids-app-development-with-new-intelligence-frameworks-and-advanced-tools/), 2026-06 |

## O que trazer

1. **"Levar a receita para o editor"**, gerado no aparelho a partir da receita:
   - **preset XMP/DNG** para o Lightroom, partindo do perfil Camera Matching certo e da tradução dos ajustes possíveis (realces, sombras, cor, grão, clareza);
   - **LUT .cube**, quando não houver perfil, para Pixelmator, Resolve e Final Cut.

   O app avisa que é uma aproximação e que a câmera continua sendo a fonte do look.
2. **Ler a receita da foto** pelas tags do ExifTool, com parser próprio em Swift sem dependência GPL. Funciona para JPEG e RAF originais. Serve para importar a receita e para mostrar "como esta foto foi feita".
3. **Guia "qual editor usar"** por nível:
   - iniciante: Fotos ou Lightroom mobile;
   - intermediário: Lightroom com perfil Camera Matching ou Capture One;
   - avançado: darktable ou ART, e X RAW STUDIO para reprocessar com o processador da câmera no computador.
4. **App Intents bem descritos** para que Siri, Atalhos e agentes possam pedir a receita, aplicar o banco e exportar o preset. É o equivalente Apple ao MCP, sem servidor.
5. **Nota de risco no vault:** editar com agente e MCP trata nome de arquivo, EXIF e IPTC como entrada não confiável, sempre em cópias.

## O que não trazer

- **Editor de RAW próprio na 1.0:** o Core Image daria o motor, mas competir com Lightroom, Darkroom e Photomator foge do foco.
- **LibRaw, darktable, RawTherapee, ART ou libgphoto2 dentro do app:** a GPL e a LGPL conflitam com a App Store, e a LibRaw nem lista a X-M5.
- **Hospedar ou redistribuir as LUTs da Fujifilm** (regra que já vale no vault): só o link oficial.
- **Converter receitas de terceiros em preset:** o autor do Fuji X Weekly trata as receitas como obra protegida. Só receitas do catálogo próprio ou criadas pelo usuário.
- **MCP no app iOS:** a Apple não oferece; App Intents cobre o caso.

## Contradições

- **darktable:** o manual 5.8 já existe, mas a página de notícias para no 5.6.2. As duas pesquisas que citaram o "5.8" leram o manual da versão em desenvolvimento.
- **Denoise e Raw Details da Adobe com X-Trans:** uma página da Adobe cita X-Trans, outra lista "Fujifilm (Non X-Trans)".
- **Camera Matching da X-M5:** o perfil faltou, apareceu e sumiu de novo, e o estado de 2026 é desconhecido.
- **Nome do conector da Adobe:** "Adobe for creativity" no blog de abril, "Adobe" na página atual; a data do renome não foi achada.
- **Reala Ace na X-M5 no Lightroom:** a lista da Adobe mostra o perfil só para X-H2S e X-S20, e a comunidade diz que ele aparece na X-M5 em versões novas.
- **Motor RAW da Apple e RAF comprimido:** fóruns antigos dizem que não lia, mas a lista de 2026 inclui a X-M5 sem dizer o modo.
- **X-Trans V na DxO:** sem suporte em abril de 2025 e com suporte numa resenha do PhotoLab 9. A X-M5 é X-Trans 4, então isso não a afeta diretamente.

## O que não foi pesquisado

- Se o `CIRAWFilter` processa bem o X-Trans da X-M5 (demosaico, artefatos, RAF comprimido). Não há teste publicado; pede um RAF real.
- A tabela oficial de simulações do Capture One por câmera e o preço oficial de 2026 (páginas bloqueadas).
- Importação de .cube no VSCO, no Darkroom e no Snapseed; URL schemes (nenhum documentado).
- O X RAW STUDIO no macOS 27.
