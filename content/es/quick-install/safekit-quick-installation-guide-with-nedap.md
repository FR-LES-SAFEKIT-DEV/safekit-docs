---
title: "Instalar SafeKit: alta disponibilidad de Nedap AEOS (nedap.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Guía paso a paso: instale el módulo SafeKit nedap.safe para replicación en tiempo real y conmutación por error automática del control de acceso Nedap AEOS en Windows."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Nedap, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Nedap, Instalación de la solución SafeKit/Nedap en Windows (nedap.safe), Configuración paso a paso de la solución SafeKit/Nedap, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Control de acceso electrónico protegido por SafeKit: lector de tarjetas y torniquete conectados a dos servidores redundantes con replicación en tiempo real"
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

# Instalar SafeKit: alta disponibilidad de Nedap AEOS (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit nedap.safe para replicación en tiempo real y conmutación por error automática del control de acceso Nedap AEOS en Windows.

Consulte la información siguiente para obtener más detalles.

</div>

![Control de acceso electrónico protegido por SafeKit: lector de tarjetas y torniquete conectados a dos servidores redundantes con replicación en tiempo real](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Nedap AEOS (nedap.safe)](/images/es/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Nedap" mod="nedap"  %}}
 

**📘 [Configuración de Nedap AOES con SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)**: todos los detalles se encuentran en este documento.

## Descripción general de la solución SafeKit/Nedap {#overview-of-the-safekit--nedap-solution}

La solución se describe aquí: **💡 [La alta disponibilidad más sencilla Nedap: replicación síncrona y conmutación por error de 2 nodos](</es/solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Instalación de la solución SafeKit/Nedap en Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Requisitos previos {#prerequisites}

  * Necesita tener Nedap AEOS y SQL instalados en 2 nodos (máquinas virtuales o servidores físicos).
  * Con SQL Server en el mismo nodo que Nedap AEOS, configure la conexión de Nedap AEOS a SQL con la dirección IP virtual y no con la dirección IP física del servidor. De lo contrario, la conmutación por error no funcionará. SQL Server puede ser externo, consulte la nota a continuación.


ℹ️ Nota: SQL Server puede ser externo. En este caso, en el paso 4 durante la configuración paso a paso:

  * eliminar la replicación de las carpetas de datos y de registro de SQL,
  * Elimine el verificador de procesos en sqlservr.exe
  * Elimine MSSQLServer de la macro SERVICES.


Puede implementar la redundancia del SQL Server externo con 💡 [SafeKit y el módulo sqlserver.safe](</es/solutions/sql-server-high-availability-synchronous-replication-failover/>). En este caso, configure la conexión de Nedap AEOS a SQL con la dirección IP virtual del módulo sqlserver.safe.


{{%  insert-safekit-installation-package-windows-es app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Configuración paso a paso de la solución SafeKit/Nedap {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-es app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}