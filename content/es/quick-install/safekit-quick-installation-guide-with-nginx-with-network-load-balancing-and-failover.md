---
title: "Instalar SafeKit: balanceo de carga de NGINX (farm.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit farm.safe en Windows o Linux para equilibrio de carga de red y conmutación por error de servidores NGINX."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para NGINX, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/NGINX, Instalación de la solución SafeKit/NGINX en Windows y Linux (farm.safe), Configuración paso a paso de la solución SafeKit/NGINX, Demostración de la solución farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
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

# Instalar SafeKit: balanceo de carga de NGINX (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit farm.safe en Windows o Linux para equilibrio de carga de red y conmutación por error de servidores NGINX.

</div>

![Granja de servidores web con SafeKit: tráfico de internet distribuido entre cuatro servidores web que atienden a usuarios en todos sus dispositivos](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Instalar SafeKit: balanceo de carga de NGINX (farm.safe)](/images/es/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-es app="NGINX" mod="farm"  %}}
 

## Descripción general de la solución SafeKit/NGINX {#overview-of-the-safekit--nginx-solution}

La solución se describe aquí: **💡 [SafeKit: software todo en uno de equilibrio de carga y alta disponibilidad NGINX](</es/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Instalación de la solución SafeKit/NGINX en Windows y Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Requisitos previos {#prerequisites}

  * Necesitas tener NGINX instalado en 2 o más nodos (máquinas virtuales o servidores físicos).



{{%  insert-safekit-installation-package-windows-es app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-es app="NGINX" mod="farm"  %}}
 

Nota: el módulo genérico **farm.safe** que va a configurar se entrega dentro del paquete.

## Configuración paso a paso de la solución SafeKit/NGINX {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-es app="NGINX" mod="farm"  %}}
 

## Demostración de la solución <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}