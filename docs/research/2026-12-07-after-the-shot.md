---
title: "Depois do clique: transferir, converter, editar e publicar"
date: 2026-12-07
kind: report
cameras:
  - x-m5
topics:
  - workflow
  - app
language: pt-BR
---
# Depois do clique: transferir, converter, editar e publicar

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-07, profundidade completa. Frente 6 de 6 da rodada "conteúdo de fotografia e vídeo" (índice em [README.md](README.md)), com conferência no manual da X-M5 e na página do XApp.
- **Pergunta:** "O que acontece com as fotos e os vídeos da X-M5 depois do clique (transferência para o iPhone, formatos, conversão, edição, LUTs e publicação), e o que o Dialed deveria orientar ou facilitar?"
- **Decisão que destrava:** se o Dialed transfere arquivos ou só orienta, e que guias de "depois do clique" entram na 1.0.

## Resposta curta

O caminho oficial é o XApp: pareia por Bluetooth, transfere fotos e vídeos e faz controle remoto, e a X-M5 está na lista de câmeras compatíveis (alta). Mas a conexão é a maior reclamação dos usuários (alta), e por padrão o celular recebe um JPEG reduzido a cerca de 3 MP (média). Não há fonte oficial de RAW pelo XApp na X-M5.

A receita fica gravada no JPEG original (maker notes), e as redes tendem a apagá-la (média).

Recomendação:
- **Na 1.0, o Dialed orienta e não transfere.** A transferência pode entrar depois, porque o canal de dados já é o da fase 1.
- **Três guias resolvem as dúvidas reais:** o 3 MP do "Resize", como trazer o RAW e como aplicar a LUT oficial.
- **Ler a receita do JPEG original** antes de publicar, porque a rede social a apaga.

## Achados

