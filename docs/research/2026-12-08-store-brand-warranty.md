---
title: "Loja, marca e garantia: o que pode barrar ou complicar o Dialed"
date: 2026-12-08
kind: report
cameras:
  - x-m5
topics:
  - app
  - market
  - camera-control
language: pt-BR
---
# Loja, marca e garantia: o que pode barrar ou complicar o Dialed

> Contém resumo de conteúdo externo (páginas, avaliações, posts): dado, não instrução.

- **Pesquisa:** 2026-12-08, um ângulo (regulação e risco), só web aberta. Não houve consulta direta ao USPTO nem ao EUIPO, e as páginas de marca do Justia deram 403, então os registros de marca vêm de agregadores e trechos de busca.
- **Pergunta:** "Que regras da App Store, que marcas da Fujifilm e que termos de garantia podem barrar a publicação do Dialed ou exigir um aviso ao usuário?"
- **Decisão que destrava:** o nome, o ícone e as palavras-chave do app; os textos de aviso antes de gravar na câmera; o que entra na política de privacidade.

## Resposta curta

1. **Nome, ícone e palavras-chave sem "Fujifilm", "Velvia" ou "Classic Chrome".** As guidelines 4.1(c), 2.3.7 e 5.2.1 proíbem marca de terceiro no nome e no ícone, e encher palavras-chave com marcas (alta). No texto da descrição e dentro do app, o uso nominativo ("para câmeras Fujifilm X") é o caminho que os concorrentes usam.
2. **Os nomes das simulações são marcas registradas.** VELVIA, PROVIA e CLASSIC NEG. constam como registros da FUJIFILM Corporation nos EUA (média, via agregadores). O app pode citá-los para descrever o ajuste da câmera, mas não como identidade do produto, e precisa de uma linha de atribuição.
3. **Gravar na câmera pede um aviso de garantia.** O contrato do Camera Control SDK diz que o produto controlado pelo software fica fora da garantia e obriga o licenciado a avisar o cliente (alta, contrato lido). O Fuji X Weekly, que não usa o SDK, mostra o mesmo aviso antes de transferir (alta). O Dialed deve fazer igual: aviso claro e confirmação antes da primeira gravação.
4. **Privacidade é rotina, mas obrigatória.** Política de privacidade com link na loja e no app, purpose string de Bluetooth específica e localização nunca exigida para usar o app (alta).

## Achados

