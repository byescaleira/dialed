---
title: "Editar como profissional: fluxo, máscaras, cor e luz para RAF Fujifilm"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - editing
  - teaching
  - workflow
language: pt-BR
---

# Editar como profissional: fluxo, máscaras, cor e luz para RAF Fujifilm

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pergunta: como editar uma foto com método profissional (máscaras, cor, iluminação, retoque e exportação), mantendo o look da simulação de filme, e como ensinar isso em níveis. As ferramentas estão em [Software de edição](2026-12-08-editing-software-mcp.md).

## Resposta curta

1. **A ordem é do global para o local e depois para a saída.** É consenso de prática, não regra oficial: a Adobe diz que os painéis podem ser usados em qualquer ordem, mas é comum ir de cima para baixo (média). A sequência:
   1. perfil e lente;
   2. ruído (se for usar Denoise);
   3. balanço de branco;
   4. exposição e tons;
   5. cor global;
   6. máscaras locais;
   7. gradação de cor;
   8. nitidez;
   9. recorte;
   10. exportação.
2. **Máscaras:** Lightroom, Capture One e darktable têm os mesmos blocos (alta, documentação oficial):
   - pincel;
   - gradiente linear e radial;
   - intervalo de cor e de luminância;
   - seleção por IA de sujeito, céu, fundo e pessoas;
   - combinação por somar, subtrair e intersectar.

   Os usos clássicos são céu, pele, olhos, vinheta própria e dodge & burn.
3. **Para manter o look Fujifilm**, o ponto de partida é o perfil Camera Matching (Provia, Velvia, Classic Chrome…), não o Adobe Color (média). Esses perfis são aproximações da Adobe, e o look de filme se completa com:
   - grão (tamanho e rugosidade);
   - preto levantado na curva;
   - halação, que o Lightroom não faz nativamente.
4. **Luz se esculpe na edição** com dodge & burn: em micro (poros) e macro (formas), por pincel de exposição ou por camada cinza em Luz Suave (média). O Relight por IA do Photoshop entrou em beta em setembro de 2026, com até 3 luzes e 30 créditos generativos por uso (média, conferido).
5. **Ética e exportação:**
   - **Fotojornalismo e concursos** (World Press Photo, Reuters) aceitam só tom, cor, recorte e limpeza; remover ou acrescentar conteúdo é proibido (média-alta).
   - **Redes:** o padrão seguro é sRGB a 1080 px de largura em 4:5 (média). O Instagram aceita HDR com gain map, mas não pelo navegador.

## Achados

