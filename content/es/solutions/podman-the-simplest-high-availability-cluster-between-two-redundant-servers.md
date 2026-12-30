---
title: "Alta disponibilidad de Podman sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Alta disponibilidad de Podman con SafeKit: replicación síncrona de los datos de los contenedores y conmutación automática entre dos servidores Linux, sin SAN."
category: "solutions"
lang: "es"
topics: "Cómo funciona el clúster mirror de SafeKit sin SAN con Podman, ¿Cómo funciona el clúster mirror de SafeKit para Podman?, Limitaciones de la alta disponibilidad de SafeKit, Comparación: SafeKit y los orquestadores de contenedores (Kubernetes/Docker Swarm/Nomad), Comparación: clúster SafeKit sin SAN frente a la HA tradicional de Podman, Comparación: SafeKit frente a la HA de Linux de código abierto (Pacemaker/Corosync/DRBD), Resumen de la alta disponibilidad de Podman, Preguntas frecuentes: ¿cómo implementa SafeKit la alta disponibilidad para Podman?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidad de Podman sin pérdida de datos {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad de Podman con SafeKit: replicación síncrona de los datos de los contenedores y conmutación automática entre dos servidores Linux, sin SAN.

</div>

![Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Clúster Podman activo-activo de SafeKit: el contenedor 1 es primario en el servidor 1 y el contenedor 2 en el servidor 2, cada uno replicado en tiempo real en el otro servidor](/images/es/safekit-podman-active-active-720-720.svg "w:512")

**Alta disponibilidad para contenedores Podman con la arquitectura sin SAN de SafeKit.**

Puede ejecutar varios contenedores en el mismo clúster de 2 nodos. Despliegue el módulo **mirror.safe** varias veces con nombres diferentes, un módulo por cada contenedor o grupo de contenedores. Cada módulo tiene su propia dirección IP virtual, sus propios directorios replicados y sus propios scripts de reinicio.

Cada módulo replica los datos de su contenedor en tiempo real y realiza el failover de forma independiente. El contenedor 1 puede ejecutarse en el servidor 1 mientras el contenedor 2 se ejecuta en el servidor 2: ambos servidores están activos y se reparten la carga. Es un **clúster activo-activo**. Si un servidor falla, el otro servidor ejecuta todos los contenedores.

Con la consola web de SafeKit, puede mover cada módulo de un servidor a otro para equilibrar la carga. Dimensione cada servidor para que pueda ejecutar solo todos los contenedores después de un failover. Un clúster puede ejecutar hasta 32 módulos mirror.

