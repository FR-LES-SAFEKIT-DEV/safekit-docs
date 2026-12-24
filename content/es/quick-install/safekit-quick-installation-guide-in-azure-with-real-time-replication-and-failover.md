---
title: "Instalar SafeKit: alta disponibilidad de Azure (mirror.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Guía paso a paso: instale el módulo SafeKit mirror.safe en Azure para replicación en tiempo real y conmutación por error entre dos máquinas virtuales Windows o Linux."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Azure, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución mirror SafeKit/Azure, Instalación de la solución mirror SafeKit/Azure en Windows y Linux (mirror.safe), Configuración paso a paso de la solución mirror SafeKit/Azure, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Instalar SafeKit: alta disponibilidad de Azure (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit mirror.safe en Azure para replicación en tiempo real y conmutación por error entre dos máquinas virtuales Windows o Linux.

Siga los pasos siguientes para configurar SafeKit para su entorno de nube.

</div>

![Alta disponibilidad en la nube con SafeKit: dos servidores en dos zonas de disponibilidad de nube con replicación en tiempo real y conmutación por error](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Azure (mirror.safe)](/images/es/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Azure" mod="mirror"  %}}
 

## Descripción general de la solución mirror SafeKit/Azure {#overview-of-the-safekit--azure-mirror-solution}

La solución se describe aquí: **💡 [Alta disponibilidad Microsoft Azure: replicación síncrona y conmutación por error SafeKit](</es/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Instalación de la solución mirror SafeKit/Azure en Windows y Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuración del balanceador de carga de Microsoft Azure {#configuration-of-the-microsoft-azure-load-balancer}

El balanceador de carga debe configurarse si se desea implementar una dirección IP virtual.  
Y el balanceador de carga debe configurarse para enviar periódicamente paquetes de estado a los nodos.  
Para ello, SafeKit proporciona una comprobación de estado que se ejecuta dentro de los nodos y que

  * devuelve OK cuando el estado del módulo mirror es PRIM (verde) o ALONE (verde)
  * devuelve NO ENCONTRADO en todos los demás estados


Debe configurar el balanceador de carga Microsoft Azure con:

  * Protocolo HTTP
  * puerto 9010, el puerto del servidor web SafeKit
  * URL /var/modules/mirror/ready.txt (si mirror es el nombre del módulo que implementará más adelante)


Para obtener más información, consulte [la configuración del balanceador de carga de Microsoft Azure](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ No configure una dirección IP virtual en el paso 4 de la configuración paso a paso que se muestra a continuación. La dirección IP virtual ya está configurada en el balanceador de carga Microsoft Azure. La configuración de una IP virtual en el paso 4 solo es útil para la configuración local.

### Configuración de la seguridad de la red de Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

La seguridad de la red debe configurarse para habilitar las comunicaciones de los siguientes protocolos y puertos:

  * UDP - 4800 para el servicio safeadmin (entre nodos SafeKit)
  * UDP - 8888 para el heartbeat del módulo (entre los nodos SafeKit)
  * TCP – 5600 para el módulo de replicación de archivos en tiempo real (entre nodos SafeKit)
  * TCP – 9010 para la comprobación del estado del balanceador de carga y para la consola web SafeKit que se ejecuta en el modo http
  * TCP – 9001 para configurar el modo https para la consola
  * TCP – 9453 para la consola web SafeKit que se ejecuta en modo https



{{%  insert-safekit-installation-package-windows-es app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-es app="" mod="mirror"  %}}
 

Nota: el módulo genérico **mirror.safe** que va a configurar se entrega dentro del paquete.

## Configuración paso a paso de la solución mirror SafeKit/Azure {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-es app="Windows" mod="mirror"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}