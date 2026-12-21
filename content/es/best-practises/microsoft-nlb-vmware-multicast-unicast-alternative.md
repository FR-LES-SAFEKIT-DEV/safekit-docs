---
title: "Equilibrio de carga Microsoft NLB y alternativa SafeKit"
canonical: "https://safekit.eviden.com/es/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "El equilibrio de carga Microsoft NLB puede requerir ajustes especiales de switches o routers. SafeKit no los necesita en la misma red de capa 2 y subred IP."
category: "best-practises"
lang: "es"
topics: "Modo multicast de Microsoft NLB, Multicast de Microsoft NLB con IGMP, Modo unicast de Microsoft NLB, Alternativa con SafeKit, ¿Cómo funciona el clúster farm de SafeKit para Windows?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB requiere que un administrador de red configure el router, mientras que el clúster farm de SafeKit distribuye el tráfico entre tres servidores sin configurar la red"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Equilibrio de carga Microsoft NLB y alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

El equilibrio de carga Microsoft NLB puede requerir ajustes especiales de switches o routers. SafeKit no los necesita en la misma red de capa 2 y subred IP.

</div>

![Microsoft NLB requiere que un administrador de red configure el router, mientras que el clúster farm de SafeKit distribuye el tráfico entre tres servidores sin configurar la red](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisitos de configuración de red de Microsoft NLB frente al equilibrio de carga SafeKit en la misma red de capa 2](/images/es/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) distribuye el tráfico entrante entre servidores Windows mediante una dirección IP virtual compartida. Admite tres modos de funcionamiento: **unicast**, **multicast** y **multicast con IGMP**. Cada modo tiene requisitos de red diferentes, tanto en servidores físicos como virtuales. Según el modo y la infraestructura de red, NLB requiere una configuración especial de switches o routers. En cambio, SafeKit no requiere ninguna configuración especial de switches o routers, siempre que todos los servidores del clúster compartan la misma red de capa 2 y subred IP.

## Modo multicast de Microsoft NLB {#microsoft-nlb-multicast-mode}

En modo multicast, NLB asocia la dirección IP virtual del clúster con una dirección MAC multicast. Cada servidor conserva la dirección MAC de su propio adaptador de red.

La infraestructura de red debe configurarse para entregar el tráfico a todos los nodos del clúster:

  * **Entrada ARP estática:** en el router o switch de capa 3 que enruta el tráfico hacia la dirección IP virtual, asocie esa dirección IP con la dirección MAC multicast de NLB.
  * **Entradas estáticas de reenvío MAC:** en los switches, asocie la dirección MAC multicast con los puertos que conducen a los nodos del clúster. Para servidores virtuales, incluya los enlaces ascendentes de los hipervisores correspondientes.

Las entradas ARP asocian direcciones IP con direcciones MAC; las entradas de reenvío MAC asocian direcciones MAC con puertos de switch. Son ajustes diferentes. Sin una configuración adecuada, los switches pueden inundar puertos innecesarios con tráfico o descartar paquetes.

## Multicast de Microsoft NLB con IGMP {#microsoft-nlb-igmp-multicast-mode}

En modo multicast con IGMP, los nodos NLB anuncian su pertenencia a un grupo multicast. Los switches con **IGMP snooping** pueden usar estos anuncios para identificar los puertos que necesitan el tráfico del clúster, en lugar de depender de entradas estáticas de reenvío MAC configuradas manualmente.

Este modo requiere equipos de red compatibles y un entorno IGMP correctamente configurado. No elimina automáticamente todos los requisitos de ARP o enrutamiento: consulte las recomendaciones del fabricante de los switches y routers.

## Modo unicast de Microsoft NLB {#microsoft-nlb-unicast-mode}

En modo unicast, NLB sustituye la dirección MAC de cada adaptador de red orientado al clúster por una dirección MAC común al clúster.

Este modo es sencillo de configurar, pero los switches no pueden aprender un único puerto de destino para el tráfico del clúster de la forma habitual. Por ello, pueden reenviar ese tráfico a varios puertos. Esta **inundación unicast (unicast flooding)** puede consumir ancho de banda fuera del clúster. Una VLAN dedicada puede limitar su impacto.

En entornos virtuales, el switch virtual también debe admitir el comportamiento de las direcciones MAC que requiere NLB. Los ajustes adicionales dependen del hipervisor; por ejemplo, Hyper-V requiere suplantación de direcciones MAC para esta configuración.

Para conocer los requisitos de los tres modos, consulte la documentación de Microsoft [Configurar la infraestructura de red para admitir el modo de funcionamiento de NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternativa con SafeKit {#alternative-with-safekit}

SafeKit proporciona equilibrio de carga de red por software y conmutación por error automática mediante una [dirección IP virtual](</es/best-practises/how-a-virtual-ip-address-works/>). La aplicación se ejecuta en varios servidores, cuyos filtros de red distribuyen las conexiones entrantes.

A diferencia del modo multicast de Microsoft NLB, SafeKit no requiere configuración multicast ni entradas ARP estáticas para el clúster. Esto simplifica la implementación en infraestructuras físicas y virtuales compatibles.

SafeKit requiere que todos los servidores del clúster estén en la misma red de capa 2 y subred IP: una LAN, o una VLAN extendida entre sitios remotos. No requiere ninguna configuración especial de switches o routers.

Consulte [Probar la dirección IP virtual de un clúster farm de SafeKit](</es/best-practises/test-load-balancing-vip-farm/>) para verificar la distribución de conexiones y el redireccionamiento de la IP virtual cuando cambia el servidor distribuidor.

{{%  insert-safekit-farm-es app="Windows"  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}