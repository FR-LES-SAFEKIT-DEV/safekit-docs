---
title: "Instalar SafeKit: balanceo de carga de Windows (farm.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit farm.safe en Windows para equilibrio de carga de red y conmutación por error de su aplicación en una IP virtual."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Windows, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Windows, Instalación de la solución SafeKit/Windows (farm.safe), Configuración paso a paso de la solución SafeKit/Windows, Demostración de la solución farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilidad Windows con SafeKit: dos servidores ejecutan aplicaciones de escritorio con replicación en tiempo real y usuarios conectados mediante una IP virtual"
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

# Instalar SafeKit: balanceo de carga de Windows (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit farm.safe en Windows para equilibrio de carga de red y conmutación por error de su aplicación en una IP virtual.

</div>

![Alta disponibilidad Windows con SafeKit: dos servidores ejecutan aplicaciones de escritorio con replicación en tiempo real y usuarios conectados mediante una IP virtual](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Instalar SafeKit: balanceo de carga de Windows (farm.safe)](/images/es/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-es app="Windows" mod="farm"  %}}
 

## Descripción general de la solución SafeKit/Windows {#overview-of-the-safekit--windows-solution}

La solución se describe aquí: **💡 [SafeKit: software todo en uno de equilibrio de carga y alta disponibilidad Windows](</es/solutions/windows-load-balancing-failover/>)**.

## Instalación de la solución SafeKit/Windows (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Requisitos previos {#prerequisites}

  * Necesita que la aplicación que desea instalar en una <span class="notranslate farm-term" translate="no">farm</span> esté instalada en 2 o más nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="" mod="farm"  %}}
 

Nota: el módulo genérico **farm.safe** que va a configurar se entrega dentro del paquete.

## Configuración paso a paso de la solución SafeKit/Windows {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-es app="Windows" mod="farm"  %}}
 

## Demostración de la solución <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}