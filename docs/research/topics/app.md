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

- [Público da X-M5 fora do Japão: comunidades, mercado e apps concorrentes](../2026-12-08-fuji-audience-communities.md)
- [Como ensinar fotografia e vídeo dentro do app, sem virar curso](../2026-12-07-teaching-in-app.md)
- [Depois do clique: transferir, converter, editar e publicar](../2026-12-07-after-the-shot.md)
- [Como criar receitas, com que modelo, e o que a comunidade espera](../2026-12-06-how-to-create-recipes.md)
