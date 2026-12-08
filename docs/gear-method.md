# Equipamento: combinar e medir

Este guia explica como o catálogo junta lente, filtro e flash numa recomendação, e como medir cada peça em casa. As regras vêm das pesquisas de 2026-12-08 ([filtros](research/2026-12-08-filters.md), [flashes](research/2026-12-08-flashes.md), [fichas de lentes](research/2026-12-08-fuji-x-lenses.md) e [medição](research/2026-12-08-measuring-gear.md)). Os dados estão em `catalog/catalog.json` (`lenses`, `filters`, `flashes`, `gearRules`, `exposureRules.sceneEv`, `measurementProtocols` e `measurements`).

Os números abaixo são contas sobre tabelas de referência, não medições. Cada exemplar de filtro e de flash varia: por isso existem os testes da seção 4.

## 1. O filtro serve na lente?

Regra `gearRules.filterFit`: **a rosca do filtro é igual à da lente, ou maior com anel de aumento (step-up).** Um filtro menor, com anel de redução, escurece os cantos; o app nunca sugere isso. A regra é prática conhecida e ainda não tem fonte lida (`verified: false`).

| Filtro | Serve direto | Com anel de aumento | Não serve |
| --- | --- | --- | --- |
| ND variável 46 mm (NiSi ND-VARIO) | XF50mmF2 R WR (46 mm) | lentes de 43 mm: XF35mmF2, XF30mm Macro | XC15-45 (52 mm) e qualquer rosca maior que 46 mm |

O validador imprime essa tabela para cada filtro com rosca (`--verbose`) e lista as lentes que ainda não têm rosca conferida.

## 2. Quanto ND a cena pede

Regra `gearRules.ndStops`:

- O tempo que a cena pediria sem filtro é `t_medido = N² / 2^(EV100 + log2(ISO/100))`.
- O ND necessário, em stops, é `log2(t_alvo / t_medido)`.
- O EV100 vem da luz da situação (`exposureRules.sceneEv`): sol 15, nublado claro 13–14, muito encoberto ou sombra 12, casa 5–7.
- O tempo alvo depende do uso:
  - no vídeo, a regra dos 180° (1/50 em 25p nos países de 50 Hz);
  - com flash sem HSS, o sincronismo de 1/180;
  - na foto com obturador mecânico, 1/4000.

Exemplo: XF50mmF2, vídeo 25p a 1/50, ISO 160 (o mínimo em simulação de filme).

| Luz (EV100) | f/2 | f/2.8 | f/4 | f/5.6 | f/8 |
| --- | --- | --- | --- | --- | --- |
| Sol (15) | 8,0 | 7,1 | 6,0 | 5,1 | **4,0** |
| Nublado claro (13) | 6,0 | 5,1 | **4,0** | 3,1 | 2,0 |
| Muito encoberto, sombra (12) | 5,0 | **4,1** | 3,0 | 2,1 | 1,0 |
| Pouca luz, sombra fechada (10) | **3,0** | 2,1 | 1,0 | 0,1 | — |

O que a tabela mostra:

- **Um ND variável de 1–5 stops não dá f/2 no sol em vídeo.** Nos negritos, a conta fica abaixo de 5 stops com folga para o "X".
- **Trate o máximo do anel como limite** (`variableNdMaxIsLimit`). Perto do fim aparecem o "X" e os cantos irregulares. Por isso o app prefere fechar o diafragma a girar até o fim.
- **Em F-Log2 (ISO 1250) somam-se 3 stops** à tabela.
- **Foto com obturador mecânico:** em f/2 no sol, 1/4000 pede 1,7 stop, ao alcance do ND variável. O obturador eletrônico (até 1/32000) dispensa o filtro, com o risco de distorção em movimento rápido.
- **A tolerância de ±1/3 stop é proposta nossa** (`toleranceIsProposal: true`), não um padrão da indústria.

O validador faz a mesma conta para cada situação de vídeo com ND marcado, no sol e com a lente do kit. Ele avisa (`warning`) quando o ND passa de 5 stops. Hoje avisa em cinco situações abertas no máximo (vlog, vertical, cinemática em simulação, P&B e F-Log2). Isso é esperado: o app deve propor fechar o diafragma ou somar um ND fixo.

## 3. Até onde o flash alcança

Regra `gearRules.flashReach`:

