---
title: "Conversar com a câmera: o que dá para fazer por Bluetooth, Wi-Fi e USB-C"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - camera-control
  - app
language: pt-BR
---

# Conversar com a câmera: o que dá para fazer por Bluetooth, Wi-Fi e USB-C

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pergunta: que funcionalidades um app de iPhone pode oferecer conversando com a X-M5, por qual canal, e o que o mercado já faz. Complementa [Protocolo e faixas](2026-12-08-protocol-and-ranges.md) (USB-C como canal de gravação) e [Público fora do Japão](2026-12-08-fuji-audience-communities.md) (a conexão como dor nº 1).

## Resposta curta

1. **O XApp oficial já cobre o básico na X-M5** (alta, App Store e manual):
   - transferência de fotos, vídeos e RAW;
   - remoto com visualização;
   - backup e restauração de ajustes;
   - sincronização de data, hora e local;
   - atualização de firmware.

   Ele usa Bluetooth LE para parear e manter o vínculo, e Wi-Fi para os dados. Repetir isso não diferencia nenhum app; só vale se fizer **mais estável** ou **dentro de um fluxo** (por exemplo, gravar a receita e já sincronizar o local da saída).
2. **Não existe SDK oficial da Fujifilm para iOS** (alta). O Camera Control SDK cobre Windows, macOS, Linux e Android só por USB, e lista a X-M5 desde a v1.31. A licença proíbe misturar o SDK com GPL ou LGPL e avisa que o uso pode anular a garantia.
3. **No iPhone, o caminho é o ImageCaptureCore com comandos PTP pelo USB-C** (média-alta: dois apps listam a X-M5 para gravar receitas por USB; o texto conferido do Fuji X Weekly fala de iPads, e o iPhone USB-C é inferência). Há três limites:
   - iPhone com Lightning não funciona;
   - alguns iPads falham;
   - a câmera precisa estar no modo USB RAW CONV./BACKUP RESTORE.
4. **O Bluetooth serve para o que é leve** (média, código aberto e XApp):
   - parear;
   - disparar;
   - mandar data, hora e localização;
   - acordar a câmera para a transferência automática.

   Ajustes por Bluetooth continuam sem prova aberta.
5. **O maior risco é o firmware** (alta). A versão 1.20 da X-M5 mudou o pareamento e a segurança sem fio, e o FUJIFILM Camera Remote no iOS deixou de conectar. Um app de terceiros precisa testar cada firmware novo e ter uma página de compatibilidade.

