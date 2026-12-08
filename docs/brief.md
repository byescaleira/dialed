# Brief do Dialed

Uma página com o problema, o público, a promessa, o nome na loja e as alternativas. O método das receitas está em [recipe-method.md](recipe-method.md) e o do equipamento em [gear-method.md](gear-method.md). As pesquisas ficam em [research/README.md](research/README.md):
- **2026-12-06:** controle da câmera, mercado e criação de receitas.
- **2026-12-07:** foto, vídeo, lentes, público, ensino e "depois do clique".
- **2026-12-08:** equipamento, protocolo, outras Fujis, comunidades, loja e garantia, conexão, integrações, software de edição e edição profissional.

As decisões que vierem daqui ficam em `adr/`.

## Problema

"I bought a Fujifilm for the colors, and I still shoot everything on Auto." A pessoa sabe que existem receitas e o modo manual, mas:
- escolher a receita certa para a luz de hoje é adivinhação;
- passar a receita para a câmera é digitar 15 ajustes em menus pequenos;
- abertura, velocidade e ISO continuam um mistério, e a lente, o filtro e o flash que ela tem mudam a conta;
- ligar a câmera ao celular é a queixa nº 1 em todas as lojas: pareamento, quedas e transferência lenta ([comunidades](research/2026-12-08-fuji-audience-communities.md)).

## Público

**Público principal:** quem tem uma Fujifilm de 5ª geração e quer as cores dela sem estudar o manual. A primeira câmera é a X-M5, com a lente de kit, e esse é o caso do primeiro usuário. Quem já viaja com a câmera e quer o look certo em cada lugar e cada hora também entra.

**Público secundário:** quem edita no Lightroom ou no Capture One. Esse grupo recebe uma ponte: o preset aproximado da receita e o guia de como editar mantendo o look. O app não vira editor.

## Posicionamento

"Tell us what you are shooting. Your camera is ready."

A diferença do Dialed é a decisão, não o envio. Gravar receitas na câmera já não é novidade: pelo menos três apps fazem isso por cabo, e dois anunciam por Bluetooth. Nenhum diz que receita e que exposição usar nesta situação, com esta lente e este filtro, e por quê.

- **O look certo para agora.** O app escolhe a receita pela luz e pelo céu da hora, pela cena e pelo gosto da pessoa, e diz o porquê em uma frase.
- **Receitas próprias que se adaptam.** 36 looks autorais, cada um ajustado para 13 condições de luz: 244 receitas validadas, catalogadas por luz, lugar, assunto, clima, humor e cor. No iOS 27, a pessoa também descreve o que quer ou mostra uma foto; a IA escolhe o look e o motor monta a receita, sempre válida.
- **O equipamento que a pessoa tem entra na conta.** A lente define o obturador seguro sem IBIS e o foco mínimo. O filtro define o ND que falta e se ele encaixa na rosca. O flash define o alcance e quando precisa de HSS. Tudo sai do catálogo, com fonte, ou da medição que a própria pessoa faz.
- **Os quatro bancos de uma vez.** C1–C4 vão para a câmera num toque pelo cabo USB-C, validados antes de enviar: o app recusa DR400 com ISO abaixo de 640, por exemplo. Antes de gravar, ele salva um ponto de restauração; depois, confere relendo cada ajuste.
- **Uma conexão que explica.** O app aponta o modo USB errado, o cabo ou o iPhone Lightning, e o firmware ainda não testado, e diz o que fazer. A página de compatibilidade é por firmware.
- **Exposição em três níveis.**
  - Beginner: escolhe a situação.
  - Medium: mexe em quatro controles simples.
  - Pro: todos os ajustes da receita e da exposição, com o porquê de cada um.

  Em todos os níveis o app respeita o dial físico da câmera e diz isso na tela.
- **Foto e vídeo, com o porquê.** Situações por gênero (rua, retrato, show, céu noturno, neve, produto, vlog, vertical…) com foco, disparo e o obturador seguro para a lente montada. Os vídeos vêm em 25/50p para a Europa, com aviso de bateria e calor. O app ensina no lugar do controle, uma frase por ajuste, sem curso.
- **Da câmera ao editor e às redes.** A receita compartilha como arquivo, link, QR ou cartão com a foto, e é lida de volta a partir do JPEG ou do RAF original. Também vira preset aproximado para o Lightroom. Os guias cobrem importar por cabo, RAW no iPhone, F-Log2 e editar por nível sem perder o look.

