# Vídeo

Resolução, quadros por região, obturador, perfis (simulação, F-Log2, HLG), áudio e webcam.

```base
filters:
  and:
    - file.inFolder("docs/research")
    - or:
        - 'topics.contains("video")'
        - 'topics.contains("webcam")'
views:
  - type: table
    name: Vídeo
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
- [Da X-M5 ao iPhone: importar, editar e publicar, com o que está confirmado](../2026-12-08-after-the-shot-iphone.md)
- [Fujifilm X-M5 as a webcam on a Mac (native USB WEBCAM mode, power, settings)](../notes/2026-12-05-x-m5-setup/webcam-mode.md)
- [Fujifilm X-M5: video settings for daytime and low light (beginner, XC 15-45mm kit lens)](../notes/2026-12-05-x-m5-setup/video-day-lowlight-settings.md)
- [Vídeo na X-M5: o que ela faz e o que o app deve recomendar](../2026-12-07-x-m5-video.md)
- [Transforme a X-M5 em seis câmeras prontas](../2026-12-05-x-m5-setup.md)
- [Fujifilm X-M5: técnicas criativas de foto e vídeo em alta (dezembro de 2026)](../2026-12-05-x-m5-creative-techniques.md)
