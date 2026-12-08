---
title: "Protocolo e faixas da X-M5 sem testar na câmera: PTP, bancos e Bluetooth"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - camera-control
  - custom-banks
  - app
language: pt-BR
---
# Protocolo e faixas da X-M5 sem testar na câmera: PTP, bancos e Bluetooth

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-08, um ângulo (tecnologia) e uma rodada de conferência. Nada foi testado em câmera, por decisão do projeto: tudo aqui vem de código aberto, do manual e de apps publicados.
- **Pergunta:** "O que dá para saber, só por fontes abertas, sobre os códigos PTP dos ajustes de receita, o endereçamento dos bancos C1–C4 e a gravação por USB, Wi-Fi e Bluetooth na X-M5?"
- **Decisão que destrava:** o que o catálogo pode marcar como código conhecido, que canal o Dialed usa para gravar e o que fica como risco sem teste.

## Resposta curta

1. **Gravar receita na X-M5 é por USB-C com PTP.** Dois apps fazem isso hoje e listam a X-M5: o Fuji X Weekly (desde 2026-08-20) e o FujiShare, em beta, que relê cada ajuste depois de gravar e salva um ponto de restauração antes (alta).
2. **Por Bluetooth, nenhuma fonte aberta mostra gravação de receita.** Os projetos de engenharia reversa do Bluetooth da Fujifilm (furble, libfuji) cobrem pareamento, disparo, foco e GPS, não ajustes (média: ausência de evidência). Isso contradiz o Fuji Recipes, que cita gravação por Bluetooth na X-M5 ([pesquisa de público](2026-12-08-fuji-audience-communities.md)); fica como ponto a investigar, não como caminho do Dialed.
   - **Atualização (2026-12-08, 2ª rodada):** o Fuji Recipes v1.22 passou a listar a X-M5 para ler e instalar receitas por Bluetooth, e o Huginn (beta) também anuncia envio por Bluetooth. O anúncio foi conferido, o mecanismo não. Ver [Conversar com a câmera](2026-12-08-camera-link-features.md).
3. **Os códigos PTP dos ajustes principais estão no libgphoto2 e no libfuji**, mas a codificação dos valores e o endereçamento de cada banco C1–C4 não estão em nenhuma fonte aberta (alta para os códigos, conferidos no ptp.h).
4. **A X-M5 tem 4 bancos, C1 a C4** (alta, manual conferido). O texto do Fuji X Weekly fala em C1–C7, C1–C6 ou C1–C4 conforme o modelo.
5. **Faixas do manual conferidas:** Highlight e Shadow de −2 a +4, Color e Sharpness de −4 a +4, Clarity de −5 a +5, High ISO NR de −4 a +4 (alta). O catálogo já usa essas faixas.

## Achados

### Códigos PTP (propriedades da Fujifilm)

