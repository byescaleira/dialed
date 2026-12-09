---
title: "Outras Fujis: quais corpos o catálogo pode cobrir e como converter receitas IV → V"
date: 2026-12-08
kind: report
cameras:
  - x-m5
  - x-t50
  - x-t30-iii
  - x-e5
  - x100vi
  - x-s20
  - x-t5
  - x-h2
  - x-h2s
  - x-t6
  - x-t30-ii
  - x-e4
  - x100v
  - x-t4
topics:
  - recipes
  - market
language: pt-BR
---
# Outras Fujis: quais corpos o catálogo pode cobrir e como converter receitas IV → V

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-08, um ângulo (referências) e uma rodada de conferência. As fichas vêm das páginas oficiais de especificações da Fujifilm, lidas por extração automática; onde a página não listou um item, ficou "não listado".
- **Pergunta:** "Que corpos Fujifilm compartilham os ajustes de receita da X-M5, o que muda entre eles, e qual é a regra para usar receitas X-Trans IV numa câmera de quinta geração?"
- **Decisão que destrava:** se o catálogo cresce para outras câmeras depois da 1.0, que campos ele precisa por corpo e como importar receitas antigas.

## Resposta curta

1. **A "geração" das receitas segue o processador, não o sensor.** A X-M5, a X-T30 III e a X-S20 têm sensor X-Trans CMOS 4 de 26,1 MP com X-Processor 5, e o Fuji X Weekly as trata como quinta geração junto com X-T50, X-E5, X100VI, X-T5, X-H2 e X-H2S (alta, ficha oficial da X-M5 conferida). O catálogo já marca a X-M5 com `generation: 5` e o sensor certo.
2. **A conversão IV → V é um ajuste só:** nas receitas com Classic Chrome, Classic Negative, Eterna e Eterna Bleach Bypass, baixar o Color Chrome FX Blue um passo (Strong vira Weak, Weak vira Off). O autor diz que é opcional (alta, artigo conferido).
3. **A sexta geração chegou.** A X-T6 foi lançada em 2026-12-02 com sensor X-Trans CMOS 6 HR de 40,2 MP, X-Processor 6 e uma 21ª simulação, Forte Chrome (alta, comunicado oficial). Ela troca o D-Range Priority por "Area Optimal D Range" e, segundo o Fuji X Weekly, receitas dela podem pedir cerca de 1/3 de stop a mais (média).
4. **O que separa os corpos de quinta geração é a lista de simulações:** Reala Ace aparece na X-M5, X-T50, X-T30 III, X-E5 e X100VI, mas não na X-S20, X-T5, X-H2 e X-H2S (média, fichas oficiais por extração). Uma receita com Reala Ace não serve nesses quatro.

## Achados

### Quinta geração (X-Processor 5)

Fichas em `https://fujifilm-x.com/en-us/products/cameras/<corpo>/specifications/`, lidas em 2026-12-08. Grain com tamanho, Color Chrome FX Blue, Clarity ±5 e Monochromatic Color aparecem em todas.

