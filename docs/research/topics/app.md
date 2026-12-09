# O app

Como ensinar dentro do app e o que vem depois do clique.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("app")'
        - 'topics.contains("teaching")'
        - 'topics.contains("workflow")'
        - 'topics.contains("ai")'
views:
  - type: table
    name: O app
    sort:
      - property: date
        direction: DESC
    order:
      - file.name
      - title
      - date
      - topics
```

## Pesquisas

- [Conversar com a câmera: o que dá para fazer por Bluetooth, Wi-Fi e USB-C](../2026-12-08-camera-link-features.md)
- [Integrações, compartilhamento e experiências: o que os apps de foto fazem e o que vale aqui](../2026-12-08-integrations-sharing.md)
- [Software de edição: código aberto, pagos e MCP para RAF da X-M5](../2026-12-08-editing-software-mcp.md)
- [Editar como profissional: fluxo, máscaras, cor e luz para RAF Fujifilm](../2026-12-08-pro-editing.md)
- [Da X-M5 ao iPhone: importar, editar e publicar, com o que está confirmado](../2026-12-08-after-the-shot-iphone.md)
- [Loja, marca e garantia: o que pode barrar ou complicar o Dialed](../2026-12-08-store-brand-warranty.md)
- [Protocolo e faixas da X-M5 sem testar na câmera: PTP, bancos e Bluetooth](../2026-12-08-protocol-and-ranges.md)
- [Público da X-M5 fora do Japão: comunidades, mercado e apps concorrentes](../2026-12-08-fuji-audience-communities.md)
- [Como ensinar fotografia e vídeo dentro do app, sem virar curso](../2026-12-07-teaching-in-app.md)
- [Depois do clique: transferir, converter, editar e publicar](../2026-12-07-after-the-shot.md)
- [Como criar receitas, com que modelo, e o que a comunidade espera](../2026-12-06-how-to-create-recipes.md)
