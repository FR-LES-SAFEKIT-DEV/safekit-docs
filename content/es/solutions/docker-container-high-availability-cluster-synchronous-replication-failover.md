---
title: "Alta disponibilidad de Docker sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "Alta disponibilidad de Docker con SafeKit: replicación síncrona de volúmenes y conmutación automática de contenedores en 2 servidores, sin Kubernetes, Swarm ni SAN."
category: "solutions"
lang: "es"
topics: "Cómo funciona el clúster mirror de SafeKit sin SAN con Docker, Qué protege SafeKit en una implementación de Docker, Cómo configurar el módulo mirror.safe para Docker, ¿Cómo funciona el clúster mirror de SafeKit para Docker?, Comparación: SafeKit y los orquestadores de contenedores (Kubernetes/Docker Swarm/Nomad), Comparación: clúster SafeKit sin SAN frente a la HA tradicional de Docker, Comparación: SafeKit frente a la HA de Linux de código abierto (Pacemaker/Corosync/DRBD), Cuándo SafeKit no es la opción adecuada para Docker, Preguntas frecuentes: ¿cómo implementa SafeKit la alta disponibilidad para Docker?, Páginas relacionadas"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, what-safekit-protects-docker, docker-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-docker-ha, related-pages"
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
schemaApplications: ["Docker"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidad de Docker sin pérdida de datos {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad de Docker con SafeKit: una alternativa sencilla a Kubernetes, con replicación síncrona, failover y activo-activo en 2 servidores.

</div>

![Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Clúster Docker activo-activo de SafeKit: el contenedor 1 es primario en el servidor 1 y el contenedor 2 en el servidor 2, cada uno replicado en tiempo real en el otro servidor](/images/es/safekit-docker-active-active-720-720.svg "w:512")

**Alta disponibilidad para contenedores Docker con la arquitectura sin SAN de SafeKit.**

Puede ejecutar varios contenedores en el mismo clúster de 2 nodos. Despliegue el módulo **mirror.safe** varias veces con nombres diferentes, un módulo por cada contenedor o grupo de contenedores. Cada módulo tiene su propia dirección IP virtual, sus propios directorios replicados y sus propios scripts de reinicio.

Cada módulo replica los datos de su contenedor en tiempo real y realiza el failover de forma independiente. El contenedor 1 puede ejecutarse en el servidor 1 mientras el contenedor 2 se ejecuta en el servidor 2: ambos servidores están activos y se reparten la carga. Es un **clúster activo-activo**. Si un servidor falla, el otro servidor ejecuta todos los contenedores.

Con la consola web de SafeKit, puede mover cada módulo de un servidor a otro para equilibrar la carga. Dimensione cada servidor para que pueda ejecutar solo todos los contenedores después de un failover. Un clúster puede ejecutar hasta 32 módulos mirror.

Es una alternativa sencilla a **Kubernetes** para sitios con dos servidores. Tiene límites claros: el reparto de carga es estático (usted decide qué servidor ejecuta cada contenedor), el clúster solo tiene 2 nodos y no hay planificación ni escalado automático de contenedores. A cambio, es mucho más sencilla de desplegar y de operar: no hay plano de control, ni quórum etcd de 3 nodos, ni Ingress o capa de almacenamiento distribuido que gestionar. Si necesita Kubernetes en dos servidores, consulte [alta disponibilidad de Kubernetes K3s con solo dos nodos](</es/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Cómo funciona el clúster mirror de SafeKit sin SAN con Docker {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

SafeKit es una solución de alta disponibilidad sencilla para contenedores. Está diseñada para las organizaciones que consideran **Kubernetes** demasiado pesado o complejo para cargas de trabajo locales o en el edge.

**SafeKit** ofrece un **clúster de alta disponibilidad de 2 nodos para Docker** en Linux, en un solo software. Sustituye la compleja pila HA de Linux que usted mismo debe construir: **Corosync** para la pertenencia de los nodos, **Pacemaker** para la gestión de recursos y **DRBD** para la replicación a nivel de bloque.

SafeKit utiliza replicación síncrona en tiempo real y una **dirección IP virtual conmutada automáticamente**. El resultado es un **clúster sin SAN**: no se necesita un costoso almacenamiento compartido. Los clientes se reconectan de forma transparente, la conmutación es rápida y automática, y **no hay pérdida de datos (RPO=0)**.

  * ✅ **Alternativa a Kubernetes:** alta disponibilidad para contenedores sin la red (Ingress, balanceadores de carga) ni la orquestación de Kubernetes.
  * ✅ **Arquitectura sencilla:** un solo software sustituye a Corosync, Pacemaker y DRBD.
  * ✅ **Sin almacenamiento compartido:** arquitectura sin SAN con discos locales y replicación a nivel de byte.
  * ✅ **Conmutación automática de la IP virtual (VIP):** los clientes se reconectan de forma transparente tras una conmutación.
  * ✅ **Replicación síncrona:** sin pérdida de datos (RPO=0) entre los dos nodos.
  * ✅ **Conmutación y failback automáticos:** la aplicación se reinicia rápidamente en el otro nodo, sin scripts manuales.



<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Guía de instalación rápida de HA para Docker ></a>

## Qué protege SafeKit en una implementación de Docker {#what-safekit-protects-docker}

Docker Engine está instalado y en ejecución en ambos servidores. SafeKit no replica Docker en sí. Solo replica los **datos persistentes** de sus contenedores:

  * los **volúmenes Docker** que utilizan los contenedores, en `/var/lib/docker/volumes/<volume>/_data` por defecto,
  * las **carpetas del host** montadas en los contenedores (bind mounts),
  * opcionalmente, su **archivo Compose** y sus archivos de configuración, si los guarda en una carpeta replicada.

No replique toda la carpeta `/var/lib/docker`: contiene el estado de Docker Engine, que se ejecuta en ambos servidores.

Las **imágenes** de los contenedores no se replican. Descárguelas (pull) en ambos servidores, desde el mismo registro y con las mismas etiquetas (tags). Cree los contenedores en ambos servidores sin iniciarlos, por ejemplo con `docker compose up --no-start` o `docker create`.

Los clientes se conectan a la aplicación a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección en el otro servidor.

## Cómo configurar el módulo mirror.safe para Docker {#docker-mirror-safe-configuration}

Docker utiliza el módulo genérico **mirror.safe**, incluido con SafeKit. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Valor para Docker |
|---|---|
| Dirección IP virtual | La dirección que utilizan los clientes. Publique los puertos de los contenedores en todas las direcciones del host (el comportamiento por defecto de `-p 8080:80`), para que el contenedor responda en la dirección IP virtual. |
| Carpetas replicadas | Las carpetas `_data` de los volúmenes Docker (`docker volume inspect <volume>` da la ruta) y las carpetas del host montadas con bind mount. |
| Script `start_prim` | Inicia los contenedores, por ejemplo `docker compose -f /opt/app/compose.yaml start` o `docker start <container>`. |
| Script `stop_prim` | Los detiene, por ejemplo `docker compose -f /opt/app/compose.yaml stop` o `docker stop <container>`. |
| Política de reinicio | Utilice la política de reinicio `no` (la predeterminada) para estos contenedores. Docker no debe iniciarlos en el arranque: es SafeKit quien los inicia, solo en el servidor primario. |
| Docker Engine | El servicio `docker` permanece habilitado y en ejecución en ambos servidores. No forma parte de la conmutación por error. |

SafeKit ejecuta `start_prim` en el servidor primario y `stop_prim` antes de una conmutación automática o manual. Puede poner cualquier comando en estos scripts, por ejemplo para iniciar varios contenedores en un orden determinado.

### Proteger la aplicación que se ejecuta en los contenedores {#docker-application-checkers}

  * **Un módulo por aplicación:** coloque los contenedores de una misma aplicación (por ejemplo, un servidor web y su base de datos) en el mismo módulo, con sus volúmenes. SafeKit los inicia, los detiene y los conmuta juntos.
  * **Checkers de la aplicación:** añada un checker TCP en la dirección IP virtual y el puerto de la aplicación, o un checker personalizado: un script que pruebe la aplicación, por ejemplo con una petición HTTP o una consulta SQL, o que compruebe con `docker ps` que el contenedor está en ejecución. Cuando un checker detecta un fallo, SafeKit reinicia los contenedores en el mismo servidor o los conmuta al otro servidor.

## ¿Cómo funciona el clúster mirror de SafeKit para Docker? {#safekit-mirror-cluster}

  1. **Funcionamiento normal:** los contenedores se ejecutan en el servidor primario. SafeKit replica en tiempo real y de forma síncrona cada escritura en sus volúmenes y carpetas hacia el servidor secundario (RPO = 0).
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si un checker detecta un fallo de la aplicación, SafeKit primero reinicia los contenedores en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual y ejecuta `start_prim`. Los contenedores se inician a partir de sus volúmenes actualizados.
  4. **Recuperación:** las aplicaciones de los contenedores se inician como tras un corte de corriente. Como cada escritura se replicó de forma síncrona, no se pierde ningún dato confirmado.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. Los contenedores siguen funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de inicio de los contenedores.

Para más información sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Comparación: SafeKit y los orquestadores de contenedores (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterio | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Número mínimo de nodos para HA | 2 | 3 nodos de plano de control (quórum etcd) | 3 managers (quórum Raft) | 3 servidores (quórum Raft)  
Replicación de datos persistentes | Integrada: replicación síncrona | Capa de almacenamiento separada: SAN/NAS o almacenamiento distribuido (CSI) | Almacenamiento externo (plugins de volumen o CSI) | Almacenamiento externo (plugins CSI)  
Reparto de carga | Estático: usted elige el servidor de cada contenedor | Planificación y escalado automáticos | Planificación automática de servicios replicados | Planificación automática  
Despliegue y operación | Sencillo: un solo producto y una consola web | Complejo: plano de control, red y almacenamiento que gestionar | Más sencillo que Kubernetes | Más sencillo que Kubernetes  

Kubernetes es una marca registrada de The Linux Foundation. Docker y Docker Swarm son marcas de Docker, Inc. HashiCorp y Nomad son marcas de HashiCorp, Inc. DRBD es una marca registrada de LINBIT.

## Comparación: clúster SafeKit sin SAN frente a la HA tradicional de Docker {#safekit-docker-comparison}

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

## Cuándo SafeKit no es la opción adecuada para Docker {#safekit-ha-limitations}

  * **Necesita planificación automática, escalado o más de dos nodos:** utilice un orquestador como Kubernetes o Docker Swarm. Con SafeKit, usted elige qué servidor ejecuta cada grupo de contenedores.
  * **Los contenedores no tienen estado:** si no guardan ningún dato, pueden bastar varias instancias detrás de un balanceador de carga. SafeKit también ofrece [clústeres farm](/es/architectures/network-load-balancing-cluster/) con balanceo de carga para aplicaciones sin estado.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **Los volúmenes de datos son muy grandes o contienen millones de archivos:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s. También tarda más a partir de aproximadamente 1.000.000 de archivos.
  * **Necesita más de 32 módulos independientes:** un clúster SafeKit ejecuta como máximo 32 módulos mirror.

Consulte todas las limitaciones en la [guía de instalación rápida de Docker](/es/quick-install/safekit-quick-installation-guide-with-docker/#safekit-ha-limitations).

## Preguntas frecuentes: ¿cómo implementa SafeKit la alta disponibilidad para Docker? {#how-safekit-implements-docker-ha}

### ¿Cómo lograr la alta disponibilidad de Docker en dos servidores? {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

**SafeKit** ofrece alta disponibilidad entre dos servidores redundantes, sin disco compartido. Usted configura la **replicación en tiempo real** de los directorios que contienen los datos persistentes de los contenedores. Si un servidor falla, SafeKit conmuta automáticamente y reinicia los contenedores en el otro servidor en pocos segundos.

### ¿Cómo funciona la conmutación automática de red para los contenedores Docker? {#how-does-automatic-network-failover-work-for-docker-containers}

SafeKit utiliza una **dirección IP virtual (VIP) conmutada automáticamente**. Los clientes se conectan a esta dirección única. Si el servidor primario falla, SafeKit mueve la IP virtual al otro servidor con un **ARP gratuito**. Los clientes se reconectan entonces de forma transparente a la misma dirección IP, en el servidor donde se ha reiniciado la aplicación.

### ¿Qué es un clúster «sin SAN» para Docker? {#what-is-a-sanless-cluster-for-docker}

Un **clúster sin SAN** ofrece alta disponibilidad sin una costosa red de área de almacenamiento (SAN) ni almacenamiento conectado a la red (NAS). **SafeKit** utiliza la **replicación síncrona** para copiar los datos entre los discos locales de los dos servidores. El almacenamiento compartido deja de ser un punto único de fallo, y el **objetivo de punto de recuperación (RPO) es cero**: no se pierde ningún dato durante una conmutación.

### ¿Es posible configurar un clúster Docker sin conocimientos de Kubernetes? {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

Sí. Este artículo explica cómo [configurar rápidamente un clúster Docker](</es/quick-install/safekit-quick-installation-guide-with-docker/>) sin conocimientos de clústeres y sin Kubernetes. Los **scripts de reinicio** de SafeKit inician y detienen los contenedores automáticamente. Esta solución es mucho más sencilla de implementar y mantener que Kubernetes.

### ¿En qué se diferencia la replicación de SafeKit de las soluciones a nivel de bloque como DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

La mayoría de las soluciones sin SAN, como DRBD, utilizan la **replicación a nivel de bloque**. **SafeKit** utiliza la **replicación a nivel de archivo**. Es transparente para la aplicación: no es necesario mover los datos a un nuevo volumen de disco replicado. Basta con configurar las carpetas existentes de la aplicación que se deben replicar, incluso en el **disco del sistema**. La alta disponibilidad se implementa donde la aplicación ya está instalada, sin reconfigurar los discos y sin modificar la aplicación.

### ¿Puede SafeKit ofrecer alta disponibilidad para otras aplicaciones? {#can-safekit-provide-high-availability-for-applications-beyond-docker}

Sí. **SafeKit** es un software de alta disponibilidad genérico para **Windows y Linux**. Ofrece **replicación en tiempo real y conmutación automática** para cualquier directorio, servicio o base de datos. Admite muchas tecnologías: **máquinas virtuales Hyper-V y KVM**, **Docker**, **K3s** y **aplicaciones en la nube**. SafeKit protege las cargas de trabajo críticas en cualquier entorno de TI, sin hardware especial.

### ¿Puedo ejecutar varios contenedores Docker en un clúster activo-activo? {#can-i-run-several-docker-containers-in-an-active-active-cluster}

Sí. Despliegue un módulo **mirror.safe** por cada contenedor, con un nombre diferente. Cada módulo replica y reinicia su contenedor de forma independiente, con su propia dirección IP virtual. Algunos contenedores se ejecutan en el servidor 1 y otros en el servidor 2, por lo que ambos servidores están activos. Con la consola de SafeKit, puede mover cada contenedor de un servidor a otro para equilibrar la carga.

### ¿Qué datos de Docker se deben replicar? {#docker-which-data-to-replicate}

Solo los datos persistentes de los contenedores: las carpetas `_data` de sus volúmenes Docker y las carpetas del host montadas en ellos. Las imágenes, las definiciones de los contenedores y el estado de Docker Engine permanecen en cada servidor.

### ¿Puedo usar Docker Compose? {#docker-compose}

Sí. Cree la aplicación en ambos servidores con `docker compose up --no-start`. Después, ponga `docker compose start` en `start_prim` y `docker compose stop` en `stop_prim`. Replique los volúmenes del archivo Compose.

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Docker (mirror.safe)](/es/quick-install/safekit-quick-installation-guide-with-docker/)
  * [Alta disponibilidad de Podman](/es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Alta disponibilidad de Kubernetes K3s con dos nodos](/es/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de KVM](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}