| Corpo | Sensor | Simulações | IBIS | Visor | Obturador mec. | Sync |
| --- | --- | --- | --- | --- | --- | --- |
| [X-M5](https://www.fujifilm-x.com/en-us/products/cameras/x-m5/specifications/) | CMOS 4, 26,1 MP | 20, com Reala Ace | não | sem EVF | 1/4000 | 1/180 |
| [X-T50](https://fujifilm-x.com/en-us/products/cameras/x-t50/specifications/) | CMOS 5 HR, 40,2 MP | 20 | 7,0 stops | EVF 0,39" | 1/4000 | 1/180 |
| [X-T30 III](https://fujifilm-x.com/en-us/products/cameras/x-t30-iii/specifications/) | CMOS 4, 26,1 MP | 20, com Reala Ace | não | EVF 0,39" | 1/4000 | 1/180 |
| [X-E5](https://fujifilm-x.com/en-us/products/cameras/x-e5/specifications/) | CMOS 5 HR, 40,2 MP | 20, com Reala Ace | 7,0 stops | EVF 0,39" | 1/4000 | 1/180 |
| [X100VI](https://fujifilm-x.com/en-us/products/cameras/x100vi/specifications/) | CMOS 5 HR, 40,2 MP | 20, com Reala Ace | 6,0 stops | OVF + EVF | 1/4000 (lâmina) | não listado |
| [X-S20](https://fujifilm-x.com/en-us/products/cameras/x-s20/specifications/) | CMOS 4, 26,1 MP | 19, sem Reala Ace | 7,0 stops | EVF 0,39" | 1/4000 | 1/180 |
| [X-T5](https://fujifilm-x.com/en-us/products/cameras/x-t5/specifications/) | CMOS 5 HR, 40,2 MP | 19, sem Reala Ace | 7,0 stops | EVF 0,5" | 1/8000 | 1/250 |
| [X-H2](https://fujifilm-x.com/en-us/products/cameras/x-h2/specifications/) | CMOS 5 HR, 40,2 MP | 19 | 7,0 stops | EVF 0,5" | 1/8000 | 1/250 |
| [X-H2S](https://fujifilm-x.com/en-us/products/cameras/x-h2s/specifications/) | CMOS 5 HS, 26 MP | 19 | 7,0 stops | EVF 0,5" | 1/8000 | 1/250 |

### Sexta geração e X Half

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| X-T6 lançada em 2026-12-02: X-Trans CMOS 6 HR de 40,2 MP, X-Processor 6, Forte Chrome como 21ª simulação (baseada no FUJICHROME fortiaSP) | alta | [Fujifilm UK, comunicado](https://www.fujifilm.com/uk/en/news/mirrorless-digital-camera-FUJIFILM-X-T6), [PetaPixel](https://petapixel.com/2026/12/02/the-fujifilm-x-t6-features-new-processor-sensor-and-dramatically-improved-autofocus/), 2026-12-02 |
| X-T6: IBIS 8,0 stops, EVF 0,5", obturador 1/8000, sync 1/250, Smooth Skin e Monochromatic Color | média (extração da ficha) | [X-T6, especificações](https://fujifilm-x.com/en-us/products/cameras/x-t6/specifications/), 2026-12 |
| Na X-T6, o D-Range Priority dá lugar ao "Area Optimal D Range"; o Strong antigo não tem equivalente, e receitas podem pedir ~1/3 de stop a mais | média | [Fuji X Weekly, tag Area Optimal D Range](https://fujixweekly.com/tag/area-optimal-d-range/), 2026-12 |
| X Half (X-HF1): sensor de 1", 17,74 MP, lente fixa 10,8 mm f/2,8, 13 simulações com Reala Ace, Classic Neg. e Nostalgic Neg., sem Eterna Bleach Bypass | média | [X-HF1, especificações](https://www.fujifilm-x.com/en-ie/products/cameras/x-hf1/specifications/), 2026-12-08 |

### Quarta geração (X-Processor 4, sensor CMOS 4 de 26,1 MP)

| Corpo | Simulações | IBIS | Obturador mec. | Sync |
| --- | --- | --- | --- | --- |
| [X-T30 II](https://fujifilm-x.com/en-us/products/cameras/x-t30-ii/specifications/) | 18 | não listado | 1/4000 | não listado |
| [X-E4](https://fujifilm-x.com/en-us/products/cameras/x-e4/specifications/) | 18 | não listado | 1/4000 | 1/180 |
| [X100V](https://fujifilm-x.com/en-us/products/cameras/x100v/specifications/) | 17 | não listado | 1/8000 (lâmina) | 1/250 |
| [X-T4](https://fujifilm-x.com/en-us/products/cameras/x-t4/specifications/) | 18 | 6,5 stops | 1/8000 | 1/250 |

As fichas da X-S10 e da X-Pro3 voltaram sem dados.

### Conversão e gravação

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| Receitas IV com Classic Chrome, Classic Negative, Eterna ou Eterna Bleach Bypass: baixar Color Chrome FX Blue um passo no V; ajuste opcional | alta (conferido) | [Fuji X Weekly, 2026-01-26](https://fujixweekly.com/2026/01/26/using-x-trans-iv-recipes-on-x-trans-v-cameras/) |
| O artigo não traz regra para Grain, Clarity, WB shift nem Monochromatic Color; a leitura de que eles não mudam é dedução | estimativa | mesma página |
| No V, Provia e Astia equivalem ao IV com FX Blue Off, e Classic Negative ao IV com Weak | média (só resumo de busca) | [Fuji X Weekly, 2022-11-25](https://fujixweekly.com/2022/11/25/ive-got-the-fujifilm-x-trans-v-blues/) |
| O app Fuji X Weekly grava por USB em todas as quinta geração e nas IV exceto X-T3 e X-T30; uma receita por vez; só ajustes de imagem | alta | [Fuji X Weekly, 2026-09-18](https://fujixweekly.com/2026/09/18/how-to-use-the-new-recipe-transfer-feature-in-the-fuji-x-weekly-app-a-practical-guide/) |
| Na X-E5, os slots FS1–FS3 do dial pedem ajuste manual | média (relato do desenvolvedor) | [Fuji X Weekly, 2026-08-20](https://fujixweekly.com/2026/08/20/new-send-recipes-to-your-camera-directly-from-the-fuji-x-weekly-app/) |

## Referências do mercado

- O Fuji X Weekly organiza as receitas por geração do processador e já abriu a categoria "sexta geração" para a X-T6.

## O que trazer

1. **Campo `filmSimulations` por corpo** como filtro de compatibilidade: uma receita só aparece se a câmera tem a simulação. O catálogo já tem o campo; falta usá-lo para outros corpos.
2. **Importação de receita IV com conversão automática** (FX Blue um passo abaixo nas quatro simulações), com o aviso de que é opcional.
3. **Quando o catálogo crescer**, começar pelos corpos de quinta geração com a mesma lista de 20 simulações da X-M5 (X-T50, X-T30 III, X-E5, X100VI). Diferenças de IBIS, visor e obturador mudam só as dicas de exposição, não as receitas.

## O que não trazer

- A X-T6 na 1.0: a sexta geração muda o D-Range Priority e a exposição, e ainda não há base de receitas.
- Bancos e dial de simulação de outros corpos sem o manual de cada um: nenhuma ficha oficial lista esses dados.

## Contradições

- O nome "X-Trans V" engana: a X-M5 tem sensor de quarta geração. Para receitas, vale o processador; para ruído, faixa dinâmica e resolução, vale o sensor.

## O que não foi pesquisado

- Bancos C e dial de simulação por corpo (só nos manuais).
- Fichas da X-S10 e da X-Pro3, e IBIS, Clarity e bancos do X Half.
- Se o app Fuji X Weekly grava na X Half e na X-T6.
- Smooth Skin por corpo (a extração falhou em vários).
