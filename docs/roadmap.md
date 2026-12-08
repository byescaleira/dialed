# Roadmap do Dialed 1.0

Tamanho L. Cada fase é uma mudança M, com análise e REASONS Canvas aprovados antes do código, e termina num PR para a `development`. Estado de cada fase: rascunho → aprovado → em andamento → entregue.

A fase 1 é um portão de hardware: tudo o que vem depois depende do que a X-M5 aceita de verdade.

Revisão de 2026-12-08, com as pesquisas do dia (índice em [research/README.md](research/README.md)):
- o controle remoto saiu da 1.0 (decisão aberta nº 1);
- o equipamento ganhou uma fase própria;
- a conexão por Bluetooth virou pergunta da fase 1;
- compartilhar, ler a receita da foto e levar ao editor ganharam escopo.

| Fase | Entrega | Pronto quando | Estado |
| --- | --- | --- | --- |
| 1 | **Prova na câmera e fundação.** `bin/new-app Dialed`, `CatalogKit` e `CameraLink`, sem interface. O `CatalogKit` decodifica o catálogo v4 (receitas, situações, lentes, filtros, flashes, protocolos de medição e kits) e `generated/recipes.json`, aplica as `constraints` e as `macros`, e porta para Swift o validador e o motor look × condição, testados contra os 232 resultados do script. O `CameraLink` cobre USB por ImageCaptureCore com comandos PTP, pareamento Bluetooth pelo AccessorySetupKit e o backup de ajustes por Bluetooth ([conexão](research/2026-12-08-camera-link-features.md)). Um leitor próprio de maker notes lê a receita de JPEG e RAF originais, com testes em arquivos reais da X-M5. | **Na X-M5 real, por USB:** o app lê e grava um banco, confere a leitura de volta e salva e restaura um ponto de restauração. **Por Bluetooth:** a pergunta "o backup por Bluetooth carrega C1–C4?" tem resposta registrada. **Nas fotos:** valores conhecidos confirmam os tags do EXIF (WB fine tune, as duas NR) e as faixas sem confirmação, e o leitor devolve a mesma receita com que cada foto foi feita. **Bancos:** um banco gravado como vídeo ("Custom Mode Setting") funciona no modo vídeo; o padrão do "Auto Update Custom Setting" e o que FS1–FS3 fazem com C1–C4 ficam anotados. **Registro:** resultado em ADR, com os códigos PTP marcados `verified` no catálogo e o firmware testado. | rascunho |
| 2 | **Biblioteca e receita.** As 244 receitas com busca e filtros por faceta (luz, lugar, assunto, clima, humor, cor, P&B), coleções editoriais, "os seus mais usados" contado só no aparelho, detalhe com o look de origem e a adaptação à luz, alertas das `constraints`, troca de nível (Beginner/Medium/Pro) nos Ajustes. Uma receita só aparece se o corpo tem a simulação (`filmSimulations`). | Todos os parâmetros do nível Pro editáveis; o nível Beginner mostra só a receita e o porquê; filtrar "noite + cidade" devolve só receitas limpas e válidas. | rascunho |
| 3 | **Enviar para a câmera.** Guia de conexão (modo USB RAW CONV./BACKUP RESTORE), diagnóstico em linguagem simples (modo errado, cabo, iPhone Lightning, câmera ocupada por outro app), aviso de garantia e de "não oficial" antes da primeira gravação, ponto de restauração antes de gravar, envio de uma receita para C1–C4 e leitura de volta. O app avisa quando o firmware da câmera é mais novo que o último testado. Se a fase 1 provar o Bluetooth, ele entra como segundo canal (decisão aberta nº 3). | Envio confirmado na X-M5 nos 4 bancos; restauração funciona; o aviso aparece só na primeira vez; erro claro sem cabo, no modo errado e com firmware não testado. | rascunho |
| 4 | **O momento e o pedido.** Clima hora a hora (decisão aberta nº 2), fase do sol, `lightResolver` e pontuação por facetas: as 3 melhores receitas com o motivo. No iOS 27 com Apple Intelligence, "descreva o que você quer" e "use esta foto" pelo Foundation Models, que devolve facetas e intenções; quem monta a receita é o motor (ver `recipe-method.md` §4). É a tela inicial do Beginner, que começa por "o que você vai fotografar". Widget "luz agora" com a receita sugerida. | O caso "Montjuïc nublado às 13h, paisagem" devolve um look de céu cinza em 1º, e o "noite na cidade" devolve uma receita limpa; o pedido por texto nunca gera receita inválida (testes com respostas fixas do modelo); sem Apple Intelligence, a busca por facetas cobre o mesmo pedido. | rascunho |
| 5 | **Kits, importação e compartilhamento.** Os 4 controles do Medium (`macros`), montar e enviar um kit C1–C4 de uma vez, receitas e kits próprios no iCloud da pessoa, digitar uma receita de um blog para uso próprio, ler a receita de uma foto Fujifilm original pelo `PHAssetResource`, converter X-Trans IV → V. Compartilhar a receita como arquivo próprio (`Transferable`), link, QR e cartão 4:5 e 9:16 com a foto, com atribuição. Exportar a receita como preset XMP aproximado para o Lightroom (decisão aberta nº 4). App Intents para "aplicar receita no banco", "qual receita para esta luz" e "checklist de saída", com um Controle na Central de Controle. | Kit "Travel four" enviado num toque; receita própria sobrevive à troca de iPhone; uma foto da X-M5 vira a mesma receita com que foi feita, e uma foto recomprimida avisa que perdeu os dados; um link ou QR aberto em outro iPhone valida e mostra a receita igual; o preset importa no Lightroom mobile; um Atalho aplica uma receita num banco. | rascunho |
| 6 | **O equipamento na conta.** Perfis das lentes do catálogo (obturador seguro sem IBIS, foco mínimo, rosca), filtros (ND necessário por situação, "falta ND" ou "ND perto do X", regra de encaixe, polarizador e black mist), flashes (alcance pelo número-guia, aviso de HSS acima de 1/180, rebater ou difusor, passos do menu e status de compatibilidade). Testes guiados para a pessoa medir o próprio equipamento, com o resultado só no aparelho ([gear-method.md](gear-method.md)). | "Cachoeira ao meio-dia" com o ND 1.5–5 da pessoa diz quantos stops usar e avisa quando falta ND; "retrato com flash" diz o alcance na abertura e no ISO da situação; um filtro menor que a rosca é recusado; uma medição feita pela pessoa substitui o valor do catálogo. | rascunho |
| 7 | **Situações, vídeo e aprender.** Cerca de 40 situações de foto e 15 de vídeo, cada uma com AF, disparo, medição, obturador mínimo pela lente e até 3 erros comuns. Situações novas (produto, interiores, neve, praia, chuva) marcadas "técnica geral, não testada na X-M5". Vídeo: looks (simulação + ajustes de vídeo), região 50/60 Hz, e aviso de bateria e calor com os números oficiais. Aba Aprender: cartões por nível e gênero (entre eles "dial de simulação × bancos C" e "vale a pena sem IBIS"), dicas TipKit no lugar do controle e simulador de exposição. Guias depois do clique: importar por cabo, RAW no iPhone, F-Log2 no iPad (link para a LUT oficial), webcam e exportar para redes. Guias de edição por nível, com a nota "como editar mantendo este look" em cada receita ([edição profissional](research/2026-12-08-pro-editing.md)). Pesquisas de 2026-12-07 e 2026-12-08. | "Noite na cidade" com o XC15-45 e com uma prime sem OIS sugere obturadores mínimos diferentes; em Barcelona as situações de vídeo saem em 25/50p e 1/50; uma situação sem fonte aparece marcada como "a testar"; cada receita tem a nota de edição. | rascunho |
| 8 | **Acabamento e lançamento.** Onboarding curto e opcional, Ajustes com a linha de atribuição em Sobre, 10 idiomas, site com a página de compatibilidade por firmware, textos e capturas da loja, checklist de loja (nome e ícone sem marca, palavras-chave genéricas, política de privacidade, purpose strings de Bluetooth, rede local e Fotos, localização opcional), privacidade "Dados não coletados". Sem paywall na 1.0. | Textos traduzidos; checklist de loja completo; build no TestFlight; publicação só com o ok do usuário. | rascunho |

