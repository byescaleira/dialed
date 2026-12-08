# Filtros, flash e medição

Filtros ND, ND variável, flashes, como combinar um com o outro e como medir cada peça em casa.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("filters")'
        - 'topics.contains("flash")'
        - 'topics.contains("measurement")'
views:
  - type: table
    name: Equipamento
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

- [Filtros para Fujifilm X: ND fixo, ND variável, adaptadores e a conta do ND](../2026-12-08-filters.md)
- [Flashes para Fujifilm X pequenas: modelos, número-guia, HSS e uso](../2026-12-08-flashes.md)
- [Como medir o equipamento: EV, lentes, filtros, flash e a câmera](../2026-12-08-measuring-gear.md)
