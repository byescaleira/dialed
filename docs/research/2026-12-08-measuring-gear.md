---
title: "Como medir o equipamento: EV, lentes, filtros, flash e a câmera"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - measurement
  - lenses
  - filters
  - flash
language: pt-BR
---

# Como medir o equipamento: EV, lentes, filtros, flash e a câmera

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pergunta: como o app (e quem mantém o catálogo) mede lentes, filtros e flashes de verdade, de um jeito que dê para comparar?

## Resposta curta

- **A base de tudo é o EV.**
  - A fórmula é EV = log2(N²/t), e cada cena tem um EV100 típico: sol 15, nublado 12–13, casa 5–7, rua iluminada 8.
  - Com o EV, o app calcula exposição, ND e alcance de flash sem precisar medir nada.
- **Laboratórios medem melhor do que dá para medir em casa, mas o método caseiro é suficiente para o app.**
  - Nitidez: os laboratórios usam MTF com borda inclinada (Imatest, ISO 12233). Em casa, comparar centro e canto num muro de tijolos já mostra a abertura em que a lente rende melhor.
  - Cor: os laboratórios medem o erro de balanço em ΔE e em CCT. Em casa, basta um cartão cinza.
- **O resultado depende do corpo, do firmware e do processamento.** Toda medição guarda a câmera, a lente, o filtro, a luz e as configurações, e sai de RAW ou de JPEG com nitidez zero.
- **Quase nenhum limiar de aprovação tem fonte.** Os limiares do catálogo são proposta nossa, marcada como tal: ND certo se errar no máximo ±1/3 stop; dominante aceitável se o desvio couber num valor em mired ainda a definir.

## Achados

| Afirmação | Confiança | Fonte |
| --- | --- | --- |
| EV = log2(N²/t); EV100: 16 neve com sol, 15 sol pleno, 14 sol velado, 13 nublado claro, 12 muito encoberto, 12–14 antes do pôr do sol, 8 rua iluminada, 9–10 neon, 5–7 casa, −3 a −2 paisagem com lua cheia | média (referência) | [Wikipedia, Exposure value](https://en.wikipedia.org/wiki/Exposure_value), acesso 2026-12-08 |
| Sunny 16: f/16 e 1/ISO no sol; f/22 neve, f/11 nublado leve, f/8 nublado, f/5.6 muito nublado, f/4 sombra ou pôr do sol; contraluz +1 stop | média | [Wikipedia, Sunny 16](https://en.wikipedia.org/wiki/Sunny_16_rule) |
| Imatest SFR segue a ISO 12233 (borda inclinada) com MTF50; mede o sistema todo e em vários pontos do quadro | alta | [Imatest, lens testing](https://www.imatest.com/docs/lens_testing/) |
| Lenstip: RAW sem edição, MTF no centro e na borda, distorção com grade, queda de luz numa superfície branca uniforme; resultado depende do corpo | média-alta | [Lenstip, how we test](https://lenstip.com/2.2-article-How_do_we_test_the_lenses__Evaluation_criteria.html) |
| Imatest ColorCheck mede o erro de balanço nos cinzas e o converte em erro de temperatura de cor | alta | [Imatest, ColorCheck](https://www.imatest.com/docs/colorcheck/) |
| ND variável: testar a faixa útil e tratar o máximo como limite; cor com cartão cinza e balanço travado | média (fabricante) | [K&F, X pattern](https://www.kfconcept.com/blog/variable-nd-filter-x-pattern) |
| X-M5: 4K com crop de 1,18x em modo de baixa potência; mais de 1 h de gravação a 25 °C e cerca de 20 min a 40 °C, segundo a Fujifilm | média-alta | [DPReview](https://www.dpreview.com/reviews/4283162349); [Fujifilm, specs](https://fujifilm-x.com/global/products/cameras/x-m5/specifications/) |
| Bateria CIPA: 330 fotos (440 no modo Eco) | média | DPReview, mesma página |

## Os testes caseiros que o app vai propor

Cada teste diz o que preparar, o que fotografar e o que registrar. Os métodos marcados com * não têm fonte e são proposta nossa.

| Teste | Como | Registra |
| --- | --- | --- |
| Stops reais do ND* | Tripé, ISO e abertura fixos, modo A; fotografar a mesma cena sem e com o filtro em cada marca do anel | Diferença de tempo em stops, por marca |
| Cor do ND | Cartão cinza ou parede branca, balanço travado (Daylight), com e sem filtro | Desvio em Kelvin ou mired e o tom (verde, magenta…) |
| "X" do ND variável* | Parede ou céu lisos, na focal mais aberta, girando até o fim | A última marca sem X, por focal |
| Nitidez por abertura* | Muro de tijolos, tripé, da abertura máxima a f/11 | A melhor abertura no centro e no canto |
| Vinheta | Parede branca uniforme, abertura máxima | Escurecimento do canto em stops |
| Velocidade segura na mão* | 10 fotos em cada velocidade (1/15 a 1/250), na focal usada | A velocidade com 8 de 10 fotos nítidas |
| GN do flash* | Distância conhecida, potência 1/1, ISO 100; achar a abertura que expõe o cartão cinza no meio do histograma | GN = distância × f |
| Perda no HSS* | Mesma potência a 1/180 e a 1/1000 | Diferença em stops |
| Consistência do TTL* | 5 fotos iguais em TTL | Variação de exposição em stops |

## O que trazer

1. Um bloco `measurements` no catálogo: quem mediu, quando, câmera, firmware, lente, filtro, focal, abertura, ISO, luz, repetições, valor e unidade.
2. Os testes acima como guias curtos no app. O resultado fica no aparelho e só é compartilhado se a pessoa quiser.
3. A tabela de EV como dado (`exposureRules.sceneEv`), com a fonte, para o motor calcular ND e flash.

## O que não trazer

- Números de laboratório como verdade para todas as unidades: cada exemplar varia.
- Limiar de aprovação apresentado como padrão da indústria.

## Contradições

- **Limite de gravação:** uma página de comparação diz que não há limite de 30 min. A Fujifilm fala em cerca de 20 min a 40 °C. Vale o texto do fabricante.

## O que não foi pesquisado

- Protocolo de laboratório para a transmissão de um ND.
- Medição de respiração de foco.
- Rolling shutter.
- Ruído aceitável por ISO.
- Limiares numéricos usados por revisores.
