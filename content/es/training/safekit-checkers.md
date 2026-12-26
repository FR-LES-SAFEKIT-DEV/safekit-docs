---
title: "Checkers de SafeKit: detección de fallos y reinicio"
canonical: "https://safekit.eviden.com/es/training/safekit-checkers/"
description: "Los checkers de SafeKit, que se aplican tanto a los módulos mirror como farm, incluidos los checkers de reinicio."
category: "training"
lang: "es"
topics: "Ver el vídeo, Resumen, Qué aprenderá, Capítulos del vídeo, Descargar el material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/Ru-YyPmIQa0/maxresdefault.jpg"
image_alt: "Checkers de SafeKit: detección de fallos y reinicio"
schemaType: "TechArticle"
trainingui:
  duration: "Duración"
  language: "Idioma"
  subtitles: "Subtítulos"
  video_language: "Inglés"
  part_of: "Este vídeo forma parte de la formación y certificación en línea gratuita de SafeKit"
  part_of_link: "formación y certificación en línea gratuita de SafeKit"
videos:
  - id: "Ru-YyPmIQa0"
    name: "Checkers de SafeKit"
    description: "Los checkers de SafeKit, que se aplican tanto a los módulos mirror como farm, incluidos los checkers de reinicio."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1234
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Introducción"
        start: 0
      - name: "Checker de supervisión de procesos y servicios (<errd>)"
        start: 248
      - name: "Checkers de interfaz de red y de IP virtual (<intf> y <ip>)"
        start: 418
      - name: "Checker personalizado basado en un script de usuario (<custom>)"
        start: 491
      - name: "Checker de split brain en caso de aislamiento de red (<splitbrain>)"
        start: 638
      - name: "Checkers <tcp>, <ping>, <module>"
        start: 774
      - name: "Transiciones de estado del módulo con los checkers"
        start: 998
---

# Checkers de SafeKit: detección de fallos y reinicio {#safekit-checkers}

Los checkers de SafeKit, que se aplican tanto a los módulos mirror como farm, incluidos los checkers de reinicio.

## Ver el vídeo {#watch-the-video}

{{< safekit-video >}}

## Resumen {#overview}

Los checkers de SafeKit, que se aplican tanto a los módulos mirror como farm, incluidos los checkers de reinicio.

Los checkers son la parte de un módulo que detecta los fallos y decide un reinicio o un failover. El vídeo presenta el checker errd para procesos y servicios, los checkers de interfaz y de dirección IP virtual, los checkers personalizados basados en un script de usuario, el checker de split brain utilizado en caso de aislamiento de red, los checkers tcp, ping y module, y cómo cambia el estado del módulo con los checkers.

El vídeo se divide en 7 capítulos: Introducción, Checker de supervisión de procesos y servicios (&lt;errd&gt;), Checkers de interfaz de red y de IP virtual (&lt;intf&gt; y &lt;ip&gt;), Checker personalizado basado en un script de usuario (&lt;custom&gt;), Checker de split brain en caso de aislamiento de red (&lt;splitbrain&gt;), Checkers &lt;tcp&gt;, &lt;ping&gt;, &lt;module&gt; y Transiciones de estado del módulo con los checkers.

El vídeo dura 20:34 y está en inglés. Las diapositivas de PowerPoint utilizadas en el vídeo se pueden descargar a continuación. Para profundizar, consulte las páginas relacionadas al final de esta página o realice los cuestionarios gratuitos de la plataforma de formación de SafeKit.

## Qué aprenderá {#what-you-will-learn}

- Cómo supervisar procesos y servicios con el checker errd
- Cómo comprobar las interfaces de red y las direcciones IP virtuales
- Cómo escribir un checker personalizado y utilizar el checker de split brain
- Cómo cambian los estados del módulo con los checkers

## Capítulos del vídeo {#chapters}

Haga clic en un capítulo para abrir el vídeo en ese punto en YouTube.

{{< safekit-video-chapters >}}

## Descargar el material {#download}

- [Diapositivas de PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/8-checkers-en.pptx>)
- [Plataforma de formación de SafeKit, con cuestionarios y certificación gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Heartbeat, failover y quórum en un clúster](/es/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
- [Cortes de energía y aislamiento de red en un clúster](/es/best-practises/power-outage-and-network-isolation-in-a-cluster/)
- [Todos los vídeos de formación de SafeKit](/es/training/)

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
