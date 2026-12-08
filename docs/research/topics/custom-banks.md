# Bancos e controle da câmera

C1–C4, FS1–FS3, o que cada canal (USB, BLE, Wi-Fi) consegue mudar.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("custom-banks")'
        - 'topics.contains("camera-control")'
views:
  - type: table
    name: Bancos e controle da câmera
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
- [Protocolo e faixas da X-M5 sem testar na câmera: PTP, bancos e Bluetooth](../2026-12-08-protocol-and-ranges.md)
- [Loja, marca e garantia: o que pode barrar ou complicar o Dialed](../2026-12-08-store-brand-warranty.md)
- [Fujifilm X-M5: Custom Settings Banks (Photo and Video), Fast Switching, and Related Limits](../notes/2026-12-05-x-m5-setup/custom-settings-mechanics.md)
- [Controle da X-M5 pelo iPhone e mercado de receitas (2026-12-06)](../2026-12-06-x-m5-control-and-market.md)
- [Transforme a X-M5 em seis câmeras prontas](../2026-12-05-x-m5-setup.md)
