# Como o Dialed cria receitas

Este é o método de criação do catálogo e das receitas que o app gera. Ele se apoia na pesquisa de [research/2026-12-06-how-to-create-recipes.md](research/2026-12-06-how-to-create-recipes.md). Quando a fase 1 confirmar ou derrubar algo na X-M5 real, este documento muda junto com o catálogo.

## Princípio

**Um motor determinístico no centro, várias fontes em volta.** Toda receita, venha de onde vier, passa pelo mesmo validador (faixas, passos e `constraints` do catálogo) antes de aparecer na tela ou ir para a câmera. Nenhuma fonte, nem a IA, grava algo que o validador recusou.

```
autoria (looks) ─┐
condições de luz ┼─► motor (look × condição) ─┐
Foundation Models ─► proposta tipada ──────────┤
EXIF de uma foto ──► leitura dos MakerNotes ───┼─► validador ─► receita ─► tela / câmera
receita digitada ──► conversão IV→V ───────────┤
Core ML (depois) ──► previsão ─────────────────┘
```

## 1. Autoria de um look

Um look é a intenção estética, independente da luz: "slide vívido", "negativo dos anos 90", "P&B granulado". Ele mora em `catalog/source/looks.json` e é escrito à mão, seguindo os 13 passos do método publicado no Fuji X Weekly, aqui resumidos:

1. **Referência.** Escolha 5–10 fotos que mostram o look. Use fotos próprias ou scans de filme de domínio público, nunca a receita de outra pessoa.
2. **Simulação-base.** Escolha pelo caráter geral: saturação, contraste e a cor da pele.
3. **Faixa dinâmica.** Decida pela curva: filme com ombro suave pede DR200 ou DR400.
4. **Balanço de branco em Kelvin.** Defina pela cor da base, quente ou fria.
5. **WB Shift.** Use para a camada dominante: R+ puxa para o laranja, B+ para o azul. Os dois não acontecem juntos.
6. **Highlight e Shadow.** Desenham a curva de densidade.
7. **Color.** Ajusta a saturação geral.
8. **Color Chrome Effect e FX Blue.** Dão profundidade aos tons saturados e ao azul.
9. **Clarity.** Dá textura de meio-tom. Deixe em 0 quando o look não pede, porque deixa o disparo mais lento.
10. **Grão.** Escolha a força e o tamanho pelo ISO do filme imitado.
11. **Nitidez e redução de ruído.** O padrão é NR −4 e nitidez ≤ 0 para um look "de filme".
12. **Teste.** Fotografe as cenas do protocolo de teste (seção 7).
13. **Iteração.** Compare com as referências e ajuste um parâmetro por vez.

Cada look registra:
- `intent`: uma frase;
- as facetas (mood, palette, era, family, subject, goal, season, environment);
- o nível (beginner, medium ou pro);
- `fits`: as condições de luz em que ele funciona.

Flags opcionais:
- `wbLocked`: a condição não mexe no WB, porque o WB é o look;
- `keepGrain`: à noite o grão cai para "weak", não some;
- `evBias`: o look pede exposição mais clara ou mais escura.

**Regras de nome:** nada de marca de filme no nome (Portra, Kodachrome, CineStill). Use nomes próprios e, se ajudar, "inspirada em" só na descrição.

## 2. Condições de luz

Uma condição é um ajuste por luz, independente do look. Elas moram em `catalog/source/conditions.json`. São 13, das classes do Sunny 16 às de interior.

Cada condição traz:
- os deltas, numa linguagem curta: `+n`, `=v`, `>=v`, `<=v`, sobre números ou escadas `off < weak < strong` e `dr100 < dr200 < dr400`;
- a faixa de ISO automático e a velocidade mínima;
- a compensação de exposição sugerida;
- a frase de adaptação mostrada ao usuário.

O `lightResolver` escolhe a condição a partir do contexto: interior, fase do sol, ambiente, neve, chuva, visibilidade, contraluz, cobertura de nuvens e sombra. A ordem das regras é a prioridade.

## 3. O motor: look × condição

`scripts/build_recipes.py` aplica cada condição em cada look compatível e gera `catalog/generated/recipes.json`:

1. Parte dos `defaults` mais os ajustes do look.
2. Aplica os deltas da condição, respeitando `wbLocked` e `keepGrain`.
3. Limpa o que não se aplica: Kelvin sem WB de temperatura, tamanho de grão sem grão, monocromático em simulação colorida.
4. Calcula o ISO: o mínimo é o maior entre 160 e o mínimo da DR (DR200 ≥ 320, DR400 ≥ 640); o máximo e a velocidade vêm da condição.
5. Calcula a exposição: a faixa da condição mais o `evBias`, arredondada a terços.
6. Remove duplicatas: duas combinações com os mesmos ajustes viram uma.
7. Calcula as facetas e os atributos (vividness, warmth, contrast, skin, lowLight, grain) a partir dos ajustes e da simulação.

