---
title: "Equilibrio de carga Microsoft NLB y alternativa SafeKit"
canonical: "https://safekit.eviden.com/es/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB está obsoleto: SafeKit frente a SLB, HAProxy, NGINX, Keepalived y equilibradores de carga de hardware, sin ajustes en los switches."
category: "best-practises"
lang: "es"
topics: "Modo multicast de Microsoft NLB, Multicast de Microsoft NLB con IGMP, Modo unicast de Microsoft NLB, Alternativa con SafeKit, Comparación de soluciones de equilibrio de carga, ¿Cómo funciona el clúster farm de SafeKit para Windows?, FAQ: alternativas a Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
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
schemaFaq: [{"question": "Microsoft NLB está obsoleto: ¿cuáles son las alternativas?", "answer": "**Microsoft sugiere Software Load Balancer (SLB), que requiere una infraestructura Software Defined Networking (SDN).** NLB está obsoleto en Windows Server: sigue incluido y es compatible, pero ya no se desarrolla y podría eliminarse en una versión futura. Otras alternativas colocan una capa de equilibrio de carga dedicada delante de los servidores: proxies inversos HAProxy o NGINX o Linux Virtual Server, con Keepalived para la dirección IP virtual, equilibradores de carga de hardware o equilibradores de carga en la nube. SafeKit conserva la arquitectura de NLB: filtros de red en los servidores de aplicaciones se reparten el tráfico de una dirección IP virtual, sin servidor de equilibrio de carga adicional y sin configuración especial de switches o routers en una misma red de capa 2 y subred IP. SafeKit funciona en Windows y Linux y también reinicia la aplicación cuando detecta un fallo."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Equilibrio de carga Microsoft NLB y alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

El equilibrio de carga Microsoft NLB puede requerir ajustes especiales de switches o routers. SafeKit no los necesita en la misma red de capa 2 y subred IP. Con SafeKit, como con Microsoft NLB, son los propios servidores de aplicaciones los que se reparten el tráfico de la dirección IP virtual: no se necesita ningún servidor de equilibrio de carga adicional.

</div>

![Microsoft NLB requiere que un administrador de red configure el router, mientras que el clúster farm de SafeKit distribuye el tráfico entre tres servidores sin configurar la red](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisitos de configuración de red de Microsoft NLB frente al equilibrio de carga SafeKit en la misma red de capa 2](/images/es/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) distribuye el tráfico entrante entre servidores Windows mediante una dirección IP virtual compartida. Admite tres modos de funcionamiento: **unicast**, **multicast** y **multicast con IGMP**. Cada modo tiene requisitos de red diferentes, tanto en servidores físicos como virtuales. Según el modo y la infraestructura de red, NLB requiere una configuración especial de switches o routers. En cambio, SafeKit no requiere ninguna configuración especial de switches o routers, siempre que todos los servidores del clúster compartan la misma red de capa 2 y subred IP.

Microsoft ya no desarrolla NLB: figura como obsoleto en [Características eliminadas o que ya no se desarrollan en Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>), con Software Load Balancer (SLB) para Software Defined Networking (SDN) como alternativa sugerida. Una característica obsoleta sigue incluida en Windows Server y sigue siendo compatible, pero podría eliminarse en una versión futura.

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

## Comparación de soluciones de equilibrio de carga {#load-balancing-solutions-compared}

Microsoft NLB y SafeKit reparten la carga en los propios servidores de aplicaciones. Las demás soluciones utilizan una capa de equilibrio de carga dedicada delante de los servidores de aplicaciones:

| Solución | Arquitectura | Requisitos principales |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Filtro de red en cada servidor de aplicaciones, solo Windows | Ajustes de switches o routers según el modo: entradas ARP y de reenvío MAC estáticas, IGMP snooping o inundación unicast. Obsoleto en Windows Server |
| Clúster farm de SafeKit | Filtro de red en cada servidor de aplicaciones, Windows y Linux | Servidores en una misma red de capa 2 y subred IP, sin configuración especial de switches o routers |
| Microsoft Software Load Balancer (SLB) | Máquinas virtuales multiplexoras (MUX) reciben el tráfico de la dirección IP virtual | Infraestructura SDN con Network Controller y routers que aprenden las direcciones IP virtuales de los MUX mediante BGP |
| HAProxy o NGINX con Keepalived | Servidores proxy inverso delante de los servidores de aplicaciones | Normalmente dos servidores de equilibrio de carga adicionales. Keepalived (VRRP) mueve la dirección IP virtual entre ellos |
| Linux Virtual Server (LVS/IPVS) con Keepalived | Equilibrio de carga de capa 4 en el núcleo Linux de servidores directores | Normalmente dos servidores directores, con Keepalived (VRRP) para la dirección IP virtual |
| Equilibradores de carga de hardware como F5 BIG-IP, NetScaler ADC o Kemp LoadMaster | Dispositivos dedicados, normalmente desplegados en pares redundantes | Consulte [Clustering de software vs. clustering de hardware](</es/best-practises/clustering-software-vs-hardware-clustering/>) |
| Equilibradores de carga en la nube como Azure Load Balancer o AWS Network Load Balancer | Servicio gestionado del proveedor de nube | Disponibles solo en la plataforma de nube correspondiente |


{{%  insert-safekit-farm-es app="Windows"  %}}

## FAQ: alternativas a Microsoft NLB {#faq-microsoft-nlb-alternatives}

### Microsoft NLB está obsoleto: ¿cuáles son las alternativas? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft sugiere Software Load Balancer (SLB), que requiere una infraestructura Software Defined Networking (SDN).** NLB está obsoleto en Windows Server: sigue incluido y es compatible, pero ya no se desarrolla y podría eliminarse en una versión futura. Otras alternativas colocan una capa de equilibrio de carga dedicada delante de los servidores: proxies inversos HAProxy o NGINX o Linux Virtual Server, con Keepalived para la dirección IP virtual, equilibradores de carga de hardware o equilibradores de carga en la nube. SafeKit conserva la arquitectura de NLB: filtros de red en los servidores de aplicaciones se reparten el tráfico de una dirección IP virtual, sin servidor de equilibrio de carga adicional y sin configuración especial de switches o routers en una misma red de capa 2 y subred IP. SafeKit funciona en Windows y Linux y también reinicia la aplicación cuando detecta un fallo.

Microsoft, Windows Server y Azure son marcas comerciales de Microsoft Corporation. HAProxy es una marca comercial de HAProxy Technologies, LLC. F5, BIG-IP y NGINX son marcas comerciales de F5, Inc. NetScaler es una marca comercial de Cloud Software Group, Inc. Progress, Kemp y LoadMaster son marcas comerciales de Progress Software Corporation. AWS es una marca comercial de Amazon.com, Inc. o sus filiales.

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}