## Decisões abertas

1. **O controle remoto com live view sai da 1.0?**
   - **Recomendação:** sim. O XApp oficial e o Shutter+ já fazem, o Wi-Fi é a parte mais instável, e a diferença do Dialed é a decisão, não o remoto.
   - **No lugar do remoto:** o app guia o XApp (local, transferência) e a fase 6 vira o equipamento.
   - **Se a resposta for não:** o remoto volta como fase 6, e o equipamento vai para a fase 7.
2. **Clima: WeatherKit ou Open-Meteo?**
   - **Recomendação:** WeatherKit. É da Apple, dispensa terceiro e dá 500 mil chamadas por mês por conta de desenvolvedor ([integrações](research/2026-12-08-integrations-sharing.md)).
   - **Open-Meteo:** não pede conta, mas fica para quando a cota não bastar.
3. **Se o Bluetooth gravar receitas na fase 1, ele entra na 1.0?**
   - **Recomendação:** sim, na fase 3, como segundo canal, com o USB-C como padrão. Se não gravar, o Bluetooth fica só para pareamento e local.
4. **Exportar preset do Lightroom na 1.0?**
   - **Recomendação:** sim, o preset XMP aproximado, com o aviso de que a câmera é a fonte do look.
   - **LUT .cube:** fica para depois, porque gerá-la bem pede renders da própria câmera.

