# Roadmap do Dialed 1.0

Tamanho L. Cada fase é uma mudança M, com análise e REASONS Canvas aprovados antes do código, e termina num PR para a `development`. Estado de cada fase: rascunho → aprovado → em andamento → entregue.

A fase 1 é um portão de hardware: tudo o que vem depois depende do que a X-M5 aceita de verdade.

| Fase | Entrega | Pronto quando | Estado |
| --- | --- | --- | --- |
| 1 | **Prova na câmera e fundação.** `bin/new-app Dialed`, `CatalogKit` (decodifica o catálogo v2 e `generated/recipes.json`, aplica as `constraints` e as `macros`, porta o validador e o motor look × condição para Swift com testes contra os 232 resultados do script) e `CameraLink` (USB por ImageCaptureCore e Wi-Fi por PTP/IP, sem interface). | Na X-M5 real: o app lê e grava um banco por USB e confere a leitura de volta; o Wi-Fi conecta e muda a abertura com o dial em A e em M; fotos com valores conhecidos confirmam os tags do EXIF (WB fine tune, as duas NR) e as faixas sem confirmação; um banco gravado como vídeo ("Custom Mode Setting") funciona no modo vídeo; o padrão do "Auto Update Custom Setting" e o que FS1–FS3 fazem com C1–C4 ficam anotados. Resultado registrado em ADR, com os códigos PTP marcados `verified` no catálogo. | rascunho |
| 2 | **Biblioteca e receita.** As 244 receitas com busca e filtros por faceta (luz, lugar, assunto, clima, humor, cor, P&B), coleções editoriais, "os seus mais usados" contado só no aparelho, detalhe com o look de origem e a adaptação à luz, alertas das `constraints`, troca de nível (Beginner/Medium/Pro) nos Ajustes. | Todos os parâmetros do nível Pro editáveis; o nível Beginner mostra só a receita e o porquê; filtrar "noite + cidade" devolve só receitas limpas e válidas. | rascunho |
| 3 | **Enviar para a câmera.** Guia de conexão (modo USB RAW CONV./BACKUP RESTORE), backup do banco antes de gravar, envio de uma receita para C1–C4, leitura de volta. | Envio confirmado na X-M5 nos 4 bancos; backup restaurável; erro claro sem cabo ou no modo errado. | rascunho |
| 4 | **O momento e o pedido.** Clima hora a hora (Open-Meteo, sem conta), fase do sol, `lightResolver` e pontuação por facetas: as 3 melhores receitas com o motivo. No iOS 27 com Apple Intelligence, "descreva o que você quer" e "use esta foto" pelo Foundation Models, que devolve facetas e intenções; quem monta a receita é o motor (ver `recipe-method.md` §4). É a tela inicial do Beginner. | O caso "Montjuïc nublado às 13h, paisagem" devolve um look de céu cinza em 1º, e o "noite na cidade" devolve uma receita limpa; o pedido por texto nunca gera receita inválida (testes com respostas fixas do modelo); sem Apple Intelligence, a busca por facetas cobre o mesmo pedido. | rascunho |
| 5 | **Kits, editor e importação.** Os 4 controles do Medium (`macros`), montar e enviar um kit C1–C4 de uma vez, receitas próprias, digitar uma receita de um blog para uso próprio, ler a receita de uma foto Fujifilm (EXIF), converter X-Trans IV → V, compartilhar por link e QR com atribuição. | Kit "Travel four" enviado num toque; receita própria salva no iCloud da pessoa; uma foto da X-M5 vira a mesma receita com que foi feita; um link aberto em outro iPhone valida e mostra a receita igual. | rascunho |
| 6 | **Controle remoto (nível Pro).** Wi-Fi com live view, abertura, velocidade, compensação, ISO e disparo; o modo do dial aparece como leitura. | Na X-M5: em M, os três valores mudam pelo telefone e a foto sai com eles; em A, o app explica por que a velocidade é automática. | rascunho |
| 7 | **Situações, vídeo e aprender.** Cerca de 40 situações de foto por gênero e 15 de vídeo, cada uma com AF, disparo, medição, obturador mínimo pela lente e até 3 erros comuns; looks de vídeo (simulação + ajustes de vídeo) e região 50/60 Hz; perfis das ~15 lentes mais usadas; aba Aprender com cartões por nível e gênero, dicas TipKit no lugar do controle e simulador de exposição; guias de "depois do clique" (XApp e o 3 MP, RAW, LUT oficial, formatos das redes). Pesquisa na rodada de 2026-12-07 (`research/README.md`). | "Noite na cidade" com o XC15-45 e com uma prime sem OIS sugere obturadores mínimos diferentes; em Barcelona as situações de vídeo saem em 25/50p e 1/50; uma situação sem fonte aparece marcada como "a testar". | rascunho |
| 8 | **Acabamento e lançamento.** Onboarding curto e opcional, Ajustes, 10 idiomas, site, textos e capturas da loja, privacidade "Dados não coletados", aviso de garantia e de "não oficial". Sem paywall na 1.0. | Textos traduzidos; build no TestFlight; publicação só com o ok do usuário. | rascunho |

## Depois da 1.0

- **Modelo próprio de "receita a partir de qualquer foto"**, treinado com RAWs renderizados pela própria câmera com as receitas do catálogo (`recipe-method.md` §8). Antes, um experimento mede se o lote por USB aguenta o volume.
- **Comunidade opcional** com "populares" de verdade, só com consentimento e o rótulo de privacidade atualizado.

## Grátis × Pro

Tudo grátis na 1.0, sem paywall (decisão do usuário, 2026-12-06; ADR na fase 1). Candidatos a Pro depois do uso real: kits num toque, remoto com live view e plano de viagem por cidade e hora.

## Riscos

1. **A X-M5 recusa a escrita ou o remoto.** Se a fase 1 falhar no USB, o app vira guia, com a receita mostrada passo a passo para digitar na câmera. Se falhar no Wi-Fi, a fase 6 sai do 1.0.
2. **Garantia e App Store.** O app mostra o aviso de "não oficial" antes do primeiro envio. Há precedente na loja (Fuji X Weekly), mas a aprovação pode mudar.
3. **Faixas sem confirmação no manual:** WB shift ±9, Monochromatic ±18, limites do ISO AUTO e do obturador. Confirmar na câmera na fase 1.
4. **Foundation Models.** Só funciona com Apple Intelligence ligada, e a qualidade com foto de referência não foi medida por ninguém. A busca por facetas é o caminho padrão, e a IA entra só se superar o motor nas cenas de teste.
5. **Bancos de vídeo.** O manual confirma que cada banco C1–C4 vale para foto ou vídeo ("Custom Mode Setting"). Falta saber se o envio por USB grava esse campo; se não gravar, o app explica o passo na câmera.
6. **Volume de conteúdo.** Cerca de 55 situações, looks de vídeo, perfis de lente e cartões, em 10 idiomas. Situações sem fonte (produto, arquitetura, neve, chuva) saem marcadas "a testar" e o conteúdo novo passa pelo mesmo validador do catálogo.