Limite honesto: o modo P/A/S/M é do dial físico. O app ajusta os valores dentro do modo e nunca promete mudar o dial.

## Nome na loja

| Idioma | Nome (≤ 30) | Subtítulo (≤ 30) |
| --- | --- | --- |
| en-US | Dialed: Film Recipes & Camera (29) | Set your camera in one tap (26) |

O nome foi escolhido pelo usuário em 2026-12-06 e ainda precisa estar livre no App Store Connect.
- **Marca Fujifilm:** não entra no nome, no ícone nem nas palavras-chave. Aparece só de forma nominativa no texto da loja ("works with FUJIFILM X-M5"), com a linha de atribuição: marcas da FUJIFILM Corporation, app não afiliado.
- **Simulações:** os nomes (Velvia, Provia, Classic Neg…) são marcas registradas e aparecem só como referência ao ajuste da câmera ([loja, marca e garantia](research/2026-12-08-store-brand-warranty.md)).

## Concorrentes

| Alternativa | O que faz bem | Onde o Dialed ganha |
| --- | --- | --- |
| Sem app: menus da câmera, blog no navegador | Grátis, controle total | Um toque em vez de 15 ajustes por banco; a escolha pela luz de agora |
| Fuji X Weekly | 400+ receitas; envia receita por USB-C (X-M5 desde 2026-08); grátis, Patron por US$ 19,99/ano | Escolha pelo clima, pela cena e pelo equipamento; os 4 bancos de uma vez; exposição para quem começa; catálogo próprio e aberto |
| Fuji Recipes | Lê e grava receitas por Bluetooth (lista a X-M5) e por USB-C; de US$ 8,99/mês a US$ 89,99 vitalício | Grátis; recomendação explicada; validação antes de enviar |
| Huginn | Envio por Bluetooth para C1–C7 (beta) | Concorrente técnico mais próximo; o Dialed ganha na escolha pelo momento e na exposição guiada |
| FUJISTYLE, Simulated Film, FxjiMate | Comunidade ou QR, cartões e molduras, importar do JPG | Escolha pelo momento; envio que avisa quando falha; "os seus mais usados" sem coletar dados |
| Film Recipes, Fuji Frame, FilmDesk | Bibliotecas grandes, IA, envio por USB | Recomendação explicada, níveis de uso, IA que nunca gera receita inválida |
| FUJIFILM XApp | Oficial: transferência, remoto, backup, local e firmware | Receitas, bancos, exposição e equipamento; o Dialed guia o XApp em vez de repeti-lo |
| Shutter+ | Remoto completo da X-M5, intervalômetro, Apple Watch; US$ 29,99/ano | Não compete: o Dialed prepara a câmera, e o remoto fica com quem já faz bem |

## Negócio e plataformas

- **Modelo:** tudo grátis na 1.0, sem paywall (decisão do usuário, 2026-12-06). Isso contraria o padrão freemium e vira ADR na fase 1. Os concorrentes cobram de US$ 14,99/ano a US$ 89,99, e a assinatura cara é queixa repetida. O Pro é decidido depois do uso real.
- **Sem comunidade na 1.0.** Feed e perfis públicos exigem moderação pela regra 1.2 da App Store. Compartilhar é por arquivo, link, QR e cartão.
- **Garantia:** a Fujifilm diz que software não licenciado pode anular a garantia. O app mostra o aviso antes da primeira gravação e guarda a confirmação no aparelho.
- **Plataformas:**
  - 1.0 em iPhone e iPad, que conectam à câmera.
  - Mac com o mesmo código (o ImageCaptureCore existe no macOS).
  - visionOS só com o catálogo e os guias, sem conexão.
- **Sistema Apple:** Atalhos e Siri por App Intents, um Controle na Central de Controle, um widget "luz agora", e as receitas e kits da pessoa no iCloud dela. A Apple não oferece MCP no iOS; os App Intents são o caminho para agentes.
- **Receitas:**
  - o catálogo embutido só tem receitas originais (CC BY 4.0);
  - receitas de terceiros entram como link, ou como receita que a pessoa digita ou importa da própria foto, para uso próprio;
  - nada de converter receita de terceiros em preset nem hospedar as LUTs da Fujifilm.
- **Código:** nenhuma biblioteca GPL ou LGPL dentro do app (libgphoto2, LibRaw, darktable). O libfuji (MIT) serve de referência de protocolo, com crédito.
