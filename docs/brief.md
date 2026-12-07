# Brief do Dialed

Uma página com o problema, o público, a promessa, o nome na loja e as alternativas. As pesquisas estão em [research/2026-12-06-x-m5-control-and-market.md](research/2026-12-06-x-m5-control-and-market.md) e [research/2026-12-06-how-to-create-recipes.md](research/2026-12-06-how-to-create-recipes.md), e o método das receitas em [recipe-method.md](recipe-method.md). A rodada de 2026-12-07 sobre fotografia, vídeo, lentes, público, ensino e "depois do clique" está indexada em [research/README.md](research/README.md). As decisões que vierem daqui ficam em `adr/`.

## Problema

"I bought a Fujifilm for the colors, and I still shoot everything on Auto." A pessoa sabe que existem receitas e o modo manual, mas:
- escolher a receita certa para a luz de hoje é adivinhação;
- passar a receita para a câmera é digitar 15 ajustes em menus pequenos;
- abertura, velocidade e ISO continuam um mistério.

## Público

Quem tem uma Fujifilm de 5ª geração e quer as cores dela sem estudar o manual. A primeira câmera é a X-M5, com a lente de kit, e esse é o caso do primeiro usuário. Quem já viaja com a câmera e quer o look certo em cada lugar e cada hora também entra. Fica de fora quem edita tudo em RAW no Lightroom e não usa o JPEG da câmera.

## Posicionamento

"Tell us what you are shooting. Your camera is ready."
- **O look certo para agora.** O app escolhe a receita pela luz e pelo céu da hora, pela cena e pelo gosto da pessoa, e diz o porquê em uma frase.
- **Receitas próprias que se adaptam.** 36 looks autorais, cada um ajustado para 13 condições de luz: 244 receitas validadas, catalogadas por luz, lugar, assunto, clima, humor e cor. No iOS 27, a pessoa também descreve o que quer ou mostra uma foto; a IA escolhe o look e o motor monta a receita, sempre válida.
- **Os quatro bancos de uma vez.** C1–C4 vão para a câmera num toque pelo cabo USB-C, validados antes de enviar: o app recusa DR400 com ISO abaixo de 640, por exemplo.
- **Exposição em três níveis.**
  - Beginner: escolhe a situação.
  - Medium: mexe em quatro controles simples.
  - Pro: todos os ajustes e o manual pelo telefone.

  Em todos os níveis o app respeita o dial físico da câmera e diz isso na tela.
- **Foto e vídeo, com o porquê.** Situações por gênero (rua, retrato, show, céu noturno, vlog, vertical…) com foco, disparo e o obturador seguro para a lente montada, já que a X-M5 não estabiliza o sensor. Looks de vídeo em 25/50p para a Europa. O app ensina no lugar do controle, uma frase por ajuste, sem curso.

Limite honesto: o modo P/A/S/M é do dial físico. O app ajusta os valores dentro do modo e nunca promete mudar o dial.

## Nome na loja

| Idioma | Nome (≤ 30) | Subtítulo (≤ 30) |
| --- | --- | --- |
| en-US | Dialed: Film Recipes & Camera (29) | Set your camera in one tap (26) |

Nome escolhido pelo usuário em 2026-12-06; ainda precisa estar livre no App Store Connect. A marca Fujifilm não entra no nome nem no ícone. Ela só aparece como "works with FUJIFILM X-M5" no texto da loja.

## Concorrentes

| Alternativa | O que faz bem | Onde o Dialed ganha |
| --- | --- | --- |
| Sem app: menus da câmera, blog no navegador | Grátis, total controle | Um toque em vez de 15 ajustes por banco; a escolha pela luz de agora |
| Fuji X Weekly | 400+ receitas, envia uma receita por cabo, grátis com Patron | Escolha pelo clima e pela cena; os 4 bancos de uma vez; exposição para quem começa; catálogo próprio e aberto |
| Film Recipes, Fuji Frame, FilmDesk | Bibliotecas grandes, IA, envio por USB | Recomendação explicada, níveis de uso, validação antes de enviar; IA que nunca gera receita inválida |
| FUJISTYLE | Comunidade, QR, atribuição | Escolha pelo momento; envio que avisa quando falha; "os seus mais usados" sem coletar dados |
| FUJIFILM XApp | Remoto oficial, hora e firmware | Receitas e bancos, guia de exposição |
| Huginn | Envio sem fio | Concorrente técnico mais próximo; o Dialed ganha na escolha pelo momento e na exposição guiada |

## Negócio e plataformas

- **Modelo:** tudo grátis na 1.0, sem paywall (decisão do usuário, 2026-12-06). Isso contraria o padrão freemium e vira ADR na fase 1. O Pro é decidido depois do uso real.
- **Plataformas:**
  - 1.0 em iPhone e iPad, que conectam à câmera.
  - Mac com o mesmo código (o ImageCaptureCore existe no macOS).
  - visionOS só com o catálogo e os guias, sem conexão.
- **Receitas:** o catálogo embutido só tem receitas originais (CC BY 4.0). Receitas de terceiros entram como link, ou como receita que a pessoa digita para uso próprio.
