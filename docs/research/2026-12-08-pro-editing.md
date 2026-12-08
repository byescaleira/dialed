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
   - halação, que chegou ao Lightroom em novembro de 2026: a ferramenta Glow (Classic 16.0 e Lightroom 10.0) tem o estilo Halation e aceita máscara (alta, conferido).
4. **Luz se esculpe na edição** com dodge & burn: em micro (poros) e macro (formas), por pincel de exposição ou por camada cinza em Luz Suave (média). O Relight por IA do Photoshop entrou em beta em setembro de 2026, com até 3 luzes e 30 créditos generativos por uso (média, conferido).
5. **Ética e exportação:**
   - **Fotojornalismo e concursos** (World Press Photo, Reuters) aceitam só tom, cor, recorte e limpeza; remover ou acrescentar conteúdo é proibido (média-alta).
   - **Redes:** o padrão seguro é sRGB a 1080 px de largura em 4:5 (média). O Instagram aceita HDR com gain map, mas não pelo navegador.

## Achados

### Fluxo e ordem

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| A Adobe diz que os ajustes do Develop podem ser feitos em qualquer ordem, mas é comum seguir de cima para baixo. | média | [Adobe, editar no Develop](https://helpx.adobe.com/lightroom-classic/desktop/help/applying-adjustments-develop-module-basic.html), acesso 2026-12-08 |
| O balanço de branco vem cedo porque muda todas as cores e a exposição percebida; a exposição vem logo depois, para dar um ponto de partida equilibrado. | média-baixa (uma fonte de software) | [Zoner, 5 ajustes primeiro](https://learn.zoner.com/5-adjustments-to-make-first-in-every-photo/), 2026-03-10 |
| Num fluxo RAW linear, balanço de branco e exposição são multiplicativos, e a ordem entre os dois pesa pouco. | baixa | [discuss.pixls.us](https://discuss.pixls.us/t/order-of-wb-and-exposure-adjustments/4904), acesso 2026-12-08 |
| Ordem recomendada em post da comunidade Adobe: limpeza, correções globais, depois locais. Uma revisão propõe Denoise primeiro. | média | [Adobe Community, ordem das edições](https://community.adobe.com/t5/lightroom-classic-discussions/p-recommended-order-of-edits-lr-amp-cr/m-p/14046636), acesso 2026-12-08 |
| A Adobe recomenda aplicar o Denoise antes das máscaras de IA e do Remove. | média | [Adobe, Enhance](https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html), acesso 2026-12-08 |
| Sync Settings e copiar e colar levam ajustes a uma série; Match Total Exposures iguala a exposição pelos metadados. | alta | [Adobe, opções do Develop](https://helpx.adobe.com/lightroom/help/develop-module-options.html), acesso 2026-12-08 |
| No darktable, o demosaico padrão do X-Trans é o Markesteijn 1-pass. O 3-pass é um pouco melhor e mais lento, e o VNG gera mais artefatos. | alta | [Manual do darktable, demosaic](https://docs.darktable.org/usermanual/5.8/en/module-reference/processing-modules/demosaic/), acesso 2026-12-08 |
| Uma página da Adobe cita X-Trans no Raw Details e no Denoise; outra lista "Fujifilm (Non X-Trans)". | média | [Adobe, Enhance no Lightroom](https://helpx.adobe.com/lightroom/desktop/edit-photos/enhance-details.html), acesso 2026-12-08 |
| Com o Raw Details (Lightroom Classic 14.4), não é mais preciso nitidez especial contra os "worms" do X-Trans. Em sensores de 26 MP, como o da X-M5, eles ficam menos visíveis, mas ainda existem e aumentam quanto mais se edita. O autor recomenda ligar o Raw Details em todo arquivo Fuji. | média (conferida) | [Thomas Fitzgerald, X-Trans no Lightroom em 2025](https://blog.thomasfitzgeraldphotography.com/blog/2025/7/the-best-way-to-process-fujifilm-x-trans-files-in-lightroom-in-2025), 2025-07-01 |
| Usuários relatam artefatos em blocos em céus azuis em RAF no Lightroom (2025–2026). | baixa | [Adobe Community, suporte X-Trans](https://community.adobe.com/t5/lightroom-classic-discussions/p-improved-fuji-x-trans-support/m-p/15478821), 2025–2026 |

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
| O Glow do Lightroom Classic 16.0 e do Lightroom 10.0 (2026-11-10) tem cinco estilos: Bloom, Diffusion, Halation, Motion e Streak. Ele vale na foto toda ou por máscara, e só a quantidade muda por máscara. | alta (conferida) | [Newsshooter, Lightroom Classic 16.0](https://www.newsshooter.com/2026/11/10/adobe-releases-lightroom-classic-16-0-and-lightroom-10-0-glow-vectorscope-ai-depth-masks-and-tethering-on-lightroom-desktop/), 2026-11-10 |
| O Lightroom para iOS ganhou o Glow na versão 12.0 (2026-11-03), com dez presets. | alta (conferida) | [Adobe, novidades do Lightroom iOS](https://lightroom.adobe.com/news/ios), 2026-11-03 |
| O Dehancer descreve a halação como brilho vermelho-alaranjado em volta de luzes e bordas de alto contraste, e recomenda usá-la junto com o bloom. | média | [Dehancer, halação](https://www.dehancer.com/learn/article/halation), acesso 2026-12-08 |
| No darktable, a halação sai do módulo Spektrafilm (manual 5.8) ou de bloom com cor e máscara paramétrica. | média | [Manual do darktable, Spektrafilm](https://docs.darktable.org/usermanual/5.8/en/module-reference/processing-modules/spektrafilm/), acesso 2026-12-08 |
| Segundo a Fujifilm, o Classic Chrome é contido, com magenta suprimido e sombras frias. | média | [Fujifilm, Classic Chrome](https://www.fujifilm-x.com/en-gb/stories/film-simulation-classic-chrome/), acesso 2026-12-08 |
| Método publicado para um look Fuji no Lightroom: perfil estilo Fuji primeiro, depois realces e ponto branco mais baixos, sombras e pretos levantados para desbotar, curva, menos saturação conforme o contraste sobe, e grão pequeno e áspero. Não há receita confiável de Classic Chrome ou Classic Neg com valores. | média | [Fstoppers, cor Fuji no Lightroom](https://fstoppers.com/gear/how-get-fuji-color-any-camera-lightroom-profiles-716979), 2025-11-12 |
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
| As notas do Lightroom iOS marcam o Denoise (11.5, 2026-08-03) como só iPad. A máscara de pessoas por IA (12.0) também saiu no iPad. | alta (conferida) | [Adobe, novidades do Lightroom iOS](https://lightroom.adobe.com/news/ios), 2026-11-03 |
| O Capture One no iPad tem camadas, pincel, gradiente e máscara por IA (desde a 2.7). | média | [Capture One, iPad](https://support.captureone.com/hc/en-us/articles/8235665407517), acesso 2026-12-08 |
| O Photomator seleciona céu, sujeito e fundo, e tem máscaras de gradiente e pincel, níveis e curvas. | média | [App Store, Photomator](https://apps.apple.com/gb/app/photomator/id1444636541), acesso 2026-12-08 |
| O Darkroom tem máscaras por IA (sujeito, primeiro plano, fundo, céu, profundidade), máscaras de pele, cabelo e dentes em retratos, gradiente, faixa de cor e de luminância, curvas e RAW. Em 2022, as máscaras pediam o Darkroom+. | média (página de 2022) | [Darkroom, máscaras](https://darkroom.co/masks), 2022-04 |
| O Reference Mode do iPad Pro (M4 de 11" e 13", e 12,9" de 5ª e 6ª geração) mira o branco D65 e desliga os ajustes dinâmicos da tela (True Tone, Night Shift, brilho automático). O brilho máximo fica em 1.000 nits HDR e 100 nits SDR. | alta (conferida) | [Apple, Reference Mode](https://support.apple.com/111792), 2025-09-15 |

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
- **Dica fixa para RAF no Lightroom:** ligar o Raw Details em todo arquivo antes de editar.
- **Halação como passo opcional do look de filme:** o Glow com estilo Halation e máscara, no nível intermediário.
- **Editar no iPad Pro com Reference Mode**, para quem tem o modelo, como nota do nível avançado.

## O que não trazer

- **Tutoriais longos de Photoshop** (separação de frequências, retoque de pele) dentro do app: link para a fonte, não conteúdo próprio.
- **Prometer que o perfil da Adobe é igual à câmera:** a própria Adobe trata como aproximação.
- **Ensinar Denoise no iPhone:** no Lightroom ele é só do iPad.
- **Ensinar HDR com gain map no nível iniciante:** o envio pelo navegador falha e muitos apps mostram errado.

## Contradições

- **Ordem do fluxo:** limpeza primeiro (texto antigo da Adobe) ou Denoise primeiro (recomendação atual do Enhance).
- **Dodge & burn:** Luz Suave contra Sobrepor, e cinza 50% contra Luz Linear. É preferência, sem consenso.
- **Exportar em P3 ou sRGB:** P3 mostra melhor em telas calibradas; sRGB é mais seguro em apps sem gerenciamento de cor.
- **Tamanho no Instagram:** 4:5 na ajuda oficial; 3:4 em blogs.
- **Relight:** uma fonte disse versão principal em novembro de 2026; a conferência achou o beta de setembro e a versão 28.0 sem data confirmada.
- **Ordem entre balanço de branco e exposição:** uma fonte diz balanço primeiro; outra diz que, em RAW linear, a ordem pesa pouco.
- **Darkroom:** em 2022 as máscaras pediam assinatura; resumos da página atual dizem que o plano só é exigido na exportação.

## O que não foi pesquisado

- Uma fonte de referência forte (Cambridge in Colour, livro) para a ordem do fluxo: as páginas abertas deram 403.
- Receita com valores para Classic Chrome ou Classic Neg a partir dos perfis da Adobe. Só há método genérico.
- HSL e preço atual do Darkroom.
- Teste de 2026 do "worm" do X-Trans com o Raw Details.
- Currículos oficiais por nível. Os cursos grátis do Capture One não têm níveis, e a página da Adobe deu 403.
