---
title: "Da X-M5 ao iPhone: importar, editar e publicar, com o que está confirmado"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - workflow
  - video
  - app
language: pt-BR
---
# Da X-M5 ao iPhone: importar, editar e publicar, com o que está confirmado

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-08, um ângulo (tecnologia), com as fontes oficiais da Apple, Fujifilm, Google e Meta. Continua [Depois do clique](2026-12-07-after-the-shot.md), que deixou abertos o RAW no iPhone, o caminho por cabo e as LUTs no iPad.
- **Pergunta:** "Que caminhos o dono de uma X-M5 tem para levar foto e vídeo ao iPhone, editar e publicar, e quais estão confirmados para a X-M5?"
- **Decisão que destrava:** o conteúdo dos guias "Depois do clique" do app e o que o Dialed pode prometer sem testar na câmera.

## Resposta curta

1. **O iPhone abre o RAW da X-M5.** A Apple lista a X-M5 entre as câmeras com RAW suportado no iOS, iPadOS, macOS e visionOS 27 (alta, página oficial de 2026-12-04).
2. **Por cabo, o caminho é o modo USB CARD READER da câmera e um cabo USB-C para USB-C**, com o app Fotos importando (média: o manual da X-M5 descreve os passos sob o título Android, e a página não abriu inteira).
3. **Vídeo em F-Log2 no iPad só com a LUT da Apple.** O Final Cut Pro para iPad reconhece o F-Log2 pelos metadados, mas não aceita LUT .cube personalizada (média-alta). Para usar a LUT oficial da Fujifilm (pacote Ver.108, 2025-03-20), o caminho é o Mac ou o DaVinci Resolve, cujo suporte a LUT no iPad não foi confirmado.
4. **Redes:** Shorts aceitam até 3 minutos desde 2025-12-08; Reels aceitam de 1,91:1 a 9:16. O TikTok não publica especificação orgânica oficial; o guia do app deve recomendar 1080×1920 em 9:16 como padrão seguro, marcado como recomendação de mercado.