Fontes: libgphoto2 [`camlibs/ptp2/ptp.h`](https://raw.githubusercontent.com/gphoto/libgphoto2/master/camlibs/ptp2/ptp.h) e libfuji [`lib/fujiptp.h`](https://raw.githubusercontent.com/petabyt/libfuji/master/lib/fujiptp.h), lidos em 2026-12-08 (arquivos sem data). A codificação dos valores não aparece em nenhum dos dois.

| Ajuste | Código | Fonte | Confiança |
| --- | --- | --- | --- |
| Film Simulation | 0xD001 | libgphoto2, libfuji | alta (conferido) |
| Dynamic Range | 0xD007 (DRangeMode); há também 0xD02E (WideDynamicRange) | libgphoto2, libfuji | média: não se sabe qual dos dois é o ajuste da receita |
| WB shift R / B | 0xD00B / 0xD00C (nomes "Tune1" e "Tune2") | libgphoto2, libfuji | baixa: o nome não diz "shift" |
| Temperatura de cor | 0xD017 | libgphoto2, libfuji | média |
| High ISO NR | 0xD01C | libgphoto2, libfuji | média |
| Grain | 0xD023 | libgphoto2, libfuji | média |
| ISO | 0xD02A (ExposureIndex) | libgphoto2, libfuji | média |
| Color Chrome FX Blue | 0xD030 | libgphoto2 | alta (conferido) |
| Clarity | 0xD032 | libgphoto2 | alta (conferido) |
| Highlight Tone / Shadow Tone | 0xD320 / 0xD321 | libgphoto2, libfuji | alta (conferido) |
| Long Exposure NR | 0xD322 | libgphoto2, libfuji | média |
| Custom Setting (banco) | 0xD34C | libgphoto2, libfuji | alta para o código; o endereçamento de C1–C4 não foi achado |
| ISO Auto 1/2/3 | 0xD115, 0xD116, 0xD117 | libgphoto2, libfuji | média: não se sabe que campo cada um guarda |
| Color, Sharpness, Monochromatic Color, Color Chrome Effect | não achados | — | — |

### Gravação por canal

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O app Fuji X Weekly grava receitas na X-M5 por PTP via USB-C (cabo até 1,5 m), sem ISO nem compensação de exposição | alta | [Fuji X Weekly, 2026-08-20](https://fujixweekly.com/2026/08/20/new-send-recipes-to-your-camera-directly-from-the-fuji-x-weekly-app/) |
| A câmera pode recusar valores: Dynamic Range falha com ISO abaixo do mínimo, e Clarity precisa ser 0 fora do modo foto | alta | mesma página |
| A câmera precisa estar em USB RAW CONV./BACKUP RESTORE; cabo Lightning não funciona; X-Pro3, X100V, X-T4, X-S10, X-E4 e X-T30 II podem não conectar a iPads | alta | [Fuji X Weekly, guia prático, 2026-09-18](https://fujixweekly.com/2026/09/18/how-to-use-the-new-recipe-transfer-feature-in-the-fuji-x-weekly-app-a-practical-guide/) |
| O FujiShare (beta iOS) grava em C1–C7 por USB, lista X-M5 e X-T50 para gravação, relê cada ajuste para conferir e guarda ponto de restauração; X-T4 e X-Pro3 só leem | alta | [Notebookcheck, 2026-08-26, atualizado 2026-10-05](https://www.notebookcheck.net/New-FujiShare-beta-writes-7-Fujifilm-film-recipes-to-C1-C7-over-USB-with-read-back-checks.1378419.0.html) |
| O FujiKit (Swift, código aberto) faz backup e gravação de C1–C7 por USB, verificado só no X100VI com firmware 1.10; confere por leitura de volta, não só pelo "OK" do PTP | média (resumo de espelho, repositório não aberto) | [FujiKit no GitHub](https://github.com/maam00/fujikit), [Zeli, 2026-11-30](https://zeli.app/story/50703504.md) |
| O libgphoto2 marca os opcodes Fuji 0x9020–0x9042 como "provavelmente só Wi-Fi"; nenhuma fonte grava receita por PTP/IP no Wi-Fi | média | [ptp.h](https://raw.githubusercontent.com/gphoto/libgphoto2/master/camlibs/ptp2/ptp.h), 2026-12-08 |
| O furble faz engenharia reversa do Bluetooth da Fujifilm só para disparo, foco, pareamento e GPS; não cita a X-M5 nem ajustes | média | [furble](https://github.com/gkoh/furble), 2026-12-08 |
| O libfuji declara conexão por Wi-Fi, Bluetooth e USB, com pareamento BLE legado e seguro, sem falar de receitas | média | [libfuji](https://github.com/petabyt/libfuji), 2026-12-08 |

### Faixas do manual da X-M5

| Ajuste | Faixa | Fonte |
| --- | --- | --- |
| Highlight / Shadow Tone | −2 a +4 | [Manual X-M5, Image Quality Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting/), 2026-12-08 |
| Color, Sharpness, High ISO NR | −4 a +4 | mesma página |
| Clarity | −5 a +5 | mesma página |
| Dynamic Range | Auto, 100%, 200% (ISO 320 a 12800), 400% (ISO 640 a 12800) | mesma página |
| ISO Auto | padrão 160 a 12800; máximo 400 a 12800; velocidade mínima 1/4000 a 30 s ou Auto | [Manual X-M5, ISO](https://fujifilm-dsc.com/en/manual/x-m5/taking_photo/iso/), 2026-12-08 |
| Bancos | C1 a C4 | [Manual X-M5](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting/), conferido em 2026-12-08 |

## Referências do mercado

- O FujiShare define o padrão de segurança da gravação: ponto de restauração antes, leitura de volta depois, ajuste a ajuste.
- O Fuji X Weekly mostra os limites reais: ISO e compensação não vão, e a câmera recusa combinações inválidas.

## O que trazer

1. **USB-C como único canal de gravação na 1.0**, com o modo USB RAW CONV./BACKUP RESTORE explicado num guia de três passos.
2. **Backup do banco antes, leitura de volta depois**, e a mensagem de erro quando a câmera recusar um valor.
3. **Validação antes de enviar**: DR200 só com ISO 320 ou mais, DR400 com 640 ou mais, Clarity 0 nos bancos de vídeo. Isso já existe como regra no catálogo e deve barrar o envio.
4. **Códigos PTP no catálogo com `verified: false`** e a fonte (libgphoto2 ou libfuji), acrescentando Clarity (0xD032) e Color Chrome FX Blue (0xD030).

## O que não trazer

- Gravação por Bluetooth ou por Wi-Fi: nenhuma fonte aberta mostra como.
- Promessa de enviar ISO ou compensação para o banco.

## Contradições

- O Fuji Recipes cita gravação por Bluetooth com a X-M5; os projetos abertos de Bluetooth não mostram nada parecido. Pode ser um protocolo não documentado ou marketing; sem teste, não entra.
- Os códigos de WB shift se chamam "Tune1" e "Tune2" nas duas bibliotecas. A suposição de que são os eixos R e B é dedução.

## O que não foi pesquisado

- Codificação dos valores de cada propriedade (inteiro com sinal, múltiplos de 10 etc.).
- Códigos de Color, Sharpness, Monochromatic Color e Color Chrome Effect.
- Como o PTP endereça cada banco C1–C4 e o nome do banco.
- O código do FujiKit (só o resumo) e a documentação do Camera Control SDK.
- Esses pontos só fecham com captura de tráfego USB ou teste em câmera, fora do escopo atual.