### Fluxo e ordem

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| A Adobe diz que os ajustes do Develop podem ser feitos em qualquer ordem, mas é comum seguir de cima para baixo. | média | [Adobe, editar no Develop](https://helpx.adobe.com/lightroom-classic/desktop/help/applying-adjustments-develop-module-basic.html), acesso 2026-12-08 |
| Ordem recomendada em post da comunidade Adobe: limpeza, correções globais, depois locais. Uma revisão propõe Denoise primeiro. | média | [Adobe Community, ordem das edições](https://community.adobe.com/t5/lightroom-classic-discussions/p-recommended-order-of-edits-lr-amp-cr/m-p/14046636), acesso 2026-12-08 |
| A Adobe recomenda aplicar o Denoise antes das máscaras de IA e do Remove. | média | [Adobe, Enhance](https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html), acesso 2026-12-08 |
| Sync Settings e copiar e colar levam ajustes a uma série; Match Total Exposures iguala a exposição pelos metadados. | alta | [Adobe, opções do Develop](https://helpx.adobe.com/lightroom/help/develop-module-options.html), acesso 2026-12-08 |
| No darktable, o demosaico padrão do X-Trans é o Markesteijn 1-pass. O 3-pass é um pouco melhor e mais lento, e o VNG gera mais artefatos. | alta | [Manual do darktable, demosaic](https://docs.darktable.org/usermanual/5.8/en/module-reference/processing-modules/demosaic/), acesso 2026-12-08 |
| Uma página da Adobe cita X-Trans no Raw Details e no Denoise; outra lista "Fujifilm (Non X-Trans)". | média | [Adobe, Enhance no Lightroom](https://helpx.adobe.com/lightroom/desktop/edit-photos/enhance-details.html), acesso 2026-12-08 |

### Máscaras

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| Máscaras do Lightroom: por IA (Sujeito, Céu, Fundo, Paisagem, Objetos, Pessoas) e manuais (Pincel, Gradiente linear e radial, Intervalo de cor, de luminância e de profundidade). | alta | [Adobe, máscaras](https://helpx.adobe.com/lightroom/desktop/edit-photos/masking.html), acesso 2026-12-08 |
| Em Pessoas dá para separar pele, barba, roupa, cabelo e dentes. A máscara de cor aceita até 5 amostras, e a de profundidade exige foto com dados de profundidade. | alta | [Adobe, máscaras no Classic](https://helpx.adobe.com/vn_en/lightroom-classic/desktop/process-and-develop-photos/masking.html), acesso 2026-12-08 |
| No darktable, as máscaras desenhadas se combinam por união, interseção, diferença e exclusão. As paramétricas se somam às desenhadas, com polaridade por máscara. | alta | [Manual do darktable, máscaras](https://docs.darktable.org/usermanual/5.8/en/darkroom/masking-and-blending/masks/), acesso 2026-12-08 |
| O Capture One tem máscaras de IA (Sujeito, Fundo, Pessoas), AI Select e AI Eraser. A combinação com Add, Subtract e Intersect veio na 16.7; Luma Range e gradientes também são máscaras. | média | [Capture One, suporte](https://support.captureone.com/hc/en-us/articles/360002601658), acesso 2026-12-08 |
| O darktable 5.6 tem máscara por IA opcional (SAM2.1 ou SegNext). | alta | [darktable 5.6.0](https://www.darktable.org/2026/06/darktable-5.6.0-released/), 2026-06-21 |

### Cor e look de filme

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O vetorscópio do Lightroom tem uma linha de tom de pele que serve de guia, não de alvo obrigatório. | alta | [Adobe, vetorscópio](https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/analyze-color-tones-using-vectorscope.html) e [PetaPixel](https://petapixel.com/2026/11/15/how-to-use-vectorscope-in-lightroom/), 2026-11-15 |
| A ferramenta Skin Tone do Capture One parte de uma pele de referência e usa Uniformity para aproximar matiz, saturação e luminosidade. | média | [Capture One, Skin Tone](https://support.captureone.com/hc/en-us/articles/360002596077), acesso 2026-12-08 |
| O soft proof da Adobe é documentado para impressão, não para a web. | média | [Adobe, FAQ de cor](https://helpx.adobe.com/lightroom-classic/kb/color-faq.html), acesso 2026-12-08 |
| Grão maior imita filme de ISO alto e deve ser julgado a 100%. Subir o ponto inferior da curva levanta os pretos. | média | [PetaPixel, grão de filme](https://petapixel.com/2025/09/19/how-to-emulate-film-grain-in-your-digital-photos/), 2025-09-19 |
| O Lightroom não faz halação nativamente; há um pedido de recurso aberto. | média | [Adobe Community, halação](https://community.adobe.com/t5/idea-lightroom-classic/p:-polychromatic-film-grain-and-halation/idi-p/12433537), acesso 2026-12-08 |
| Segundo a Fujifilm, o Classic Chrome é contido, com magenta suprimido e sombras frias. | média | [Fujifilm, Classic Chrome](https://www.fujifilm-x.com/en-gb/stories/film-simulation-classic-chrome/), acesso 2026-12-08 |
| Os perfis Camera Matching são aproximações da Adobe, e a importação costuma cair em Adobe Color. | média-baixa | [Photography Life, cores Fuji no Lightroom](https://photographylife.com/how-to-get-accurate-fuji-colors-in-lightroom/amp), acesso 2026-12-08 |

### Luz, retoque e ética

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O dodge & burn com camada 50% cinza em Luz Suave fica invisível até pintar, e é mais suave que Sobrepor. | média | [Digital Photography School](https://digital-photography-school.com/how-to-enhance-portraits-using-gray-layers-to-dodge-and-burn-in-photoshop), acesso 2026-12-08 |
| Micro e macro D&B ficam em camadas separadas: pincel pequeno a 300% para poros, pincel grande para as formas. | média | [Tutkit, D&B](https://www.tutkit.com/en/text-tutorials/27563-skin-retouching-photoshop-dodge-burn-step-by-step), acesso 2026-12-08 |
| O método do cinza 50% é contestado; há quem use camada vazia em Luz Linear. | média | [Fstoppers, 50% cinza](https://fstoppers.com/education/why-do-we-fill-50-percent-grey-when-dodging-and-burning-photoshop-are-we-doing-483760), acesso 2026-12-08 |
| A separação de frequências põe a textura numa camada e a cor e o tom em outra. Desfoque baixo demais deixa textura na camada de cor. | média | [Phlearn, separação de frequências](https://phlearn.com/tutorial/the-amazing-power-of-frequency-separation-retouching-in-photoshop/), acesso 2026-12-08 |
| O Relight do Photoshop entrou em beta em 2026-09-28, com até 3 luzes e 30 créditos generativos por uso. Depois chegou à versão 28.0. | média (conferida) | [Adobe Community, Relight no beta](https://community.adobe.com/announcements-698/relight-is-now-available-in-photoshop-beta-1644153), 2026-09-28 |
| O Harmonize (composição com ajuste de cor, luz e sombra) saiu no Adobe MAX 2025. | média | [Adobe News, MAX 2025](https://news.adobe.com/news/2025/10/adobe-max-2025-creative-cloud), 2025-10 |
| A World Press Photo proíbe acrescentar, mover, inverter, distorcer ou remover elementos, e proíbe imagens geradas por IA. Ajustes de tom, cor e denoise são aceitos. | média-alta | [World Press Photo, manipulação](https://www.worldpressphoto.org/contest/verification-process/what-counts-as-manipulation), acesso 2026-12-08 |
| A Reuters aceita só recorte, redimensionamento e equilíbrio de tom e cor. | média | [Reuters Handbook](https://accountablejournalism.org/ethics-codes/standards-and-values), acesso 2026-12-08 |

### Edição no iPhone e no iPad

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O Denoise do Lightroom no iPad exige iPad Pro ou Air com chip M e 8 GB de RAM. A página não fala de iPhone. | alta | [Adobe, Denoise no iPad](https://helpx.adobe.com/lightroom/mobile/adjust-light-and-color/reduce-noise-in-photos-on-ipad-using-denoise.html), 2026-08-04 |
| O Capture One no iPad tem camadas, pincel, gradiente e máscara por IA (desde a 2.7). | média | [Capture One, iPad](https://support.captureone.com/hc/en-us/articles/8235665407517), acesso 2026-12-08 |
| O Photomator seleciona céu, sujeito e fundo, e tem máscaras de gradiente e pincel, níveis e curvas. | média | [App Store, Photomator](https://apps.apple.com/gb/app/photomator/id1444636541), acesso 2026-12-08 |

### Exportação

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O Instagram publica até 1080 px de largura, em proporções de 1,91:1 a 4:5, e recorta o que sair disso. | média | [Instagram, ajuda](https://help.instagram.com/1631821640426723), acesso 2026-12-08 |
| Blogs dizem que o 3:4 (1080×1440) é aceito; a ajuda oficial não lista. | baixa | [HeyOrca, specs 2026](https://heyorca.com/blog/instagram-media-specs-best-practices-2026), 2026 |
| O Instagram aceita Ultra HDR (JPEG com gain map) desde 2024, mas o envio pelo navegador perde o HDR. | média | [Android Developers Blog](https://android-developers.googleblog.com/2024/08/instagrams-early-adoption-of-ultra-hdr-transforms-user-experience.html) e [Greg Benz](https://gregbenzphotography.com/hdr-photos/instagram-now-supports-hdr-photos), 2024-08 |
| A nitidez de saída tem a opção Screen, em Low, Standard ou High; as recomendações variam. | média | [SLR Lounge, exportar para web](https://www.slrlounge.com/best-lightroom-export-settings-for-web/), acesso 2026-12-08 |

## O fluxo em uma página (síntese para o app)

| Passo | Iniciante | Intermediário | Avançado |
| --- | --- | --- | --- |
| 1. Escolher e descartar | Sim | Sim | Sim, com marcação |
| 2. Perfil da simulação (Camera Matching) e correção de lente | Sim | Sim | Sim |
| 3. Denoise e Raw Details (ISO alto) | Pula | Quando precisar | Sim, antes das máscaras |
| 4. Balanço de branco | Sim | Sim | Sim, com referência neutra |
| 5. Exposição, realces, sombras, brancos, pretos | Sim | Sim | Sim |
| 6. Curva (contraste, preto levantado) | Pula | Sim | Sim |
| 7. Cor global (HSL, calibração) | Pula | Sim | Sim |
| 8. Máscaras por IA (céu, sujeito) | Uma, guiada | Sim | Sim, combinadas |
| 9. Dodge & burn | Pula | Macro | Micro e macro |
| 10. Gradação de cor e grão | Pula | Sim | Sim, consistente na série |
| 11. Retoque (remover, pele) | Remover simples | Sim | Separação de frequências |
| 12. Recorte e endireitar | Sim | Sim | Sim |
| 13. Exportar (sRGB, 1080 px, 4:5) | Sim, pronto | Sim | HDR com gain map quando fizer sentido |

A divisão em níveis é síntese própria a partir da ordem dos cursos e da documentação. Não há currículo oficial que a fixe.

## O que trazer

- **Guias de edição por nível**, curtos, com o passo a passo da tabela acima. Para cada receita, uma nota "como editar mantendo este look":
  - perfil de partida;
  - o que não mexer (cor e curva da simulação);
  - o que ajustar (exposição, balanço de branco, máscaras).
- **"Antes de editar, acerte na câmera"**: o app aponta que balanço de branco, DR e realces e sombras da receita poupam passos 4 a 7. Esse é o diferencial de um app de câmera.
- **Cartões de ética** nas situações de rua e documental: o que é aceitável editar para concursos e imprensa.
- **Exportação pronta para redes** nos guias de [Da X-M5 ao iPhone](2026-12-08-after-the-shot-iphone.md): sRGB, 1080 px de largura, 4:5.

## O que não trazer

- **Tutoriais longos de Photoshop** (separação de frequências, retoque de pele) dentro do app: link para a fonte, não conteúdo próprio.
- **Prometer que o perfil da Adobe é igual à câmera:** a própria Adobe trata como aproximação.
- **Ensinar HDR com gain map no nível iniciante:** o envio pelo navegador falha e muitos apps mostram errado.

## Contradições

- **Ordem do fluxo:** limpeza primeiro (texto antigo da Adobe) ou Denoise primeiro (recomendação atual do Enhance).
- **Dodge & burn:** Luz Suave contra Sobrepor, e cinza 50% contra Luz Linear. É preferência, sem consenso.
- **Exportar em P3 ou sRGB:** P3 mostra melhor em telas calibradas; sRGB é mais seguro em apps sem gerenciamento de cor.
- **Tamanho no Instagram:** 4:5 na ajuda oficial; 3:4 em blogs.
- **Relight:** uma fonte disse versão principal em novembro de 2026; a conferência achou o beta de setembro e a versão 28.0 sem data confirmada.

## O que não foi pesquisado

- Uma fonte primária que explique por que balanço de branco e exposição vêm antes da cor.
- Receita testada para chegar ao Classic Chrome ou ao Classic Neg a partir do Adobe Color.
- Máscaras e curvas do Darkroom; Denoise e máscaras de IA do Lightroom no iPhone.
- O artefato "minhoca" do X-Trans no Lightroom atual, que pede teste com RAF real.
- Currículos oficiais da Adobe e da Capture One por nível.
- Limites de calibração e de tela no iPad.