## Depois da 1.0

- **Controle remoto com live view** (se a decisão nº 1 confirmar a saída), como candidato a Pro.
- **LUT .cube da receita** e **modelo próprio de "receita a partir de qualquer foto"**, os dois feitos com RAWs renderizados pela própria câmera com as receitas do catálogo (`recipe-method.md` §8). Antes, um experimento mede se o lote por USB aguenta o volume.
- **Outras Fujis**, começando pelos corpos de 5ª geração com as mesmas 20 simulações (X-T50, X-T30 III, X-E5, X100VI); mudam só as dicas de exposição ([outras Fujis](research/2026-12-08-other-fujis.md)).
- **Comunidade opcional** com "populares" de verdade, só com consentimento, rótulo de privacidade atualizado e a moderação que a regra 1.2 pede.
- **Transferência de fotos** pelo canal da fase 1, se fizer sentido depois de guiar o XApp.

## Grátis × Pro

Tudo grátis na 1.0, sem paywall (decisão do usuário, 2026-12-06; ADR na fase 1). Candidatos a Pro depois do uso real: kits num toque, remoto com live view e plano de viagem por cidade e hora.

## Riscos

1. **A X-M5 recusa a escrita.** Se a fase 1 falhar no USB, o app vira guia, com a receita mostrada passo a passo para digitar na câmera.
2. **Firmware novo quebra a conexão.** O 1.20 da X-M5 mudou o pareamento e deixou o Camera Remote para trás. Cada firmware é testado e listado na página de compatibilidade, e o app avisa antes de gravar com firmware não testado.
3. **Garantia e App Store.** O aviso aparece antes da primeira gravação. Há precedente na loja (Fuji X Weekly, Fuji Recipes), mas a aprovação pode mudar.
4. **Faixas sem confirmação no manual:** WB shift ±9, Monochromatic ±18, limites do ISO AUTO e do obturador. Confirmar na câmera na fase 1.
5. **Foundation Models.** Só funciona com Apple Intelligence ligada, e a qualidade com foto de referência não foi medida por ninguém. A busca por facetas é o caminho padrão, e a IA entra só se superar o motor nas cenas de teste.
6. **Bancos de vídeo.** O manual confirma que cada banco C1–C4 vale para foto ou vídeo ("Custom Mode Setting"). Falta saber se o envio por USB grava esse campo; se não gravar, o app explica o passo na câmera.
7. **Ler a receita da foto.** O dicionário Fuji do ImageIO não tem chaves definidas, então o leitor é próprio e pode errar em firmwares novos ou em simulações como Acros. Os testes usam arquivos reais e o app diz quando não reconhece um campo.
8. **Volume de conteúdo.** Cerca de 55 situações, looks de vídeo, perfis de lente, filtros, flashes, cartões e guias, em 10 idiomas. Situações sem fonte saem marcadas "a testar", e o conteúdo novo passa pelo mesmo validador do catálogo.
