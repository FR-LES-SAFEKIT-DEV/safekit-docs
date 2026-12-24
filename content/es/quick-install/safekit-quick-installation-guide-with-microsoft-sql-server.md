---
title: "Instalar SafeKit: alta disponibilidad de SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Guía paso a paso: instale el módulo SafeKit sqlserver.safe para replicación en tiempo real y conmutación por error automática de Microsoft SQL Server en dos servidores."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Microsoft SQL Server, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Microsoft SQL Server, Instalación de la solución SafeKit/Microsoft SQL Server en Windows (sqlserver.safe), Configuración paso a paso de la solución SafeKit/Microsoft SQL Server, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit: alta disponibilidad de SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Esta guía explica cómo instalar y configurar el módulo sqlserver.safe de SafeKit para proteger Microsoft SQL Server mediante replicación síncrona y conmutación por error automática.

Siga los pasos siguientes para configurar un clúster Mirror de dos servidores sin almacenamiento compartido.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit: alta disponibilidad de SQL Server (sqlserver.safe)](/images/es/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Descripción general de la solución SafeKit/Microsoft SQL Server {#overview-of-the-safekit--microsoft-sql-server-solution}

Para obtener una descripción detallada de la solución, consulte **💡 [La alta disponibilidad más sencilla Microsoft SQL Server: replicación síncrona y conmutación por error de 2 nodos](</es/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Instalación de la solución SafeKit/Microsoft SQL Server en Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Requisitos previos {#prerequisites}

  * Necesita tener Microsoft SQL Server instalado en 2 nodos (máquinas virtuales o servidores físicos).
  * SafeKit funciona con todas las versiones de SQL, incluido SQL Express.


  * Las [bases de datos del sistema SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (como master.mdf y mastlog.ldf) deben estar ubicadas en los mismos directorios en ambos nodos. Los directorios se configurarán como replicados en el paso 4 de la configuración paso a paso.
  * SQL también debe estar instalado en la misma ubicación en el sistema de archivos de ambos nodos porque la [base de datos de recursos SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) de solo lectura se encuentra en el binario y es necesaria para la conmutación por error. Esta base de datos no necesita ser replicada.
  * Las bases de datos de usuario de SQL (.mdf y .ldf) deben estar ubicadas en los mismos directorios en ambos nodos. Los directorios se configurarán como replicados en el paso 4 de la configuración paso a paso.



{{%  insert-safekit-installation-package-windows-es app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Configuración paso a paso de la solución SafeKit/Microsoft SQL Server {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-es app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}