Hoje: 36 looks, 13 condições, **232 receitas válidas**, todas com origem `generated` e licença CC BY 4.0. Esse conjunto é também a **linha de base** de qualquer modelo: uma IA que não supera o motor nas cenas de teste não entra.

## 3.1 Looks em vídeo

O mesmo look vira receita de vídeo (`build_video()` em `scripts/build_recipes.py`), com regras próprias:

- **Luz.** Um look com condições de noite ou interior (`night-city`, `neon-night`, `indoor-warm`, `blue-hour`) ganha a versão `low-light`; um com condições de dia ganha a `day`. Muitos têm as duas.
- **Ajustes.** Simulação, balanço e desvio do look ficam iguais. Cor vai até +2 no máximo, nitidez fica 2 abaixo (vídeo nítido parece duro), DR200 de dia e DR100 à noite, redução de ruído −2 de dia e 0 à noite, ISO automático 320–3200 de dia e 160–6400 à noite.
- **O que fica de fora.** Grão, Color Chrome, Color Chrome FX Blue, Clarity e curva de tom não entram, porque os parâmetros dizem que valem só para foto. Isso é suposição até a fase 1 conferir na câmera.
- **Log.** Para quem vai editar, uma receita F-Log2 por LUT oficial: cor, nitidez e ruído neutros, ISO 1250–6400, balanço fixo. O look vem do LUT na edição.

## 3.2 Situações e a velocidade mínima

Cada situação diz o que fazer, e o motor confere se dá para fazer com o equipamento da pessoa:

1. **Na mão.** O tempo mais lento seguro é 1/(focal × 1,5). Uma lente com OIS ganha metade dos stops anunciados (a XC15-45, com 3 stops, ganha 1,5). Exemplo: a 45 mm, 1/(45 × 1,5) ≈ 1/68, e com 1,5 stop de crédito ≈ 1/24.
2. **Movimento.** O assunto põe outro piso: parado nenhum, lento 1/60, andando 1/125, rápido 1/500, muito rápido 1/2000.
3. **Vale o mais rápido dos dois.** No app, o ISO automático recebe esse tempo como velocidade mínima. Com outra lente, o app refaz a conta com a focal e o OIS dela.
4. **Vídeo segue outra regra.** O obturador é o dobro dos quadros (regra dos 180°): 1/50 ou 1/100 nos países de 50 Hz, 1/60 ou 1/120 nos de 60 Hz. Sob LED ou fluorescente, o tempo acompanha a rede elétrica para não aparecerem faixas.

## 4. Foundation Models: "descreva" e "use esta foto"

Para quem tem Apple Intelligence no iOS 27 ou depois. Sem ela, o app usa a busca por facetas, que dá o mesmo resultado com menos conversa.

**Entrada:**
- texto ("praia no fim da tarde, cores quentes, nada saturado");
- ou uma foto de referência, como `Attachment`, reduzida antes para gastar menos tokens.

**Fluxo:**
1. O modelo responde num tipo `@Generable` que **não é a receita crua**: são facetas (light, mood, palette, subject, era) mais intenções em escala ("um pouco mais quente", "contraste alto").
2. Uma ferramenta `findLooks(facets)` (tool calling) devolve os 3 looks mais próximos do catálogo.
3. Uma ferramenta `resolveLight(context)` usa o `lightResolver` quando há hora, clima ou lugar.
4. O motor monta a receita (look × condição) e aplica as intenções pelas `macros` (warmth, vividness, contrast, texture), que já são limitadas.
5. O validador confere tudo. Se recusar, o app corrige pela regra (por exemplo, sobe o ISO mínimo) e mostra o porquê.
6. A tela mostra a receita, o look de origem e a frase do motivo.

**Por que assim:** o modelo nunca escolhe um número fora de faixa nem uma combinação que a câmera recusa, porque quem escreve os números é o motor. O `@Guide` limita as escalas, mas o validador continua obrigatório: há relato de `anyOf` não imposto.

**Fora do escopo:**
- **Adapters:** o toolkit 26.0.0 é o último e não serve no iOS 27, e cada adapter tem ~160 MB.
- **Private Cloud Compute:** dá para avaliar depois, porque é grátis abaixo de 2 milhões de primeiros downloads, mas tem cota diária e muda a conversa de privacidade.
- **Tamanho do contexto:** ler `contextSize` em tempo de execução, sem supor 8192.

## 5. Ler a receita de uma foto (EXIF)

Uma foto JPEG ou HEIF da Fujifilm traz a receita nos MakerNotes. O app lê os tags documentados no exiftool:

| Ajuste | Tag | Decodificação |
| --- | --- | --- |
| Simulação | FilmMode 0x1401 | tabela de valores; P&B pela Saturation |
| Grão | 0x1047 (força), 0x104c (tamanho) | tabela do exiftool (confirmar na X-M5) |
| Color Chrome | 0x1048 | off/weak/strong |
| FX Blue | 0x104e | off/weak/strong |
| WB fine tune | 0x100a | ÷20 nas câmeras novas (confirmar na X-M5) |
| Highlight, Shadow | 0x1041, 0x1040 | −16 = +1 |
| Color, Sharpness | 0x1003, 0x1001 | tabela; 0x8000 = "da simulação" |
| NR | 0x100b, 0x100e | dois IDs com escalas diferentes |
| Clarity | 0x100f | ÷1000 |
| DR | 0x1402 | DR100/200/400 ou auto |