## Achados

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| A X-M5 está na lista de RAW suportados da Apple (iOS, iPadOS, macOS, visionOS 27), sem nota sobre RAF comprimido | alta | [Apple, RAW suportados](https://support.apple.com/127493), 2026-12-04 |
| Importar por cabo: USB POWER SUPPLY/COMM SETTING em AUTO ou POWER SUPPLY OFF/COMM ON, CONNECTION MODE em USB CARD READER, cabo USB-C para USB-C, app Fotos | média (página da X-M5 deu erro; o manual da X-E5 traz o mesmo sob iOS) | [Manual X-M5, USB](https://app.fujifilm-dsc.com/en/manual/x-m5/connections/usage_usb/), [Manual X-E5, USB](https://app.fujifilm-dsc.com/en/manual/x-e5/connections/usage_usb/), sem data |
| Houve relato de falha ao importar HEIF da X-T50 no Fotos depois do iOS 18, resolvido com leitor de cartão | baixa (relato isolado, outra câmera) | [Apple Community (JP)](https://discussions-jp-prz.apple.com/thread/255767691), 2024 |
| O XApp permite transferir no tamanho original ou comprimido ("Photo resize") | média | [Fujifilm XApp](https://fujifilm-x.com/en-gb/products/software/xapp), sem data |
| A X-M5 grava vídeo também a 8 e 25 Mbps para transferir mais rápido ao celular; arquivos de 4 GB ou mais vão melhor por USB-C | média (só resumo de busca da página do produto) | Página do produto X-M5, fujifilm-x.com, sem data |
| Os perfis Camera Matching da X-M5 (incluindo Bleach Bypass, Classic Neg e Sepia) só vieram no Lightroom Desktop 8.1, Classic 14.1 e Camera Raw correspondente | média (fórum da Adobe, não a lista oficial) | [Adobe Community](https://community.adobe.com/t5/camera-raw-discussions/p-camera-matching-profiles-requests-and-information/m-p/15033250), 2024-12 |
| O X RAW Studio passou a aceitar a X-M5 em 2025-10 | média | [Fujifilm, X RAW Studio](https://www.fujifilm-x.com/en-au/support/compatibility/software/x-raw-studio), lido em 2026-12-08 |
| O pacote oficial de LUTs F-Log2 em .cube é o Ver.108, de 2025-03-20 | média (não confirmei a lista de câmeras do pacote) | [Fujifilm, LUTs](https://fujifilm-x.com/support/download/lut/?lang=en-gb), lido em 2026-12-08 |
| O Final Cut Pro para iPad só usa as LUTs de câmera embutidas, sem LUT personalizada; o F-Log2 é reconhecido pelos metadados | média-alta | [Final Cut Pro para iPad](https://support.apple.com/guide/final-cut-pro-ipad/dev21b967219/ipados), [Final Cut Pro para Mac, Log](https://support.apple.com/en-sa/guide/final-cut-pro/ver24f966423/mac), sem data |
| O DaVinci Resolve para iPad aceita H.264, H.265, ProRes e BRAW; 4:2:2 10-bit e LUT no iPad não confirmados | baixa | [App Store, DaVinci Resolve](https://apps.apple.com/app/id1581363826), sem data |
| Vídeos verticais ou quadrados de até 3 minutos enviados desde 2025-12-08 viram Shorts | média-alta | [YouTube Ajuda](https://support.google.com/youtube/answer/15424877?hl=en), 2025-12-08 |
| Reels aceitam de 1,91:1 a 9:16, mínimo 720 px e 30 fps | média (números do resumo de busca) | [Instagram Ajuda](https://help.instagram.com/1038071743007909), sem data |
| TikTok: só há especificação de anúncios (9:16, mínimo 540×960, até 500 MB), não orgânica | baixa | [TikTok Ads](https://ads.tiktok.com/help/article/video-ads-specifications), sem data |

## Referências do mercado

- Guias de terceiros convergem em 1080×1920 em 9:16 para Reels, Shorts e TikTok (opinião de mercado, sem fonte oficial única).

## O que trazer

1. **Guia "Importar por cabo"** com os três ajustes da câmera e o cabo USB-C para USB-C, e o leitor de cartão USB-C como plano B.
2. **Guia "RAW no iPhone"**: o Fotos abre o RAF da X-M5; para os perfis de simulação, Lightroom atualizado.
3. **Guia "F-Log2 no iPad"** dizendo o limite: no Final Cut para iPad, só a LUT da Apple; a LUT oficial da Fujifilm fica para o Mac. O app aponta o link oficial e não hospeda as LUTs.
4. **Predefinição de exportação vertical** nos guias de vídeo: 9:16, 1080×1920, até 3 minutos para Shorts.
5. **Vídeo a 8 ou 25 Mbps** como dica nas situações de vídeo "para mandar pro celular".

## O que não trazer

- Promessa de que o XApp entrega um tamanho específico de foto comprimida: não há fonte.
- Promessa de abrir H.265 4:2:2 10-bit da X-M5 no Fotos: não há fonte.
- Hospedar ou redistribuir as LUTs da Fujifilm.

## Contradições

- O manual da X-M5 descreve a importação USB sob o título Android, enquanto o da X-E5 a descreve sob iOS. O caminho deve ser o mesmo, mas não está confirmado para a X-M5 no iPhone.

## O que não foi pesquisado

- A lista oficial de câmeras do Lightroom Mobile e do Camera Raw.
- O tamanho em MP do "Photo resize" do XApp e se ele vale para vídeo.
- H.265 4:2:2 10-bit da X-M5 no Fotos, HEIF 10-bit por USB no iPhone 15 a 17, Blackmagic Camera e LumaFusion.
- Especificação oficial orgânica do TikTok e recomendação oficial de 4:5 ou 3:4 do Instagram.
