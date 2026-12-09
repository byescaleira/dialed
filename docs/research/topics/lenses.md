# Lentes

Perfis de lente, estabilização sem IBIS e acessórios.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("lenses")'
        - 'topics.contains("accessories")'
views:
  - type: table
    name: Lentes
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

- [Lacunas de equipamento: OIS, roscas das lentes antigas, polarizador, black mist e Godox](../2026-12-08-gear-gaps.md)
- [Lentes Fuji X para a X-M5: fichas técnicas e a segunda lente](../2026-12-08-fuji-x-lenses.md)
- [Lentes para a X-M5 e o que cada uma muda nos ajustes](../2026-12-07-x-m5-lenses.md)
- [Lentes e acessórios para a Fujifilm X-M5 (dezembro de 2026, preços na Espanha)](../2026-12-05-x-m5-lenses-and-accessories.md)
