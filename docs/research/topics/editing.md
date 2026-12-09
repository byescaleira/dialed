# Edição

Editores abertos e pagos, MCP e agentes, e como editar mantendo o look da simulação.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - 'topics.contains("editing")'
views:
  - type: table
    name: Edição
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

- [Software de edição: código aberto, pagos e MCP para RAF da X-M5](../2026-12-08-editing-software-mcp.md)
- [Editar como profissional: fluxo, máscaras, cor e luz para RAF Fujifilm](../2026-12-08-pro-editing.md)
- [Da X-M5 ao iPhone: importar, editar e publicar, com o que está confirmado](../2026-12-08-after-the-shot-iphone.md)
- [Depois do clique: transferir, converter, editar e publicar](../2026-12-07-after-the-shot.md)
