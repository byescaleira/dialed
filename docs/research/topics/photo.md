# Foto

Técnica por gênero, exposição, situações e as configurações de dia e de noite.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("photo")'
        - 'topics.contains("techniques")'
        - 'topics.contains("photographers")'
views:
  - type: table
    name: Foto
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

- [Gêneros que faltavam, bateria e calor em vídeo, e a X-M5 como webcam](../2026-12-08-genres-video-webcam.md)
- [Fujifilm X-M5: photographers and creators who publish X-M5 work, their settings, and look candidates by environment](../notes/2026-12-05-x-m5-setup/photographers-and-recipes.md)
- [Fujifilm X-M5 stills settings for day and night, for a beginner with the XC 15-45mm f/3.5-5.6 OIS PZ](../notes/2026-12-05-x-m5-setup/photo-day-night-settings.md)
- [O que a X-M5 faz em foto e como ajustar por gênero](../2026-12-07-x-m5-photo-by-genre.md)
- [Transforme a X-M5 em seis câmeras prontas](../2026-12-05-x-m5-setup.md)
- [Fujifilm X-M5: técnicas criativas de foto e vídeo em alta (dezembro de 2026)](../2026-12-05-x-m5-creative-techniques.md)