**Regras:**
- Foto sem MakerNotes (passou por apps de mensagem) → o app avisa e oferece "estimar pela imagem" (seção 8).
- Foto de sensor X-Trans IV → aplica a conversão da seção 6 e marca a geração.
- O resultado passa pelo validador e vira uma receita `imported`, da própria pessoa, sem publicação.

Na fase 1: fotografar a X-M5 com valores conhecidos e conferir cada tag, inclusive o WB fine tune e as duas NR.

## 6. Receitas de outras gerações

Receitas X-Trans IV, digitadas pela pessoa ou lidas do EXIF, viram X-Trans V assim: em Classic Chrome, Classic Neg, Eterna e Eterna Bleach Bypass, o Color Chrome FX Blue cai um passo (Strong → Weak, Weak → Off). A receita ganha o selo "convertida de X-Trans IV". Simulações que não existem na X-M5 são recusadas com o motivo.

## 7. Como avaliar uma receita

**Protocolo de teste (por look, antes de entrar no catálogo):**
- 6 cenas fixas: sol de meio-dia, céu cinza, sombra aberta, hora dourada, interior quente e noite na cidade;
- sempre a mesma lente e o mesmo enquadramento;
- RAW + JPEG.

Os JPEGs com o look são comparados lado a lado com as referências. Quem decide é o autor.

**Medida objetiva (para modelos, não para looks):** um ColorChecker em luz de dia, comparado pelo ΔE2000 só na croma (a luminância fica de fora, porque o erro de exposição infla o ΔE). Ela serve para comparar a receita prevista por um modelo com a receita verdadeira, renderizadas na câmera a partir do mesmo RAW.

**Linha de base:** o motor da seção 3. Um modelo só entra no app se, no conjunto de teste, acertar a simulação e ficar mais perto da referência do que o look mais próximo do catálogo.

## 8. Modelo próprio (depois da 1.0)

**Dados:**
- A câmera renderiza os mesmos RAWs com centenas de receitas do catálogo pelo protocolo de conversão RAW (perfil d185, já decifrado no libfuji).
- Cada JPEG sai com o rótulo exato, sem direito de terceiros.
- Escala-alvo: 300 RAWs próprios × 232 receitas ≈ 70 mil pares.
- Isso fica em experimento até alguém (nós) medir se o lote por USB aguenta esse volume.

**Modelo:**
- backbone leve de imagem com duas saídas: classificação (simulação, grão, CCE, FX Blue, DR) e regressão (Highlight, Shadow, Color, WB shift);
- treinado no Mac e convertido para Core ML;
- alvo de ~5 MB, uma estimativa a confirmar.

**Uso:**
- "receita a partir de qualquer foto", inclusive sem EXIF;
- a previsão passa pelo validador e é encaixada no look mais próximo para ganhar nome e motivo.

**Alternativa:** um modelo local via `MLXLanguageModel` ou `CoreAILanguageModel`, se o open source do framework tornar isso mais simples que um Core ML próprio. A decisão sai num ADR quando a fase chegar.

## 9. Popularidade e descoberta sem coletar dados

**Na 1.0:**
- **Coleções editoriais:** por luz, lugar, estação e objetivo, curadas no catálogo, por exemplo "Inverno na Europa", "Noite na cidade" e "Retratos de família".
- **Os seus mais usados:** contados só no aparelho, a partir de enviar para a câmera, salvar e aplicar, guardados no iCloud da pessoa.
- **Em alta:** curadoria editorial com data, sem telemetria.

**Depois, se fizer sentido:** comunidade opcional, com consentimento explícito, contando "usei esta receita" sem identificador. Isso muda o rótulo de privacidade de "Dados não coletados" para Product Interaction e exige as regras de conteúdo de usuário (filtro, denúncia, bloqueio).

## 10. Compartilhar

Uma receita compartilhada é o JSON validado:
- num link `dialed://recipe?...` ou num QR;
- com o autor quando a pessoa quiser;
- com a geração do sensor.

Ao abrir, o app valida de novo e converte a geração se precisar. Na 1.0 não há servidor: o link carrega a receita inteira.

## 11. Origens de uma receita

| `origin.kind` | De onde vem | Pode ir no catálogo embutido? |
| --- | --- | --- |
| `original` | Autoria à mão (os 12 da v1) | sim |
| `generated` | Motor look × condição | sim |
| `ai` | Foundation Models ou Core ML, sempre via motor | não, fica com a pessoa |
| `imported` | EXIF, link, QR | não, fica com a pessoa |
| `user` | Editor ou digitada de um blog | não, fica com a pessoa |
| `community-link` | Link para a receita de outra pessoa | só o link e o crédito |