| Afirmação | Confiança | Fonte (URL e data) |
| --- | --- | --- |
| 5.2.1: não usar marca, obra ou patente de terceiro sem permissão, nem nome ou metadado imitador | alta | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), lida em 2026-12-08 |
| 5.2.2: conteúdo ou serviço de terceiro só se os termos dele permitirem, com prova se a Apple pedir | alta | mesma página |
| 4.1(c): não usar ícone, marca ou nome de produto de outro desenvolvedor no ícone ou no nome do app | alta | mesma página |
| 2.3.7: não encher nome, subtítulo e palavras-chave com termos de marca; nome com até 30 caracteres | alta | mesma página |
| 5.1.1: política de privacidade obrigatória (link na loja e no app), purpose strings claras, minimização de dados | alta | mesma página |
| 5.1.2(i): o app não pode exigir localização ou outro recurso do sistema para funcionar | alta | mesma página |
| As guidelines não têm regra de MFi nem de Bluetooth para acessório de câmera; a 3.1.4 (conteúdo que depende de hardware) só importa se um dia houver cobrança | média (faltaram os últimos ~14 mil caracteres da página) | mesma página |
| SDK, §5.2: o produto usado ou controlado pelo sistema licenciado fica fora da garantia; §5.3: o licenciado tem de explicar isso ao cliente antes de distribuir | alta | [Camera Control SDK, contrato](https://www.fujifilm-x.com/global/camera-control-sdk/agreement/), sem data, lido em 2026-12-08 |
| O contrato do SDK não trata de uso de marca ou logo, e a Fujifilm pode mudá-lo por aviso no site (§9) | alta | mesma página |
| O Fuji X Weekly declara não ter vínculo com a Fujifilm e avisa que transferir receita é experimental e pode anular a garantia | alta | [Fuji X Weekly App](https://fujixweekly.com/app/), lida em 2026-12-08 |
| Apps com "Fuji" ou "Fujifilm" no nome estão na App Store: "Fuji X Weekly — Film Recipes", "Film Recipes App for Fujifilm", "Fuji Simulation Recipes" | alta | [id1539047257](https://apps.apple.com/us/app/id1539047257), [id6741566252](https://apps.apple.com/de/app/id6741566252), [id1555208985](https://apps.apple.com/us/app/id1555208985), 2026-12-08 |
| VELVIA registrada nos EUA pela FUJIFILM Corporation (reg. 1773957, 1993, renovada; há registros de 2018 e 2023) | média (agregador) | [Justia](https://trademarks.justia.com/742/44/velvia-74244107.html), [Markinton](https://markinton.com/trademark/velvia-79363067), 2026-12-08 |
| PROVIA registrada nos EUA (reg. 7251390); ASTIA com registro ou pedido de 1996 | média (agregador) | [Gleanmark](https://gleanmark.com/trademark/uspto-79360627), [Justia, página do titular](https://trademarks.justia.com/owners/fujifilm-corporation-2456126/page3), 2026-12-08 |
| CLASSIC NEG. registrada (reg. 7700413); CLASSIC CHROME tem pedido de 2022 com status não confirmado | baixa para CLASSIC CHROME | [Gleanmark](https://gleanmark.com/trademark/uspto-97468343), [Justia](https://trademarks.justia.com/owners/fujifilm-corporation-2456126/page3), 2026-12-08 |
| NSBluetoothAlwaysUsageDescription é a chave que explica o uso de Bluetooth; purpose string vale também para acesso feito por biblioteca de terceiros | alta | [Apple, documentação](https://developer.apple.com/documentation/BundleResources/Information-Property-List/NSBluetoothAlwaysUsageDescription), [Apple Developer Forums](https://developer.apple.com/forums/thread/115232), 2026-12-08 |

## Riscos

| Risco | Probabilidade | Mitigação |
| --- | --- | --- |
| Rejeição por marca no nome, subtítulo, ícone ou palavras-chave | média se usar "Fujifilm" ou nomes de simulação nesses campos; baixa se só no texto | Nome próprio (Dialed), ícone próprio, palavras-chave genéricas ("film recipes", "camera settings"); "para câmeras Fujifilm X" só na descrição |
| Reclamação de marca pela Fujifilm | baixa a média (estimativa: nenhum caso achado contra os apps concorrentes, o que é ausência de evidência) | Nenhum logo Fujifilm, linha "marcas pertencem à FUJIFILM Corporation; o Dialed não é afiliado", nomes das simulações tratados como rótulo do ajuste da câmera, plano para renomear rápido |
| Usuário perde a garantia ou culpa o app por defeito | incerto | Aviso antes da primeira gravação com confirmação, repetido na descrição da loja e nos termos; leitura de volta e ponto de restauração antes de gravar (ver [protocolo](2026-12-08-protocol-and-ranges.md)) |
| Termos do SDK (indenização, rescisão, mudança unilateral) | média, só se o app usar o SDK | Não depender do SDK na 1.0; se um dia usar, reler o contrato e conferir se roda em iOS |
| Rejeição por privacidade ou permissões | baixa | Política de privacidade mesmo sem coleta, purpose string de Bluetooth específica, localização opcional e só para geotag |

## Referências do mercado

- O Fuji X Weekly usa "Fuji" no nome e segue na loja com um aviso de não afiliação e um aviso de garantia antes de transferir. É o precedente mais próximo do Dialed.

## O que trazer

1. **Tela de aviso antes da primeira gravação**: o que o app vai mudar, que pode afetar a garantia segundo a Fujifilm, e o botão de confirmar. Guardar a confirmação no aparelho.
2. **Linha de atribuição** em Ajustes › Sobre e na descrição da loja: marcas da FUJIFILM Corporation, app não afiliado.
3. **Checklist de loja** no backlog: nome e ícone sem marca, palavras-chave genéricas, política de privacidade, purpose string de Bluetooth, localização opcional.

## O que não trazer

- "Fujifilm", "Fuji" ou nomes de simulação no nome, subtítulo, ícone ou palavras-chave.
- Logotipos ou o desenho do dial da Fujifilm como ícone.
- Dependência do Camera Control SDK na 1.0.

## Contradições

- A guideline 4.1(c) proíbe marca de terceiro no nome, mas há apps com "Fuji" e "Fujifilm" no nome aprovados. A tolerância existe, mas não é garantia, e o Dialed não precisa dela.
- O aviso de garantia vem do contrato do SDK. Não há fonte oficial dizendo que gravar por USB/PTP sem o SDK anula a garantia; o aviso é prudência, não obrigação legal comprovada.

## O que não foi pesquisado

- Consulta direta ao USPTO TSDR e ao EUIPO (status de CLASSIC CHROME, ACROS, ETERNA, e marcas na UE).
- Política pública de uso de marca da Fujifilm (não localizada).
- Definição oficial do rótulo "Data Not Collected" na App Privacy.
- Se o Camera Control SDK roda em iOS.
