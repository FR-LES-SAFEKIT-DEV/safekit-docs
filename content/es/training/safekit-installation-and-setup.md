---
title: "Instalación y configuración de SafeKit"
canonical: "https://safekit.eviden.com/es/training/safekit-installation-and-setup/"
description: "La instalación de SafeKit: instalación del paquete, configuración de los nodos del clúster y procedimiento de actualización."
category: "training"
lang: "es"
topics: "Ver el vídeo, Resumen, Qué aprenderá, Capítulos del vídeo, Descargar el material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "Instalación y configuración de SafeKit"
schemaType: "TechArticle"
trainingui:
  duration: "Duración"
  language: "Idioma"
  subtitles: "Subtítulos"
  video_language: "Inglés"
  part_of: "Este vídeo forma parte de la formación y certificación en línea gratuita de SafeKit"
  part_of_link: "formación y certificación en línea gratuita de SafeKit"
videos:
  - id: "iP8sd28GBnM"
    name: "Instalación de SafeKit"
    description: "La instalación de SafeKit: instalación del paquete, configuración de los nodos del clúster y procedimiento de actualización."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Introducción"
        start: 0
      - name: "Requisitos previos"
        start: 47
      - name: "Instalar el paquete de SafeKit"
        start: 223
      - name: "Configurar los nodos de SafeKit"
        start: 363
      - name: "Actualización"
        start: 647
---

# Instalación y configuración de SafeKit {#safekit-installation-and-setup}

La instalación de SafeKit: instalación del paquete, configuración de los nodos del clúster y procedimiento de actualización.

## Ver el vídeo {#watch-the-video}

{{< safekit-video >}}

## Resumen {#overview}

SafeKit se instala en dos nodos, que pueden ser máquinas virtuales o servidores físicos con Windows o Linux. Este vídeo cubre todo el procedimiento, desde los requisitos previos hasta la actualización de un clúster existente.

**En Windows**, ejecute el instalador, seleccione **Set console credentials and firewall rules now** y establezca una contraseña para el usuario **admin** de la consola de SafeKit. Establezca la misma contraseña en todos los nodos. El directorio de instalación predeterminado es `C:/safekit/`: exclúyalo de los análisis antivirus, junto con todas las carpetas replicadas.

**En Linux**, descargue el paquete `safekit_xx.bin` y ejecútelo para extraer el rpm y el script `safekitinstall`, y después ejecute `safekitinstall`. Responda **yes** a la configuración automática del firewall y establezca la contraseña de la consola web y del usuario predeterminado **admin**, de nuevo idéntica en todos los nodos.

Hay paquetes de instalación disponibles para Windows Intel de 64 bits (EXE y MSI), Linux Intel de 64 bits y Linux ARM de 64 bits. La versión gratuita incluye todas las funciones de SafeKit, y las claves de licencia permanentes se pueden activar al final del periodo de prueba sin desinstalar el paquete.

- Versiones compatibles del sistema operativo: [Pendiente de completar]
- Puertos de red que hay que abrir entre los nodos: [Pendiente de completar]
- Derechos de administrador necesarios para la instalación: [Pendiente de completar]

Al final del vídeo, los nodos están configurados en el clúster SafeKit y usted sabe cómo actualizar SafeKit. Para la instalación de una aplicación específica, siga las [guías de instalación rápida](/es/quick-install/).

## Qué aprenderá {#what-you-will-learn}

- Los requisitos previos que hay que comprobar antes de instalar
- Cómo instalar el paquete de SafeKit
- Cómo configurar los nodos de SafeKit
- Cómo actualizar SafeKit

## Capítulos del vídeo {#chapters}

Haga clic en un capítulo para abrir el vídeo en ese punto en YouTube.

{{< safekit-video-chapters >}}

## Descargar el material {#download}

- [Diapositivas de PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [Plataforma de formación de SafeKit, con cuestionarios y certificación gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Guías de instalación rápida de SafeKit](/es/quick-install/)
- [Instalar SafeKit: alta disponibilidad de Windows (mirror.safe)](/es/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Instalar SafeKit: alta disponibilidad de Linux (mirror.safe)](/es/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Guía del usuario de SafeKit 8.2](/es/resources/safekit-user-guide-82/)
- [Prueba gratuita de SafeKit](/es/resources/safekit-free-trial/)
- [Todos los vídeos de formación de SafeKit](/es/training/)

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
