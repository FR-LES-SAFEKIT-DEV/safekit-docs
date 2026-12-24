---
title: "Instalar SafeKit: balanceo de carga de IIS (iisfarm.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-iis-with-network-load-balancing-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit iis_farm.safe en Windows para equilibrio de carga de red y conmutación por error de servidores web IIS en una IP virtual."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para IIS, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/IIS, Instalación de la solución SafeKit/IIS en Windows (iisfarm.safe), Configuración paso a paso de la solución SafeKit/IIS, Demostración de la solución farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--iis-solution, installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe, step-by-step-configuration-of-the-safekit--iis-solution, demonstration-of-the-safekit-farm-solution"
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

# Instalar SafeKit: balanceo de carga de IIS (iis_farm.safe) {#install-safekit-for-iis-load-balancing-iis_farmsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit iis_farm.safe en Windows para equilibrio de carga de red y conmutación por error de servidores web IIS en una IP virtual.

</div>

![Granja de servidores web con SafeKit: tráfico de internet distribuido entre cuatro servidores web que atienden a usuarios en todos sus dispositivos](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Instalar SafeKit: balanceo de carga de IIS (iisfarm.safe)](/images/es/safekit-farm-iis-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-es app="IIS" mod="iis_farm"  %}}
 

## Descripción general de la solución SafeKit/IIS {#overview-of-the-safekit--iis-solution}

La solución se describe aquí: **💡 [SafeKit: software todo en uno de equilibrio de carga y alta disponibilidad IIS](</es/solutions/iis-load-balancing-failover/>)**.

## Instalación de la solución SafeKit/IIS en Windows (iis_farm.safe) {#installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe}

### Requisitos previos {#prerequisites}

  * Necesita tener IIS instalado en 2 o más nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="IIS" mod="iis_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="IIS" mod="iis_farm"  %}}
 

## Configuración paso a paso de la solución SafeKit/IIS {#step-by-step-configuration-of-the-safekit--iis-solution}


{{%  insert-safekit-82-farm-configuration-es app="IIS" mod="iis_farm"  %}}
 

## Demostración de la solución <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-es  %}}

{{%  insert-safekit-hub-es app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-es  %}}