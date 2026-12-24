---
title: "Instalar SafeKit: alta disponibilidad de MariaDB (mysql.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "Guía paso a paso: instale el módulo SafeKit mysql.safe para replicación en tiempo real y conmutación por error automática de MariaDB en Windows o Linux."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para MariaDB, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/MariaDB, Instalación de la solución SafeKit/MariaDB en Windows y Linux (mysql.safe), Configuración paso a paso de la solución SafeKit/MariaDB, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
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

# Instalar SafeKit: alta disponibilidad de MariaDB (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

Esta guía explica cómo instalar y configurar el módulo mysql.safe de SafeKit para proteger MariaDB mediante replicación síncrona y conmutación por error automática.

Siga los pasos siguientes para configurar un clúster Mirror de dos servidores sin almacenamiento compartido.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Instalar SafeKit: alta disponibilidad de MariaDB (mysql.safe)](/images/es/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="MariaDB" mod="mysql"  %}}
 

## Descripción general de la solución SafeKit/MariaDB {#overview-of-the-safekit--mariadb-solution}

La solución se describe aquí: **💡 [La alta disponibilidad más sencilla MariaDB: replicación síncrona y conmutación por error de 2 nodos](</es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## Instalación de la solución SafeKit/MariaDB en Windows y Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### Requisitos previos {#prerequisites}

  * Necesitas tener MariaDB instalado en 2 nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-es app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-es app="MariaDB" mod="mysql"  %}}
 

## Configuración paso a paso de la solución SafeKit/MariaDB {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-es app="MariaDB" mod="mysql"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}