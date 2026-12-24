---
title: "Instalar SafeKit: balanceo de carga de Azure (farm.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit farm.safe en Azure: comprueba el estado de la aplicación para el balanceador de carga de Azure y gestiona la conmutación por error."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Azure, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Azure, Instalación de la solución SafeKit/Azure en Windows y Linux (farm.safe), Configuración paso a paso de la solución SafeKit/Azure, Demostración de la solución farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilidad en la nube con SafeKit: dos servidores en dos zonas de disponibilidad de nube con replicación en tiempo real y conmutación por error"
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

# Instalar SafeKit: balanceo de carga de Azure (farm.safe) {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit farm.safe en Azure: comprueba el estado de la aplicación para el balanceador de carga de Azure y gestiona la conmutación por error.

Siga los pasos siguientes para configurar SafeKit para su entorno de nube.

</div>

![Alta disponibilidad en la nube con SafeKit: dos servidores en dos zonas de disponibilidad de nube con replicación en tiempo real y conmutación por error](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Instalar SafeKit: balanceo de carga de Azure (farm.safe)](/images/es/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-es app="Azure" mod="farm"  %}}
 

## Descripción general de la solución SafeKit/Azure {#overview-of-the-safekit--azure-solution}

La solución se describe aquí: **💡 [SafeKit: clúster <span class="notranslate farm-term" translate="no">farm</span> equilibrio de carga y alta disponibilidad de aplicaciones Microsoft Azure](</es/solutions/azure-load-balancing-cluster-failover/>)**.

## Instalación de la solución SafeKit/Azure en Windows y Linux (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Configuración del balanceador de carga de Microsoft Azure {#configuration-of-the-microsoft-azure-load-balancer}

El balanceador de carga debe configurarse con una dirección IP virtual.  
Y el balanceador de carga debe configurarse para enviar periódicamente paquetes de estado a los nodos.  
Para ello, SafeKit proporciona una comprobación de estado que se ejecuta dentro de los nodos y que

  * devuelve OK cuando el estado del módulo <span class="notranslate farm-term" translate="no">farm</span> es UP (verde)
  * devuelve NO ENCONTRADO en todos los demás estados


Debe configurar el balanceador de carga Microsoft Azure con:

  * Protocolo HTTP
  * puerto 9010, el puerto del servidor web SafeKit
  * URL /var/modules/farm/ready.txt (si <span class="notranslate farm-term" translate="no">farm</span> es el nombre del módulo que implementará más adelante)


Para obtener más información, consulte [la configuración del balanceador de carga de Microsoft Azure](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ No configure una dirección IP virtual ni reglas de equilibrio de carga en el paso 4 de la configuración paso a paso que se muestra a continuación. La dirección IP virtual y las reglas de equilibrio de carga ya están configuradas en el balanceador de carga de Microsoft Azure. La configuración de una IP virtual y reglas de equilibrio de carga en el paso 4 solo es útil para la configuración local.

### Configuración de la seguridad de la red de Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

La seguridad de la red debe configurarse para habilitar las comunicaciones de los siguientes protocolos y puertos:

  * UDP - 4800 para el servicio safeadmin (entre nodos SafeKit)
  * UDP - 4803 para los heartbeats dentro del módulo <span class="notranslate farm-term" translate="no">farm</span> (entre los nodos SafeKit)
  * TCP – 9010 para la comprobación del estado del balanceador de carga y para la consola web SafeKit que se ejecuta en el modo http
  * TCP – 9001 para configurar el modo https para la consola
  * TCP – 9453 para la consola web SafeKit que se ejecuta en modo https



{{%  insert-safekit-installation-package-windows-es app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-es app="" mod="mirror"  %}}
 

Nota: el módulo genérico **farm.safe** que va a configurar se entrega dentro del paquete.

## Configuración paso a paso de la solución SafeKit/Azure {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-es app="" mod="farm"  %}}
 

## Demostración de la solución <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}