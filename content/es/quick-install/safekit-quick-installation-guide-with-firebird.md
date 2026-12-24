---
title: "Instalar SafeKit: alta disponibilidad de Firebird (firebird.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-firebird/"
description: "Guía paso a paso: instale el módulo SafeKit firebird.safe para replicación en tiempo real y conmutación por error automática de Firebird en Windows o Linux."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Firebird, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Firebird, Instalación de la solución SafeKit/Firebird en Windows y Linux (firebird.safe), Configuración paso a paso de la solución SafeKit/Firebird, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--firebird-solution, installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe, step-by-step-configuration-of-the-safekit--firebird-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Instalar SafeKit: alta disponibilidad de Firebird (firebird.safe) {#install-safekit-for-firebird-high-availability-firebirdsafe}

<div class="hero">

<div class="hero-copy">

Esta guía explica cómo instalar y configurar el módulo firebird.safe de SafeKit para proteger Firebird mediante replicación síncrona y conmutación por error automática.

Siga los pasos siguientes para configurar un clúster Mirror de dos servidores sin almacenamiento compartido.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Firebird (firebird.safe)](/images/es/safekit-firebird-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Firebird" mod="firebird"  %}}
 

## Descripción general de la solución SafeKit/Firebird {#overview-of-the-safekit--firebird-solution}

La solución se describe aquí: **💡 [La alta disponibilidad más sencilla Firebird: replicación síncrona y conmutación por error de 2 nodos](</es/solutions/firebird-high-availability-synchronous-replication-failover/>)**.

## Instalación de la solución SafeKit/Firebird en Windows y Linux (firebird.safe) {#installation-of-the-safekit--firebird-solution-on-windows-and-linux-firebirdsafe}

### Requisitos previos {#prerequisites}

  * Necesitas tener Firebird instalado en 2 nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-installation-package-linux-es app="Firebird" mod="firebird"  %}}

{{%  insert-safekit-82-installation-module-linux-es app="Firebird" mod="firebird"  %}}
 

## Configuración paso a paso de la solución SafeKit/Firebird {#step-by-step-configuration-of-the-safekit--firebird-solution}


{{%  insert-safekit-82-configuration-es app="Firebird" mod="firebird"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}