# Catálogo

O `catalog.json` é a fonte de dados do app. Ele segue o `schema.json` (JSON Schema 2020-12) e é validado por `scripts/validate_catalog.py`, que confere o formato e as regras da câmera.

```bash
python3 -I scripts/validate_catalog.py --verbose
```

| Bloco | Para que serve |
| --- | --- |
| `levels` | O que cada nível (Beginner, Medium, Pro) mostra |
| `cameras` | A X-M5: bancos C1–C4 (cada um foto ou vídeo), dial de simulação, canais (BLE, USB, Wi-Fi), ISO, obturador, AF, drive, proporções, estabilização e vídeo |
| `lenses` | 15 perfis: a XC15-45 e as lentes mais citadas para a X-M5 (Fujifilm, Sigma, Viltrox, TTArtisan e uma manual genérica) |
| `filmSimulations` | As 20 simulações da X-M5, com o caráter e os atributos de cada uma |
| `parameters` | Cada ajuste com faixa, passo, nível mínimo, como chega à câmera (`custom-slot`, `remote`, `read-only`) e o código PTP conhecido (`verified: false` até a fase 1) |
| `constraints` | Regras da câmera (DR × ISO, D Range Priority × Tone Curve, Monochromatic só em P&B), com severidade e fonte |
| `macros` | Os 4 controles do Medium (Warmth, Vividness, Contrast, Texture) e os parâmetros que cada um move |
| `recipes` | 12 receitas originais (CC BY 4.0), com atributos de 0 a 5 e etiquetas de luz, cena e clima |
| `situations` | 41 situações de foto por gênero (exposição, AF, drive, medição, erros comuns e fontes) |
| `videoSituations` | 15 situações de vídeo (perfil, resolução, quadros por região, obturador, estabilização, AF, áudio, ND, avisos) |
| `exposureRules` | A regra de velocidade mínima na mão e o piso por movimento do assunto |
| `videoRules` | Regiões de 50 e 60 Hz, a regra dos 180° e de onde vêm os LUTs |
| `scoring` | Entradas (clima, fase do sol, cena, gosto), regras com peso e motivo, e a fórmula da recomendação |
| `kits` | 4 conjuntos prontos para os bancos C1–C4, com bancos de foto e de vídeo |

Regras do catálogo:
- **Receitas de terceiros não entram aqui.** Elas entram como link ou como receita que a pessoa salva para uso próprio (pesquisa, seção 4).
- **Faixa ou código sem fonte fica `rangeVerified: false` ou `verified: false`** até ser conferido na câmera.
- **Toda mudança passa no validador** antes do commit.

## Versão 2 (2026-12-06)

- **Receitas geradas.** `scripts/build_recipes.py` combina os looks de `source/looks.json` com as condições de `source/conditions.json` e grava `generated/recipes.json` (232 receitas, origem `generated`, CC BY 4.0). O método completo está em `docs/recipe-method.md`.
- **Origens.** `origin.kind` aceita `original`, `generated`, `ai`, `imported`, `user` e `community-link`. Só `original` e `generated` entram no catálogo embutido.
- **Facetas.** Cada receita gerada tem `look`, `condition` e `facets`; as facetas e os valores vêm de `source/taxonomy.json`. As `tags` da v1 ficam só nas receitas autorais, até a pontuação passar para facetas (fase 4).
- **Validação.** `python3 -I scripts/validate_catalog.py` confere o catálogo e as receitas geradas juntas: esquema, faixas, passos, `constraints`, e looks, condições e facetas que existam. Rode depois de cada `build_recipes.py`.

## Versão 3 (2026-12-07)

Nasceu das seis pesquisas de 2026-12-07 (`docs/research/README.md`).

- **Bancos de vídeo.** O manual confirma que cada banco C1–C4 pode ser foto ou vídeo ("Custom Mode Setting"). `customSlots.modeTransferVerified` fica `false` até a fase 1 provar que o modo do banco vai pelo USB; até lá o app pede para a pessoa marcar o banco como vídeo à mão, e o validador lembra disso nos kits.
- **Lentes.** Cada perfil traz faixa focal, abertura por focal, OIS em stops, peso, foco mínimo, abertura mais nítida, se a câmera corrige o JPEG e os gêneros em que brilha. Dado sem fonte confirmada fica marcado nas `notes`.
- **Situações de foto.** Ganharam `genre`, `autofocus` (modo, área, detecção), `drive`, `motion`, `handheld`, `shutterType`, `metering`, `flash`, `aspectRatio`, até 3 `mistakes`, `sources` e `needsFieldTest` (verdadeiro quando nenhuma fonte foi conferida).
- **Regra de velocidade.** `exposureRules`: na mão, o tempo mais lento é 1/(focal × 1,5), porque a X-M5 não tem estabilização no corpo; uma lente com OIS ganha metade dos stops anunciados. O movimento do assunto põe outro piso (andando 1/125, rápido 1/500, muito rápido 1/2000). O validador confere cada situação contra os dois, com a XC15-45 na focal mais longa da situação.
- **Vídeo.** `scripts/build_recipes.py` agora também grava `generated/video-recipes.json` (74 receitas): cada look vira uma versão de dia e/ou de pouca luz em simulação de filme, e há uma receita F-Log2 por LUT oficial da Fujifilm (o app só aponta para o LUT, não o distribui). Grão, Color Chrome, Clarity e curva de tom ficam só na foto, conforme o `appliesTo` dos parâmetros; **isso precisa ser conferido na fase 1**.
- **Validação.** Além do que a v2 confere: receitas de vídeo contra `$defs/videoRecipe`, faixas e `constraints`; ISO mínimo de cada perfil (F-Log2 1250); resolução, quadros por região, taxa e proporção existentes na câmera (9:16 só em FHD vertical, 17:9 só em DCI 4K, câmera lenta sem som); AF, drive e luz das situações; e os kits (banco existe, modo existe, receita de foto ou de vídeo existe).
