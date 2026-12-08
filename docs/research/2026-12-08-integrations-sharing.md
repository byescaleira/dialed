---
title: "Integrações, compartilhamento e experiências: o que os apps de foto fazem e o que vale aqui"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - app
  - workflow
  - audience
language: pt-BR
---

# Integrações, compartilhamento e experiências: o que os apps de foto fazem e o que vale aqui

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

Pergunta: que integrações com o sistema Apple, que formas de compartilhar e que experiências os apps de foto e de receitas oferecem em 2025–2026, e quais servem para um app grátis que configura a câmera e ensina.

## Resposta curta

1. **Compartilhar receita hoje é QR code, link, cartão em imagem e importar do próprio JPEG** (alta, páginas da App Store). Não existe formato aberto de receita: há JSON próprio de cada app, o arquivo FP1 em XML da Fujifilm e repositórios comunitários (média).
2. **O conjunto Apple com melhor custo** é este (alta, documentação da Apple):
   - `ShareLink` com `Transferable` e um tipo de arquivo próprio;
   - Universal Link e QR;
   - App Intents para Atalhos;
   - Controles do iOS 18+;
   - widgets.

   App Clip só como extra: aberto por QR, fica limitado a 15 MB.
3. **Comunidade com feed dispara a regra 1.2 da App Store** (alta). Ela exige filtro, denúncia, bloqueio e contato publicado. Isso é custo fixo de moderação, que não cabe num app grátis sem servidor.
4. **Para redes, o formato que os apps de receita usam é o cartão** com a receita sobreposta à foto ou numa moldura (alta). O compartilhamento direto para Stories do Instagram segue documentado e exige um App ID da Meta (alta). O TikTok tem Share Kit atualizado em agosto de 2026 (média).
5. **Não há dado público de retenção** de desafios, foto do dia ou gamificação em apps de foto. O PhotoPills é a referência de planejamento de luz, com curva de aprendizado alta. Qualquer experiência desse tipo é aposta e precisa ser medida sem coletar dados pessoais.

