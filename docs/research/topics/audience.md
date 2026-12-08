# Público e mercado

Quem compra uma Fuji, as dores reais e os concorrentes.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("audience")'
        - 'topics.contains("market")'
views:
  - type: table
    name: Público e mercado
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

- [Integrações, compartilhamento e experiências: o que os apps de foto fazem e o que vale aqui](../2026-12-08-integrations-sharing.md)
- [Loja, marca e garantia: o que pode barrar ou complicar o Dialed](../2026-12-08-store-brand-warranty.md)
- [Outras Fujis: quais corpos o catálogo pode cobrir e como converter receitas IV → V](../2026-12-08-other-fujis.md)
- [Público da X-M5 fora do Japão: comunidades, mercado e apps concorrentes](../2026-12-08-fuji-audience-communities.md)
- [Quem compra a X-M5, onde trava e que conteúdo procura](../2026-12-07-fuji-audience.md)
- [Controle da X-M5 pelo iPhone e mercado de receitas (2026-12-06)](../2026-12-06-x-m5-control-and-market.md)