| Achado | Confiança | Fontes |
| --- | --- | --- |
| A X-M5 grava JPEG, HEIF 4:2:2 10-bit e RAW (RAF 14-bit). TIFF de 8 ou 16 bit sai só da conversão RAW na câmera | alta | [Fujifilm, especificações X-M5](https://fujifilm-x.com/en-gb/products/cameras/x-m5/specifications/) |
| RAW comprimido sem perdas: cerca de 30 MB, contra cerca de 40 MB do não comprimido | média | [Phototrend, review](https://phototrend.fr/en/2024/11/fujifilm-x-m5-review/) |
| XApp: a X-M5 é compatível. Pareia por Bluetooth, transfere imagens e vídeos (de forma manual ou automática) e faz controle remoto com live view | alta | [Fujifilm, compatibilidade XApp](https://fujifilm-x.com/support/compatibility/software/xapp/), [Fujifilm, XApp](https://fujifilm-x.com/en-gb/products/software/xapp), [Fujifilm, XApp global](https://fujifilm-x.com/global/products/software/xapp/) |
| "Resize Image for Smartphone" manda JPEG de cerca de 3 MP. Para o original, é preciso desligar | média | [JM Peltier, 2024-06-17](https://www.jmpeltier.com/fujifilm-xapp-transfer-raw-files/), [Fuji-Fi, App Store](https://apps.apple.com/vc/app/fuji-fi/id1441309889) |
| RAW pelo XApp existe em alguns corpos desde 2024 (X-T5, X-S20, X-T50, X100VI…). A X-M5 não aparece na lista, e nenhuma fonte oficial confirma | baixa | [JM Peltier, 2024-06-17](https://www.jmpeltier.com/fujifilm-xapp-transfer-raw-files/) |
| As avaliações de 1 a 3 estrelas do XApp (EUA, 2026-06 a 2026-11) falam quase só de conexão e transferência | alta | [Avaliações do XApp, App Store EUA](https://itunes.apple.com/us/rss/customerreviews/id=1586089681/sortby=mostrecent/json) |
| Cada RAF leva uma prévia JPEG feita com a receita. Por isso a miniatura do RAW parece pronta | média | [JM Peltier, 2024-06-17](https://www.jmpeltier.com/fujifilm-xapp-transfer-raw-files/) |
| X RAW Studio converte RAW com o processador da câmera, por USB e no modo RAW CONVERSION. Só existe para Mac e Windows (v1.28.0, 2025-10-23) | alta | [Fujifilm, X RAW Studio](https://fujifilm-x.com/support/download/software/x-raw-studio/) |
| Capture One (16.9 ou mais nova) tem o sistema de cor Fujifilm e o menu Simulation. Em "Auto", aplica a simulação da câmera, mas só em RAF | alta | [Capture One, suporte](https://support.captureone.com/hc/en-us/articles/360002589937) |
| Usuários dizem que as simulações do Capture One não igualam o JPEG da câmera | baixa | [Capture One, comentários](https://support.captureone.com/hc/en-us/articles/360002589937/comments/360001093098) |
| LUTs oficiais de F-Log2 em .cube (pacote Ver.108, de 2025-03-20). O Final Cut Pro para Mac tem LUT de F-Log2 embutida. O LumaFusion importa .cube no iPhone | alta / média | [Fujifilm, LUTs](https://fujifilm-x.com/support/download/lut/?lang=en-gb), [Apple, Final Cut Pro](https://support.apple.com/en-sa/guide/final-cut-pro/ver24f966423/mac), [Filmora, LumaFusion LUTs](https://filmora.wondershare.com/video-editing/lumafusion-luts.html) |
| A receita fica nas maker notes do JPEG, e há leitores de código aberto | alta | [fuji-recipes, README](https://app.unpkg.com/fuji-recipes@1.0.2/files/README.md) |
| O Instagram recomprime e apaga EXIF e XMP. Nenhuma fonte oficial da Meta fala das maker notes | baixa | [Alphr](https://www.alphr.com/instagram-remove-exif-data-images), [IPTC](https://iptc.org/news/tag/social-media/) |
| Formatos: feed 4:5 (1080×1350) é o mais seguro, a grade do perfil passou a 3:4 em 2025, e Reels é 9:16 (1080×1920) | média | [Linearity, guia 2026](https://www.linearity.io/blog/instagram-size-guide/), [Metricool](https://metricool.com/instagram-image-size/) |

## Referências do mercado

| Etapa | Quem resolve bem | O que trazer |
| --- | --- | --- |
| Transferência de JPEG/HEIF | XApp, quando conecta | Não competir na 1.0: orientar e explicar os erros |
| Conversão fiel à câmera | Conversão na câmera, X RAW Studio | Guia "refazer a foto com outra receita", na câmera ou no Mac |
| RAW com a simulação | Capture One | Citar como opção, sem prometer igualdade com o JPEG |
| LUT no iPhone | LumaFusion, CineCube | Guia de 3 passos com a LUT oficial da mesma simulação |

## O que trazer para o produto

1. **Guia "suas fotos no iPhone":** XApp com "Resize" desligado para ter o original, e cabo ou leitor de cartão para RAW e vídeo pesado. Inclui o "não conectou?" com as causas que se repetem nas avaliações.
2. **Ler a receita da foto** (fase 5) pede o **JPEG original**, não o print nem o da rede. O app avisa isso na tela de importar.
3. **Formatos de publicação dentro da situação:** 4:5 para feed e 9:16 para Reels. A câmera não tem 4:5, então a orientação é fotografar em 3:2 e recortar.
4. **Guia de LUT** ligado aos looks de vídeo: que LUT oficial baixar para a simulação usada e onde aplicar.
5. **Refazer a foto com outra receita:** a conversão RAW na câmera (ou no X RAW Studio) aplica uma receita nova ao mesmo RAW. É um ótimo jeito de ensinar a diferença entre receitas.

## O que não trazer

- **Transferência própria na 1.0:** duplicaria o XApp no ponto mais frágil (Wi-Fi e Bluetooth). Fica como candidato depois do fim da fase 6, quando o canal PTP/IP estiver provado.
- **Prometer RAW pelo XApp na X-M5:** não confirmado.

## Contradições e incertezas

- **RAW pelo XApp:** um blog de 2024 diz que o RAW sai em outros corpos, e um app de terceiros diz que só sai pelo PC Auto Save. Testar na X-M5.
- **Vídeo pelo XApp:** a página oficial diz que transfere, e uma review de 2023 (X-S20) manda usar cabo ou cartão.
- **Maker notes no Instagram:** sem teste. Basta subir e baixar uma foto e ler com o ExifTool.

## O que não foi pesquisado

- **Apps e formatos sem fonte:** Lightroom Mobile (perfis Camera Matching), Apple Fotos lendo RAF, DaVinci Resolve e Final Cut Pro para iPad, CapCut, TikTok e Shorts.
- **Cabo USB-C direto no iPhone com a X-M5:** só há relatos de Mac e de outros modelos.
