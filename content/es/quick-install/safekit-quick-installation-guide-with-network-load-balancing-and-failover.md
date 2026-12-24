---
title: "Instalar SafeKit: balanceo de carga de Apache (apachefarm.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit apache_farm.safe en Windows o Linux para equilibrio de carga de red y conmutación por error de servidores web Apache."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Apache, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Apache, Instalación de la solución SafeKit/Apache en Windows y Linux (apachefarm.safe), Configuración paso a paso de la solución SafeKit/Apache, Demostración de la solución farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Granja de servidores web con SafeKit: tráfico de internet distribuido entre cuatro servidores web que atienden a usuarios en todos sus dispositivos"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Instalar SafeKit: balanceo de carga de Apache (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit apache_farm.safe en Windows o Linux para equilibrio de carga de red y conmutación por error de servidores web Apache.

</div>

![Granja de servidores web con SafeKit: tráfico de internet distribuido entre cuatro servidores web que atienden a usuarios en todos sus dispositivos](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Instalar SafeKit: balanceo de carga de Apache (apachefarm.safe)](/images/es/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-es app="Apache" mod="apache_farm"  %}}
 

## Descripción general de la solución SafeKit/Apache {#overview-of-the-safekit--apache-solution}

La solución se describe aquí: **💡 [SafeKit: software todo en uno para balanceo de carga y alta disponibilidad Apache](</es/solutions/apache-load-balancing-failover-2/>)**.

## Instalación de la solución SafeKit/Apache en Windows y Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Requisitos previos {#prerequisites}

  * Necesitas tener Apache instalado en 2 o más nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-es app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-es app="Apache" mod="apache_farm"  %}}
 

## Configuración paso a paso de la solución SafeKit/Apache {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-es app="Apache" mod="apache_farm"  %}}
 

## Demostración de la solución <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-es  %}}

{{%  insert-safekit-hub-es app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-es  %}}