# Receitas

Como criar receitas, de onde vêm as dos outros (só por link) e o método do catálogo.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("recipes")'
views:
  - type: table
    name: Receitas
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

- [Outras Fujis: quais corpos o catálogo pode cobrir e como converter receitas IV → V](../2026-12-08-other-fujis.md)
- [Looks escolhidos para a X-M5 (lista curta de receitas de terceiros)](../notes/2026-12-05-looks-shortlist.md)
- [Fujifilm X-M5: photographers and creators who publish X-M5 work, their settings, and look candidates by environment](../notes/2026-12-05-x-m5-setup/photographers-and-recipes.md)
- [Fujifilm X-M5 stills settings for day and night, for a beginner with the XC 15-45mm f/3.5-5.6 OIS PZ](../notes/2026-12-05-x-m5-setup/photo-day-night-settings.md)
- [Como criar receitas, com que modelo, e o que a comunidade espera](../2026-12-06-how-to-create-recipes.md)
- [Transforme a X-M5 em seis câmeras prontas](../2026-12-05-x-m5-setup.md)