Es una alternativa sencilla a **Kubernetes** para sitios con dos servidores. Tiene límites claros: el reparto de carga es estático (usted decide qué servidor ejecuta cada contenedor), el clúster solo tiene 2 nodos y no hay planificación ni escalado automático de contenedores. A cambio, es mucho más sencilla de desplegar y de operar: no hay plano de control, ni quórum etcd de 3 nodos, ni Ingress o capa de almacenamiento distribuido que gestionar. Si necesita Kubernetes en dos servidores, consulte [alta disponibilidad de Kubernetes K3s con solo dos nodos](</es/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Cómo funciona el clúster mirror de SafeKit sin SAN con Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit es una solución de alta disponibilidad sencilla para contenedores. Está diseñada para las organizaciones que consideran **Kubernetes** demasiado pesado o complejo para cargas de trabajo locales o en el edge.

**SafeKit** ofrece un **clúster de alta disponibilidad de 2 nodos para Podman** en Linux, en un solo software. Sustituye la compleja pila HA de Linux que usted mismo debe construir: **Corosync** para la pertenencia de los nodos, **Pacemaker** para la gestión de recursos y **DRBD** para la replicación a nivel de bloque.

SafeKit utiliza replicación síncrona en tiempo real y una **dirección IP virtual conmutada automáticamente**. El resultado es un **clúster sin SAN**: no se necesita un costoso almacenamiento compartido. Los clientes se reconectan de forma transparente, la conmutación es rápida y automática, y **no hay pérdida de datos (RPO=0)**.

  * ✅ **Alternativa a Kubernetes:** alta disponibilidad para contenedores sin la red (Ingress, balanceadores de carga) ni la orquestación de Kubernetes.
  * ✅ **Arquitectura sencilla:** un solo software sustituye a Corosync, Pacemaker y DRBD.
  * ✅ **Sin almacenamiento compartido:** arquitectura sin SAN con discos locales y replicación a nivel de byte.
  * ✅ **Conmutación automática de la IP virtual (VIP):** los clientes se reconectan de forma transparente tras una conmutación.
  * ✅ **Replicación síncrona:** sin pérdida de datos (RPO=0) entre los dos nodos.
  * ✅ **Conmutación y failback automáticos:** la aplicación se reinicia rápidamente en el otro nodo, sin scripts manuales.



<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Guía de instalación rápida de HA para Podman ></a>

{{%  insert-safekit-mirror-es app="Podman"  %}}

{{%  insert-safekit-usage-es  %}}
 

## Comparación: SafeKit y los orquestadores de contenedores (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterio | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Número mínimo de nodos para HA | 2 | 3 nodos de plano de control (quórum etcd) | 3 managers (quórum Raft) | 3 servidores (quórum Raft)  
Replicación de datos persistentes | Integrada: replicación síncrona | Capa de almacenamiento separada: SAN/NAS o almacenamiento distribuido (CSI) | Almacenamiento externo (plugins de volumen o CSI) | Almacenamiento externo (plugins CSI)  
Reparto de carga | Estático: usted elige el servidor de cada contenedor | Planificación y escalado automáticos | Planificación automática de servicios replicados | Planificación automática  
Despliegue y operación | Sencillo: un solo producto y una consola web | Complejo: plano de control, red y almacenamiento que gestionar | Más sencillo que Kubernetes | Más sencillo que Kubernetes  

Kubernetes es una marca registrada de The Linux Foundation. Docker y Docker Swarm son marcas de Docker, Inc. HashiCorp y Nomad son marcas de HashiCorp, Inc. DRBD es una marca registrada de LINBIT.

## Comparación: clúster SafeKit sin SAN frente a la HA tradicional de Podman {#safekit-podman-comparison}

Característica | HA tradicional (Kubernetes / almacenamiento compartido) | SafeKit (mirror sin SAN)  
---|---|---  
Arquitectura de almacenamiento | Requiere un costoso **SAN o NAS** (disco compartido) | Sin recursos compartidos: solo discos locales  
Tipo de replicación | A menudo a nivel de bloque (compleja de configurar) | Replicación de archivos a nivel de byte (transparente)  
Coherencia de los datos | Depende de la fiabilidad del almacenamiento externo | Replicación síncrona (RPO=0)  
Configuración de red | Compleja (balanceadores de carga, Ingress, etc.) | Conmutación automática de la IP virtual (VIP)  
Conocimientos necesarios | Experto (especialistas en Kubernetes y clústeres) | Sencillo: no se requieren conocimientos especiales  
Failback | Resincronización manual o compleja | Resincronización automática de los datos modificados  
  
## Comparación: SafeKit frente a la HA de Linux de código abierto (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Característica | Pila HA de Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror sin SAN)  
---|---|---  
Arquitectura | Modular: 3 o más herramientas y módulos del kernel distintos que gestionar. | Todo en uno: un solo software para la replicación y la conmutación.  
Nivel de replicación | Nivel de bloque (DRBD): replica toda la partición o el volumen de disco. | Nivel de byte (SafeKit): replica solo los datos modificados dentro de los archivos.  
Configuración | Compleja: se necesita experiencia en línea de comandos para programar restricciones de orden (IP virtual, montajes), scripts de recuperación y reglas de quórum/fencing. | Sencilla: consola web y módulos de aplicación listos para usar.  
Fencing (STONITH) | Obligatorio para evitar la corrupción de datos: STONITH (Shoot The Other Node In The Head) apaga o reinicia el servidor averiado mediante un dispositivo de fencing, como la tarjeta de gestión del servidor (IPMI/iDRAC/iLO), un watchdog con SBD o una API de la nube. | Por software: [resolución del split brain sin hardware adicional.](</es/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual y técnico: riesgo de divergencia de datos o de split brain durante la resincronización. | Automático y transparente: resincronización en segundo plano y failback seguro.  
Mantenimiento | Se necesitan conocimientos especializados para actualizar y diagnosticar cada componente. | Fácil de mantener por los administradores de sistemas con la consola web.  
  
## Resumen de la alta disponibilidad de Podman {#podman-ha-summary-quick-installation-guide}

**SafeKit** ofrece un **clúster HA sencillo de 2 nodos para Podman**. Es una **alternativa ligera a Kubernetes** para cargas de trabajo críticas. Sustituye la compleja pila **Corosync, Pacemaker y DRBD** y no requiere un costoso almacenamiento compartido **SAN/NAS**.

Con la **replicación síncrona en tiempo real** y la **conmutación automática de la IP virtual (VIP)**, SafeKit garantiza **ninguna pérdida de datos (RPO=0)** y una recuperación transparente de la aplicación. Es la solución adecuada para las organizaciones que necesitan **alta disponibilidad sin SAN** con poca configuración y administración.

## Preguntas frecuentes: ¿cómo implementa SafeKit la alta disponibilidad para Podman? {#how-safekit-implements-podman-ha}

### ¿Cómo lograr la alta disponibilidad de Podman en dos servidores? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** ofrece alta disponibilidad entre dos servidores redundantes, sin disco compartido. Usted configura la **replicación en tiempo real** de los directorios que contienen los datos persistentes de los contenedores. Si un servidor falla, SafeKit conmuta automáticamente y reinicia los contenedores en el otro servidor en pocos segundos.

### ¿Cómo funciona la conmutación automática de red para los contenedores Podman? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit utiliza una **dirección IP virtual (VIP) conmutada automáticamente**. Los clientes se conectan a esta dirección única. Si el servidor primario falla, SafeKit mueve la IP virtual al otro servidor con un **ARP gratuito**. Los clientes se reconectan entonces de forma transparente a la misma dirección IP, en el servidor donde se ha reiniciado la aplicación.

### ¿Qué es un clúster «sin SAN» para Podman? {#what-is-a-sanless-cluster-for-podman}

Un **clúster sin SAN** ofrece alta disponibilidad sin una costosa red de área de almacenamiento (SAN) ni almacenamiento conectado a la red (NAS). **SafeKit** utiliza la **replicación síncrona** para copiar los datos entre los discos locales de los dos servidores. El almacenamiento compartido deja de ser un punto único de fallo, y el **objetivo de punto de recuperación (RPO) es cero**: no se pierde ningún dato durante una conmutación.

### ¿Es posible configurar un clúster Podman sin conocimientos de Kubernetes? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Sí. Este artículo explica cómo [configurar rápidamente un clúster Podman](</es/quick-install/safekit-quick-installation-guide-with-podman/>) sin conocimientos de clústeres y sin Kubernetes. Los **scripts de reinicio** de SafeKit inician y detienen los contenedores automáticamente. Esta solución es mucho más sencilla de implementar y mantener que Kubernetes.

### ¿En qué se diferencia la replicación de SafeKit de las soluciones a nivel de bloque como DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

La mayoría de las soluciones sin SAN, como DRBD, utilizan la **replicación a nivel de bloque**. **SafeKit** utiliza la **replicación a nivel de archivo**. Es transparente para la aplicación: no es necesario mover los datos a un nuevo volumen de disco replicado. Basta con configurar las carpetas existentes de la aplicación que se deben replicar, incluso en el **disco del sistema**. La alta disponibilidad se implementa donde la aplicación ya está instalada, sin reconfigurar los discos y sin modificar la aplicación.

### ¿Puede SafeKit ofrecer alta disponibilidad para otras aplicaciones? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Sí. **SafeKit** es un software de alta disponibilidad genérico para **Windows y Linux**. Ofrece **replicación en tiempo real y conmutación automática** para cualquier directorio, servicio o base de datos. Admite muchas tecnologías: **máquinas virtuales Hyper-V y KVM**, **Podman**, **K3s** y **aplicaciones en la nube**. SafeKit protege las cargas de trabajo críticas en cualquier entorno de TI, sin hardware especial.

### ¿Puedo ejecutar varios contenedores Podman en un clúster activo-activo? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Sí. Despliegue un módulo **mirror.safe** por cada contenedor, con un nombre diferente. Cada módulo replica y reinicia su contenedor de forma independiente, con su propia dirección IP virtual. Algunos contenedores se ejecutan en el servidor 1 y otros en el servidor 2, por lo que ambos servidores están activos. Con la consola de SafeKit, puede mover cada contenedor de un servidor a otro para equilibrar la carga.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