- O alcance é `distância = GN × √(ISO/100) / f`, com o número-guia em metros a ISO 100.
- Cada metade de potência multiplica o alcance por 0,71 (1/√2).
- Acima de 1/180 a X-M5 precisa de AUTO FP (HSS), que rende cerca de 2 stops a menos, ou seja, metade do alcance. Esse número é aproximado (`hssLossVerified: false`).
- A Fujifilm sugere −1 a −1,5 EV de compensação no HSS e o assunto a 1–2 m.
- Flash de terceiros não pode pôr mais de 300 V na sapata.

Exemplo: Godox iT30Pro F (GN 15), potência total.

| ISO | Abertura | Alcance até 1/180 | Alcance em HSS (aprox.) |
| --- | --- | --- | --- |
| 160 | f/2 | 9,5 m | 4,7 m |
| 400 | f/2 | 15 m | 7,5 m |
| 400 | f/2.8 | 10,7 m | 5,4 m |
| 160 | f/5.6 | 3,4 m | 1,7 m |

O que a tabela mostra:

- **Preenchimento no sol em f/2 pede 6,2 stops de ND para caber em 1/180.** Com o flash, o caminho é o HSS e o assunto perto. Em f/8 bastam 2,2 stops de ND, e o flash continua em sincronismo normal.
- **Cabeça fixa (iT30Pro, Lux, EF-X20) não rebate no teto:** flash direto, com o difusor. Rebater exige cabeça que inclina (`head: tilt` ou `tilt-swivel`).
- **O número-guia é do fabricante e às vezes no zoom máximo** (`guideNumberAtMm`). Não é medição: o teste `flash-guide-number` mede o real.

## 4. Medir em casa

`measurementProtocols` traz 9 testes. Cada um diz o que preparar, os passos, o que registrar e a unidade. `sourced: false` marca o método que é proposta nossa.

| Teste | Peça | Registra |
| --- | --- | --- |
| `nd-real-stops` | filtro | Stops reais em cada marca do anel |
| `nd-color-cast` | filtro | Desvio de cor em mired, com o balanço travado |
| `vnd-x-pattern` | filtro | A última marca sem "X", por focal |
| `lens-sharpest-aperture` | lente | A abertura mais nítida no centro e no canto |
| `lens-vignetting` | lente | Quanto o canto escurece, em stops |
| `handheld-shutter` | câmera | O tempo mais lento com 8 de 10 fotos nítidas |
| `flash-guide-number` | flash | O número-guia medido |
| `flash-hss-loss` | flash | Quanto o HSS custa, em stops |
| `flash-ttl-consistency` | flash | A variação de exposição em 5 fotos |

Cada resultado vira um item de `measurements`. O registro guarda quem mediu, a data, a câmera, o firmware, as peças, as condições, as repetições, o valor e a unidade:

```json
{
  "id": "nisi-vnd-46-real-stops-max",
  "protocol": "nd-real-stops",
  "subject": { "kind": "filter", "id": "nisi-nd-vario-pro-nano-1-5" },
  "by": "maintainer",
  "date": "2026-12-10",
  "camera": "x-m5",
  "firmware": "1.00",
  "lens": "xf-50-f2-r-wr",
  "focalMm": 50,
  "aperture": 5.6,
  "iso": 160,
  "setting": "last mark",
  "light": "overcast, steady",
  "repetitions": 3,
  "value": 4.7,
  "unit": "stops"
}
```

O exemplo acima é ilustrativo e não está no catálogo. O validador confere se o protocolo, a peça, a câmera e a unidade existem e batem.

Regras para medir:

- **RAW, ou JPEG com nitidez no mínimo e correções como você usa.** A câmera e o firmware entram no registro, porque o resultado depende do corpo.
- **Repita pelo menos 3 vezes** e registre a média. Medição de uma vez só fica com `repetitions: 1`, e o app mostra isso.
- **No app, o resultado fica no aparelho** e só sai se a pessoa compartilhar. No catálogo público entram só medições de quem mantém o repositório ou enviadas por PR, sem nome de pessoa (`by` é um papel, não um nome).

## 5. O que ainda falta conferir

- A rosca das lentes antigas do catálogo sem fonte (o validador lista quais são).
- A perda real do HSS e se a X-M5 dispara flash com o obturador eletrônico.
- Os limiares de aprovação: ±1/3 stop no ND e o desvio aceitável de cor em mired.
- A compatibilidade dos Godox com a X-M5 por teste, no lugar de `reported`.