## Achados

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O XApp v2.7.6 (iOS 14+) pareia por BLE e transfere fotos, filmes e RAW (desde a 2.1.1). Também faz remoto, backup e restauração, sincroniza data, hora e local, e atualiza firmware. | alta | [App Store, XApp](https://apps.apple.com/us/app/fujifilm-xapp/id1586089681), acesso 2026-12-08 |
| A página de compatibilidade do XApp lista a X-M5, mas não detalha que funções valem em cada modelo. | alta | [Fujifilm, compatibilidade do XApp](https://fujifilm-x.com/global/support/compatibility/software/xapp/), acesso 2026-12-08 |
| A localização só sincroniza em segundo plano com a permissão "Sempre". A loja avisa sobre o gasto de bateria. | alta | [App Store, XApp](https://apps.apple.com/us/app/fujifilm-xapp/id1586089681), acesso 2026-12-08 |
| A transferência automática funciona com a câmera desligada se o Bluetooth e a opção de transferir desligada estiverem ativos. Desligar o Bluetooth sem celular conectado poupa bateria. | alta | [Manual da X-M5, app do celular](https://fujifilm-dsc.com/en/manual/x-m5/connections/usage_smartphone_app/), acesso 2026-12-08 |
| O firmware 1.20 da X-M5 mudou o pareamento e a segurança sem fio, e o Camera Remote iOS deixou de conectar (a Fujifilm manda usar o XApp). A 1.30 trata de impressoras instax e correções menores. | alta (conferida) | [Fujifilm, firmware da X-M5](https://fujifilm-x.com/en-us/support/download/firmware/cameras/x-m5/), acesso 2026-12-08 |
| O X Acquire faz backup e restauração por cabo no Mac ou PC. Data e hora, WB personalizado e Quick menu ficam de fora. | alta | [Fujifilm, X Acquire](https://www.fujifilm-x.com/fi-fi/stories/fujifilm-x-acquire-backup-restore-camera-setting/), 2019-03-05 |
| O Camera Control SDK v1.34 (2025-11-12) roda em Windows, macOS, Linux e Android (este só por USB), sem iOS. A X-M5 entrou na v1.31. A página avisa que o uso anula a garantia. | alta | [Fujifilm, Camera Control SDK](https://www.fujifilm-x.com/fi-fi/camera-control-sdk/), acesso 2026-12-08 |
| O EULA do SDK proíbe submetê-lo a licença aberta (§3.9 cita GPL e LGPL) e proíbe engenharia reversa (§3.5). | alta | [Fujifilm, acordo do SDK](https://fujifilm-x.com/global/special/camera-control-sdk/agreement/), acesso 2026-12-08 |
| O ImageCaptureCore documenta `requestSendPTPCommand` no `ICCameraDevice`, e `cameraDeviceCanAcceptPTPCommands` existe desde o iOS 13. | média | [Apple, ICCameraDevice](https://developer.apple.com/documentation/imagecapturecore/iccameradevice), acesso 2026-12-08 |
| O Fuji X Weekly grava receitas por USB-C com câmeras de 5ª geração, incluindo a X-M5. iPhones e iPads com Lightning não funcionam. O texto fala de iPads; o caso do iPhone USB-C com a X-M5 é inferência. | média (conferida) | [Fuji X Weekly, problemas na transferência](https://fujixweekly.com/2026/09/13/fxw-app-recipe-transfer-feature-issues-for-apple-and-android/), 2026-09-13 |
| O FujiShare (beta) grava até 7 receitas num passe USB, relê cada ajuste e salva um ponto de restauração antes. | média | [Notebookcheck, FujiShare](https://www.notebookcheck.net/New-FujiShare-beta-writes-7-Fujifilm-film-recipes-to-C1-C7-over-USB-with-read-back-checks.1378419.0.html), 2026 |
| O Shutter+ lista a X-M5 e oferece intervalômetro, bracketing, live view com histograma, zebra e LUT, GPS e Apple Watch. Preço: US$ 4,49/mês, US$ 29,99/ano ou US$ 79 vitalício. | alta | [App Store, Shutter+](https://apps.apple.com/us/app/shutter-fujifilm-camera-remote/id6478856044), acesso 2026-12-08 |
| O Cascable controla Fuji X por Wi-Fi (US$ 49,99/ano ou US$ 99,99 vitalício). A X-M5 não aparece na loja. | média | [App Store, Cascable](https://apps.apple.com/us/app/cascable/id974193500), acesso 2026-12-08 |
| O libfuji (MIT) cobre Wi-Fi, Bluetooth (pareamento legado e seguro) e USB, incluindo o modo XApp, o PC Autosave e um tether estilo X Acquire. | alta | [GitHub, libfuji](https://github.com/petabyt/libfuji), acesso 2026-12-08 |
| O fp (MIT, arquivado) converte perfis FP1–FP3 e a estrutura de receita trocada por PTP. O fudge é um app Android GPL-3.0, sem versão iOS. | alta | [GitHub, fp](https://github.com/petabyt/fp) e [fudge](https://github.com/petabyt/fudge), acesso 2026-12-08 |
| O furble dispara Fuji, Canon, Nikon e Sony por Bluetooth. A licença foi vista só em índice de terceiros. | média | [GitHub, furble](https://github.com/gkoh/furble), acesso 2026-12-08 |
| O libgphoto2 (LGPL) cita a X-M5 no NEWS e melhorias de PTP/IP para Fuji. | média | [libgphoto2, NEWS](https://raw.githubusercontent.com/gphoto/libgphoto2/master/NEWS), acesso 2026-12-08 |
| O AccessorySetupKit (iOS 18+) descobre e configura acessórios Bluetooth e Wi-Fi com imagem e nome do app, e cuida do consentimento. | alta | [Apple, AccessorySetupKit](https://developer.apple.com/documentation/accessorysetupkit), acesso 2026-12-08 |
| O NEHotspotConfiguration entra no Wi-Fi da câmera por SSID, e a TN3111 recomenda `joinOnce`. Fóruns relatam falhas intermitentes. | média | [Apple, TN3111](https://developer.apple.com/documentation/technotes/tn3111-ios-wifi-api-overview), acesso 2026-12-08 |
| O CoreBluetooth em segundo plano não roda sem limite: há restauração de estado com regras de relançamento. | média | [Apple, TN3115](https://developer.apple.com/documentation/technotes/tn3115-bluetooth-state-restoration-app-relaunch-rules), acesso 2026-12-08 |

### Funcionalidades por canal (só o que tem prova)

| Canal | Com prova | Sem prova aberta |
| --- | --- | --- |
| Bluetooth LE | Parear, disparar, mandar data, hora e local, acordar para transferência automática | Ler bateria e cartão, mudar ajustes |
| Wi-Fi (PTP/IP) | Transferir fotos, vídeos e RAW; remoto com live view; firmware; backup (XApp); intervalômetro e bracketing (Shutter+) | Bulb e foco remoto em fonte aberta |
| USB-C (PTP) | Gravar receitas nos bancos, reler cada ajuste, ponto de restauração | Backup completo dos ajustes no iPhone, tether por cabo |
| Arquivo (JPEG) | Ler a receita nas maker notes (tags do ExifTool, ver [software de edição](2026-12-08-editing-software-mcp.md)) | Leitura das maker notes pelo PhotoKit no iOS atual |

## O que trazer

- **Fluxo "preparar a saída" em vez de um remoto genérico.** Num só fluxo: gravar a receita por USB-C, conferir lendo de volta, salvar um ponto de restauração e lembrar de ligar a sincronização de local no XApp. Cada passo tem prova; o conjunto, nenhum app faz.
- **Pareamento pelo AccessorySetupKit**, quando o Bluetooth entrar (fase 1 ou depois). Ele dá a folha nativa de pareamento com a imagem da câmera, que é a melhor resposta à dor de conexão.
- **Página de compatibilidade por firmware** dentro do app e no site. O app avisa antes de gravar quando o firmware da câmera é mais novo que o último testado.
- **Diagnóstico de conexão em linguagem simples:** modo USB errado, cabo ou iPhone Lightning, câmera em uso por outro app.
- **libfuji (MIT) como referência de protocolo**, com crédito. Nada de código GPL ou LGPL embutido.

## O que não trazer

- **Remoto com live view e transferência na 1.0.** O XApp e o Shutter+ já fazem, e o Wi-Fi é a parte mais instável. A decisão de [Depois do clique](2026-12-07-after-the-shot.md) (orientar, não transferir) continua de pé.
- **O Camera Control SDK.** Não tem iOS, e a licença proíbe engenharia reversa.
- **Bluetooth sempre ligado por padrão.** Gasta bateria da câmera e do iPhone; ligar só quando o usuário pede.
- **Código do fudge (GPL-3.0) ou do libgphoto2 (LGPL) dentro do app** (ver o [risco de GPL na App Store](2026-12-08-editing-software-mcp.md)).

## Contradições

- O XApp diz iOS 14+, e a página de compatibilidade diz 14 a 26: diferença de escopo, não de fato.
- A loja do Cascable diz que a Fuji não transfere RAW por Wi-Fi, mas o XApp transfere desde a 2.1.1. O texto do Cascable parece antigo.
- O manual diz que o Wi-Fi só copia fotos, e o XApp também o usa para firmware.
- O Fuji Recipes cita gravação por Bluetooth na X-M5 ([pesquisa de público](2026-12-08-fuji-audience-communities.md)), sem fonte aberta que mostre como.

## O que não foi pesquisado

- Que funções o XApp libera especificamente na X-M5. Não há lista oficial por função.
- Se o XApp ainda reduz o JPEG a cerca de 3 MP por padrão; a loja não diz.
- O consumo real de bateria da X-M5 com o Bluetooth ligado. Só há o aviso do manual.
- O qDslrDashboard; e se o Cascable suporta a X-M5.
- O formato do arquivo de backup do XApp.
- Leitura de bateria e cartão por BLE ou PTP. Isso pede captura de tráfego com a câmera, fora do escopo sem teste.
