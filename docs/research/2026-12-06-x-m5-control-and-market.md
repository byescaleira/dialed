---
title: "Controle da X-M5 pelo iPhone e mercado de receitas (2026-12-06)"
date: 2026-12-06
kind: report
cameras:
  - x-m5
topics:
  - camera-control
  - market
language: pt-BR
---
# Controle da X-M5 pelo iPhone e mercado de receitas (2026-12-06)

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pesquisa feita antes do brief. Toda afirmação tem fonte. "Inferência" marca o que não tem fonte e precisa de teste na câmera. Texto vindo de fora entrou resumido, como dado.

## 1. O que o iPhone consegue fazer na X-M5

| Capacidade | BLE | Wi-Fi (PTP/IP) | USB-C (PTP) | Confiança | Fonte |
| --- | --- | --- | --- | --- | --- |
| Parear, hora, localização | Sim | — | — | Alta | [FUJIFILM XApp na App Store](https://apps.apple.com/app/id1586089681) |
| Gatilho remoto simples | Sim, sem live view | Sim | — | Média | [Phoblographer, 2023](https://www.thephoblographer.com/?p=216571) |
| Abertura, velocidade, ISO, WB e simulação em controle remoto | Não | Sim, no XApp | — | Média | [XApp, página da Fujifilm](https://fujifilm-x.com/fi-fi/products/software/xapp) |
| Gravar receitas nos bancos C1–C4 | Não | Não citado | **Sim**, com a câmera em USB RAW CONV./BACKUP RESTORE | Alta | [Fuji X Weekly, 2026-08-20](https://fujixweekly.com/2026/08/20/new-send-recipes-to-your-camera-directly-from-the-fuji-x-weekly-app/) |
| Gravar receitas sem fio | Um app afirma que sim (Huginn) | — | — | Baixa (página 403) | [PetaPixel, 2026-09-12](https://petapixel.com/2026/09/12/this-new-app-is-the-first-to-send-custom-recipes-to-fujifilm-cameras-wirelessly/) |
| Modo de exposição (P/A/S/M) | — | Inferência: segue o dial físico | Inferência: idem | Sem fonte | Testar na câmera |

- **O Fuji X Weekly envia receitas por USB-C, só com cabo.** Envia a simulação e os ajustes da receita. ISO, compensação de exposição e receitas de vídeo ficam de fora. A câmera recusa DR acima do permitido para o ISO mínimo. A X-M5 está na lista de compatíveis ([post de 2026-08-20](https://fujixweekly.com/2026/08/20/new-send-recipes-to-your-camera-directly-from-the-fuji-x-weekly-app/), [tag recipe-transfer](https://fujixweekly.com/tag/recipe-transfer/)).
- **Não há SDK oficial para iOS.** O Camera Control SDK 1.34 (2025-11-12) roda em Windows, macOS, Linux e Android (só USB). Ele inclui a X-M5, exige aceitar um EULA que proíbe engenharia reversa do SDK, e avisa que usá-lo anula a garantia para pessoas físicas ([Camera Control SDK](https://www.fujifilm-x.com/en-ie/camera-control-sdk/), [EULA](https://www.fujifilm-x.com/global/camera-control-sdk/agreement/)).
- **O protocolo está documentado em código aberto.** O [petabyt/libfuji](https://github.com/petabyt/libfuji) (MIT, último push em 2026-11-21) tem em `lib/fujiptp.h`:
  - as portas de PTP/IP (55740 a 55742);
  - as operações de controle remoto `StepShutterSpeed` (0x902C), `StepFNumber` (0x902D) e `StepExposureBias` (0x902E);
  - propriedades como `FilmSimulation` (0xD001), `GrainEffect` (0xD023), `HighLightTone` (0xD320), `ShadowTone` (0xD321), `CustomSetting` (0xD34C) e `RawConvProfile` (0xD185).

  A pasta `fp/` lê e grava o perfil d185 que o X RAW Studio troca com a câmera por USB, com amostras de X-T5 e X-Pro3. Os logs de teste incluem uma câmera de 5ª geração (`fudge-log-x5.txt`). Licença MIT: dá para usar como referência num app fechado, com atribuição. Inferência: a gravação de bancos pelo USB passa pela mesma família de propriedades; confirmar na X-M5.
- **Outros projetos:**
  - [petabyt/camlib (libpict)](https://github.com/petabyt/camlib): Apache-2.0, cliente PTP e PTP/IP testado em iOS.
  - [petabyt/fudge](https://github.com/petabyt/fudge): GPL-3.0, só como referência; não copiar código.
- **No iOS, o USB passa pelo ImageCaptureCore.** O `ICCameraDevice.requestSendPTPCommand` existe desde o iOS 13. Inferência: é o caminho do Fuji X Weekly no iPhone.

### Limites que o app precisa assumir

1. **O dial de modo é físico** (inferência forte). O app escolhe valores dentro do modo do dial e, no modo M, controla abertura, velocidade e ISO por Wi-Fi. Ele não tira a câmera de A para M. A tela diz isso em vez de esconder.
2. **Bancos só por cabo USB-C** (fato). O envio sem fio fica para depois de um teste na câmera.
3. **Garantia e App Store.** O Fuji X Weekly publica o recurso como não oficial e avisa sobre a garantia. Há precedente na loja, mas sem garantia de aprovação futura.
4. **Bancos da X-M5: C1–C4** (Quick Start oficial), mais as posições FS1–FS3 do dial de simulação. O número de bancos de vídeo não foi confirmado.

## 2. Ajustes de imagem da X-M5

Fonte: o manual oficial ([IMAGE QUALITY SETTING](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting/index.html), [Specifications](https://fujifilm-dsc.com/en/manual/x-m5/technical_notes/spec/index.html)). Os valores estão em `catalog/catalog.json › parameters`.

- **Simulações:**
  - Cor: PROVIA, Velvia, ASTIA, CLASSIC CHROME, REALA ACE, PRO Neg. Hi, PRO Neg. Std, CLASSIC Neg., NOSTALGIC Neg., ETERNA, ETERNA BLEACH BYPASS.
  - P&B: ACROS e MONOCHROME, cada um com filtro Ye, R ou G, e SEPIA.
- **Dial de simulação:** 8 posições fixas, mais FS1–FS3 e C ([Quick Start](https://fujifilm-x.com/en-gb/learning-centre/quick-start-guide-fujifilm-x-m5)).
- **Faixas:**
  - Tone Curve (Highlight e Shadow), Color, Sharpness e High ISO NR: −4 a +4. A Tone Curve vai só de −2 a +4.
  - Clarity: −5 a +5.
  - WB em Kelvin: 2500–10000, passo de 10 K.
  - DR200 exige ISO ≥ 320; DR400 exige ISO ≥ 640.
  - D Range Priority diferente de OFF deixa Tone Curve e DR automáticos.
  - ISO: 160–12800, estendido 80–51200.
- **Sem confirmação no manual:**
  - WB shift ±9 (padrão das Fujifilm).
  - Monochromatic Color ±18.
  - Os limites do ISO AUTO 1–3.

## 3. Concorrentes no iOS

| App | O que faz | Preço | Onde a gente pode ganhar |
| --- | --- | --- | --- |
| [Fuji X Weekly](https://fujixweekly.com/app/) | 400+ receitas; envia uma receita por cabo | Grátis; Patron US$19,99/ano | Escolher a receita pelo clima e pela cena; montar os 4 bancos de uma vez; exposição para iniciante |
| [Film Recipes](https://apps.apple.com/us/app/id6741566252) | 800+ receitas | US$14,99 | Envio para a câmera |
| [FilmDesk](https://apps.apple.com/app/id6832347294) | Grava receitas por USB-C | Grátis | Guia de exposição e níveis |
| [Fuji Frame](https://apps.apple.com/fi/app/id6780652234) | Gera receitas com IA e grava em C1–C7 | Compras no app | Recomendação explicada, sem "caixa-preta" |
| Huginn ([PetaPixel](https://petapixel.com/2026/09/12/this-new-app-is-the-first-to-send-custom-recipes-to-fujifilm-cameras-wirelessly/)) | Envio sem fio | Grátis + Pro | A ver; é o concorrente técnico mais próximo |
| FUJIFILM XApp | Remoto oficial, hora, firmware | Grátis | Não grava receitas nem explica exposição |

Lacunas: notas na App Store da maioria; XApp e Huginn não foram abertos.

## 4. Licença das receitas

- **O Fuji X Weekly proíbe copiar ou republicar** ([termos do app](https://fujixweekly.com/app/)). film.recipes, open-fuji-recipes e a planilha comunitária não declaram licença; vale "todos os direitos reservados".
- **Decisão que segue daqui:**
  - o catálogo embutido no app só tem receitas originais nossas;
  - receitas de terceiros entram só como **link** (nome, autor, URL), ou como receita que a pessoa digita para uso próprio, salva no aparelho dela.
- Não é parecer jurídico.

## 5. Níveis de uso (UX)

- Nenhum app de câmera pesquisado tem modo "beginner/medium/pro" documentado.
- O mais próximo é o [Kino](https://appleinsider.com/articles/24/05/29/new-kino-app-by-halide-developer-is-perfect-for-novice-and-pro-videomakers), com ajustes automáticos para quem começa e lições.
- O [Halide Process Zero](https://lux.camera/process-zero-manual) reduz a exposição a um controle só.
- Proposta (inferência de UX): cada nível mostra menos controles, e um controle "macro" do nível médio move vários parâmetros juntos. Isso está modelado em `catalog.json › levels` e `macros`.

## O que trazer para o produto

1. Escolher a receita pelos fatores do momento (clima hora a hora, luz, cena, pessoa ou paisagem, gosto), com o motivo escrito.
2. Montar os bancos C1–C4 de uma vez por USB-C, com validação local (DR × ISO, D Range Priority × Tone Curve) antes de enviar.
3. Exposição guiada por situação no Beginner; remoto por Wi-Fi no Pro, respeitando o dial.
4. Catálogo próprio e aberto, versionado em JSON, sem copiar terceiros.