## Achados

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| O Simulated Film compartilha receita por QR (lido pela câmera ou da galeria) e importa receita de JPG Fujifilm em beta, avisando que nem tudo importa. Também sincroniza pelo iCloud e exporta e importa JSON. | alta | [App Store, Simulated Film](https://apps.apple.com/us/app/-/id6755539247), acesso 2026-12-08 |
| O FxjiMate gera e lê QR de receita e importa de fotos originais. Fotos recomprimidas por apps de mensagem perdem os metadados. | média | [App Store, FxjiMate](https://apps.apple.com/us/app/id6469689080), acesso 2026-12-08 |
| O FUJISTYLE tem comunidade de receitas, QR, cartões com tags e atribuição de autor, e mais de 60 molduras no plano pago. É classificado 18+ por conteúdo gerado pelo usuário. A listagem não cita denúncia nem bloqueio. | alta | [App Store, FUJISTYLE](https://apps.apple.com/app/id6504739559), acesso 2026-12-08 |
| O Fuji X Weekly compartilha por backup em .zip, sem feed público. | média | [Fuji X Weekly, app](https://fujixweekly.com/app/), acesso 2026-12-08 |
| Não há formato aberto de receita: existem o open-fuji-recipes, um parser que lê as maker notes e devolve JSON, e o FP1 em XML da Fujifilm. | média | [GitHub, open-fuji-recipes-profiles](https://github.com/hijae/open-fuji-recipes-profiles), acesso 2026-12-08 |
| O `Transferable` aceita representação Codable com tipo de arquivo próprio e texto como alternativa. `ShareLink` e `PasteButton` usam esse protocolo. | alta | [Apple, representações de transferência](https://developer.apple.com/documentation/coretransferable/choosing-a-transfer-representation-for-a-model-type), acesso 2026-12-08 |
| Limite do App Clip: 100 MB no iOS 17+ só com invocação digital. Por QR, NFC ou App Clip Code, 15 MB (iOS 16+). | alta | [Apple, tamanhos máximos de build](https://developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes), acesso 2026-12-08 |
| A regra 1.2 exige filtro de conteúdo impróprio, denúncia com resposta rápida, bloqueio de usuários abusivos e contato publicado. | alta | [Apple, diretrizes da App Store](https://developer.apple.com/app-store/review/guidelines/), acesso 2026-12-08 |
| Revisores citam 24 h para agir sobre denúncias, prazo que não está no texto público. | baixa | [Fórum Apple](https://developer.apple.com/forums/thread/807358), acesso 2026-12-08 |
| Os Controles (`ControlWidget`, iOS 18+) aparecem na Central de Controle, na tela de bloqueio e no botão de Ação. São feitos com WidgetKit e App Intents. | alta | [Apple, ControlWidget](https://developer.apple.com/documentation/swiftui/controlwidget), acesso 2026-12-08 |
| O LockedCameraCapture (iOS 18+) é só para apps com câmera própria abrirem da tela de bloqueio ou do botão Controle da Câmera. | média | [Apple, LockedCameraCapture](https://developer.apple.com/documentation/lockedcameracapture), acesso 2026-12-08 |
| O Foundation Models roda no aparelho, sem custo de inferência e offline, com saída estruturada por `@Generable`. Exige aparelho com Apple Intelligence. | média | [Apple Newsroom, Foundation Models](https://www.apple.com/newsroom/2025/09/apples-foundation-models-framework-unlocks-new-intelligent-app-experiences/), 2025-09 |
| O WeatherKit dá até 500 mil chamadas por mês por conta de desenvolvedor. | alta | [Apple, WeatherKit](https://developer.apple.com/weatherkit/get-started/), acesso 2026-12-08 |
| A Apple não documenta a leitura das maker notes Fujifilm pelo ImageIO ou PhotoKit. Terceiros leem os bytes direto. | baixa | [Fórum Apple](https://developer.apple.com/forums/thread/726917), acesso 2026-12-08 |
| O compartilhamento para Stories do Instagram usa `instagram-stories://share` com o conteúdo no pasteboard e um App ID da Meta (obrigatório desde jan/2023). O fundo mínimo é 720×1280. | alta | [Meta, Sharing to Stories](https://developers.facebook.com/docs/instagram-platform/sharing-to-stories), acesso 2026-12-08 |
| O TikTok Share Kit para iOS aceita foto e vídeo e foi atualizado em 2026-08-04. | média | [TikTok, Share Kit iOS](https://developers.tiktok.com/docs/en/share-kit-ios-quickstart-v2), 2026-08-04 |
| O PhotoPills planeja Sol, Lua e Via Láctea em mapa e em realidade aumentada, com planos compartilháveis e widgets. As resenhas apontam curva de aprendizado alta. Não há dado de retenção. | média | [ExpertPhotography, PhotoPills](https://expertphotography.com/photopills-review), 2024-10 |
| O Glass é feed sem anúncio, sem algoritmo e sem contagem pública de curtidas, por assinatura. | média | [App Store, Glass](https://apps.apple.com/us/app/id1528446339), acesso 2026-12-08 |

## Referências do mercado

| App | Compartilhar | Comunidade | Preço |
| --- | --- | --- | --- |
| Fuji X Weekly | Backup .zip | Não (site e blog) | US$ 19,99/ano |
| FUJISTYLE | QR, cartões, molduras | Sim, no app | US$ 3,99/mês a US$ 14,99/ano |
| Simulated Film | QR, JSON, importar do JPG | Não | US$ 4,99 único |
| FxjiMate | QR, importar do JPG | Não | n/d |

## O que trazer

1. **Receita como arquivo próprio** (`.dialed` ou JSON com tipo de arquivo declarado), compartilhada por `ShareLink` e AirDrop, com texto como alternativa. Também por Universal Link curto e QR. Importar por QR lido da câmera ou da galeria.
2. **Importar receita do JPEG original** lendo as maker notes (tags do ExifTool; ver [software de edição](2026-12-08-editing-software-mcp.md)). O app avisa quando a foto veio recomprimida e perdeu os dados.
3. **Cartão de receita** em 4:5 e 9:16, com a foto do usuário e os ajustes, gerado no aparelho. Autor e link quando a receita é de terceiros.
4. **App Intents desde o começo:**
   - "Aplicar receita X no banco C1";
   - "Qual receita para esta luz?";
   - "Abrir checklist de saída".

   Os mesmos intents alimentam Atalhos, Siri, Spotlight e um Controle na Central de Controle.
5. **Widget de "luz agora"** com WeatherKit e o horário do sol, sugerindo a receita e o banco. Planejar a saída sem virar PhotoPills.
6. **Receitas no iCloud** (CloudKit privado). Resolve a queixa de receitas perdidas ao trocar de iPhone, sem servidor próprio.

## O que não trazer

- **Feed, comentários ou perfil público na 1.0:** a regra 1.2 pede moderação contínua.
- **App Clip:** o QR já abre o app ou a página; o App Clip só vale se a instalação for o gargalo.
- **SDK da Meta ou do TikTok na 1.0:** o cartão pela folha de compartilhar do iOS chega às mesmas redes sem SDK, sem App ID e sem coleta de dados.
- **LockedCameraCapture:** o app não tem câmera própria.
- **Gamificação com sequência diária:** não há dado de que retenha em app de foto, e ela pune quem fotografa só no fim de semana.

## Contradições

- O limite do App Clip apareceu como 50 MB no WWDC23 e é 100 MB na documentação atual. Vale a documentação; por QR continua 15 MB.
- O FUJISTYLE tem comunidade, mas a listagem não mostra denúncia nem bloqueio. Não dá para saber se falta no app ou só na página.
- Ler a receita do JPEG parece trivial, mas dois apps chamam o recurso de beta, e um deles avisa que nem tudo importa.

## O que não foi pesquisado

- Como o Fuji Recipes, o RecipeBook e o Film Recipes compartilham: vistos só em resultados de busca.
- Atalhos e intents do Halide, do Kino e do Blackmagic Camera; Apple Watch como remoto; SharePlay; Live Activities para sessão de foto.
- Compartilhamento para Threads, Pinterest, Flickr e VSCO.
- Custo real de moderação nos apps que têm comunidade.
- Se o PhotoKit entrega as maker notes no iOS atual: precisa de teste com um arquivo real.
