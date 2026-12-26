---
title: "Clúster farm de SafeKit: demostración del balanceo de carga de red"
canonical: "https://safekit.eviden.com/es/training/farm-cluster-network-load-balancing-demo/"
description: "Cómo SafeKit implementa un clúster farm con balanceo de carga de red y failover automático."
category: "training"
lang: "es"
topics: "Ver el vídeo, Resumen, Qué aprenderá, Capítulos del vídeo, Descargar el material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "Clúster farm de SafeKit: demostración del balanceo de carga de red"
schemaType: "TechArticle"
trainingui:
  duration: "Duración"
  language: "Idioma"
  subtitles: "Subtítulos"
  video_language: "Inglés"
  part_of: "Este vídeo forma parte de la formación y certificación en línea gratuita de SafeKit"
  part_of_link: "formación y certificación en línea gratuita de SafeKit"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: despliegue de clústeres farm de alta disponibilidad"
    description: "Cómo SafeKit implementa un clúster farm con balanceo de carga de red y failover automático."
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "2 nodos con Apache"
        start: 0
      - name: "Configurar el clúster y el módulo farm.safe"
        start: 12
      - name: "Iniciar y probar el balanceo de carga de red y el failover ante una caída"
        start: 153
---

# Clúster farm de SafeKit: demostración del balanceo de carga de red {#farm-cluster-network-load-balancing-demo}

Cómo SafeKit implementa un clúster farm con balanceo de carga de red y failover automático.

## Ver el vídeo {#watch-the-video}

{{< safekit-video >}}

## Resumen {#overview}

Cómo SafeKit implementa un clúster farm con balanceo de carga de red y failover automático.

El escenario utiliza dos nodos que ejecutan el servidor web Apache. Se configuran el clúster y el módulo farm.safe, se inicia el módulo y se comprueba cómo se distribuye el tráfico de red entre los nodos. El último capítulo prueba el failover cuando un nodo se cae: el nodo restante sigue atendiendo las solicitudes.

El vídeo se divide en 3 capítulos: 2 nodos con Apache, Configurar el clúster y el módulo farm.safe y Iniciar y probar el balanceo de carga de red y el failover ante una caída.

El vídeo dura 5:04 y está en inglés. El vídeo de demostración utilizado se puede descargar a continuación. Para profundizar, consulte las páginas relacionadas al final de esta página o realice los cuestionarios gratuitos de la plataforma de formación de SafeKit.

## Qué aprenderá {#what-you-will-learn}

- Cómo configurar el clúster y el módulo farm.safe
- Cómo el balanceo de carga de red distribuye el tráfico
- Cómo probar el failover ante una caída

## Capítulos del vídeo {#chapters}

Haga clic en un capítulo para abrir el vídeo en ese punto en YouTube.

{{< safekit-video-chapters >}}

## Descargar el material {#download}

- [Vídeo de demostración (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [Plataforma de formación de SafeKit, con cuestionarios y certificación gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Clúster farm SafeKit: balanceo de carga de red y failover](/es/architectures/network-load-balancing-cluster/)
- [Balanceo de carga y failover integrados para Apache](/es/solutions/apache-load-balancing-failover-2/)
- [Probar la dirección IP virtual de un clúster farm SafeKit](/es/best-practises/test-load-balancing-vip-farm/)
- [Todos los vídeos de formación de SafeKit](/es/training/)

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
