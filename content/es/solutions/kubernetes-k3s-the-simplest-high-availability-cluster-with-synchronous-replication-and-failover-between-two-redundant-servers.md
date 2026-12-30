---
title: "Alta disponibilidad de Kubernetes K3s con solo dos nodos"
canonical: "https://safekit.eviden.com/es/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilidad de Kubernetes K3s en dos nodos con SafeKit: replicación síncrona y conmutación automática, sin almacenamiento externo ni quórum etcd."
category: "solutions"
lang: "es"
topics: "Alta disponibilidad sencilla para K3s: ¿por qué elegir SafeKit en lugar de MetalLB y Longhorn?, ¿Cómo funciona el clúster mirror de SafeKit con Kubernetes K3s?, Limitaciones de la alta disponibilidad de SafeKit, Comparación: SafeKit frente a la pila K3s estándar (MetalLB y Longhorn), Guía en vídeo: configuración de un clúster HA mirror de SafeKit, Preguntas frecuentes: ¿cómo implementa SafeKit un clúster de alta disponibilidad de Kubernetes K3s?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilidad de Kubernetes K3s con solo dos nodos {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad de Kubernetes K3s en dos nodos con SafeKit: replicación síncrona y conmutación automática, sin almacenamiento externo ni quórum etcd.

</div>

![Alta disponibilidad de contenedores con SafeKit: contenedores replicados en tiempo real entre dos servidores con conmutación automática](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Arquitectura de SafeKit para la alta disponibilidad de K3s con 2 nodos: IP virtual, replicación en tiempo real y conmutación automática](/images/es/safekit-mirror-k3s-1024.svg "w:512")

**Alta disponibilidad (HA) sin recursos compartidos para clústeres K3s de 2 nodos**

## Alta disponibilidad sencilla para K3s: ¿por qué elegir SafeKit en lugar de MetalLB y Longhorn? {#safekit-k3s-ha-introduction}

Los complementos de código abierto habituales para la alta disponibilidad de K3s (MetalLB o kube-vip para la IP virtual, Longhorn para el almacenamiento replicado) funcionan bien en grandes centros de datos, pero son complejos para sitios locales de 2 nodos. **SafeKit** sustituye estas herramientas de red y de almacenamiento separadas por un único motor de alta disponibilidad.

### ¿Por qué usar SafeKit para la alta disponibilidad (HA) de K3s con 2 nodos? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Verdadera alta disponibilidad con 2 nodos:** SafeKit ofrece redundancia completa con solo **2 nodos**. No necesita un tercer nodo para el quórum de _etcd_.
  * **Sin pérdida de datos (RPO=0):** la **replicación síncrona a nivel de byte** sustituye al pesado almacenamiento de bloques, con el rendimiento de los SSD locales.
  * **Replicación a nivel de archivo:** la replicación es transparente para la aplicación. SafeKit protege las bases de datos y todas las carpetas y datos relacionados. Usted replica las carpetas existentes donde están instaladas, incluso en el **disco del sistema**.
  * **IP virtual (VIP) integrada:** SafeKit gestiona la dirección IP del clúster a nivel de kernel. No necesita configurar **MetalLB**.
  * **Conmutación y failback automáticos:** si un nodo falla, el otro nodo toma el relevo de inmediato. Cuando el nodo averiado se repara, SafeKit **resincroniza los datos automáticamente**, sin intervención manual.
  * **Consumo mínimo de recursos:** SafeKit no necesita pods de almacenamiento (CSI/Longhorn) ni pods de red (CNI/MetalLB). Queda más RAM y CPU disponible para sus aplicaciones.
  * **Para generalistas de TI:** una **consola web sencilla** y scripts de implementación automática sustituyen al complejo **YAML de infraestructura** para la red y el almacenamiento. Usted se centra en sus aplicaciones.


<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Guía de instalación rápida de un clúster HA de Kubernetes ></a>

## ¿Cómo funciona el clúster mirror de SafeKit con Kubernetes K3s? {#safekit-mirror-cluster}

### ¿Cómo ofrece SafeKit la alta disponibilidad de K3s? {#safekit-k3s-architecture-table}

**Arquitectura y redundancia de un clúster K3s de 2 nodos con SafeKit**

Clúster K3s de 2 nodos | SafeKit PRIM (nodo primario) | SafeKit SECOND (nodo secundario)  
---|---|---  
Carga de trabajo | Los servicios master y agent de K3s están activos: gestionan el clúster y ejecutan los pods. | Los servicios master y agent de K3s también están activos: comparten la carga y ofrecen alta disponibilidad.  
Almacenamiento NFS y PV |  • Aloja la IP virtual y el puerto NFS<br>• Gestiona las exportaciones NFS activas<br>• Almacena los volúmenes persistentes (PV) de K3s  | Espejo síncrono: SafeKit replica todos los volúmenes persistentes en tiempo real, sin pérdida de datos.  
Base de datos de configuración |  • Aloja la IP virtual y el puerto MariaDB<br>• Gestiona la base de datos de configuración activa de K3s  | Replicación de la base de datos: la base de datos MariaDB se replica de forma síncrona, por lo que el estado del clúster se conserva en una conmutación.  
  
**Conmutación automática:** si el nodo primario falla, SafeKit mueve automáticamente las IP virtuales y los servicios de almacenamiento al nodo secundario. El clúster K3s sigue funcionando.

### Paso 1: replicación de archivos a nivel de byte en un clúster mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Este paso muestra la arquitectura de alta disponibilidad entre el **servidor 1 (PRIM)** y el **servidor 2 (SECOND)**. Ambos servidores ejecutan los componentes master y agent de K3s, como se muestra en la [tabla de arquitectura](#safekit-k3s-architecture-table).


![Replicación de archivos a nivel de byte en un clúster mirror de Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


La **IP virtual (VIP)**, el **almacenamiento persistente NFS** y **MariaDB** solo están activos en el servidor 1 (PRIM). Los masters de K3s de ambos nodos leen el estado del clúster a través de la IP virtual y el puerto MariaDB. SafeKit ofrece la [replicación síncrona](</es/best-practises/synchronous-replication-vs-asynchronous-replication/>) de MariaDB y de los archivos NFS persistentes: **no se pierde ningún dato (RPO=0)** tras un fallo.

Los masters de K3s reparten la carga entre ambos nodos (o más) comunicándose directamente con los agents de K3s. Los clientes externos se conectan a la [dirección IP virtual del clúster](</es/best-practises/how-a-virtual-ip-address-works/>) en el nodo PRIM. Con los mecanismos estándar de Kubernetes, el master de K3s envía el tráfico a los pods de los distintos nodos. Los pods también acceden a sus **volúmenes persistentes (PV)** en el servidor PRIM a través de la IP virtual y el puerto NFS.

### Paso 2: conmutación automática y continuidad del servicio {#step-2-automatic-failover-and-service-continuity}

Cuando el **servidor 1 (PRIM)** falla, el **servidor 2 (SECOND)** toma automáticamente el relevo del clúster.


![Conmutación en un clúster mirror de Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit detecta el fallo y mueve de inmediato la **dirección IP virtual** del clúster al servidor 2. Después inicia **MariaDB** y los **servicios NFS** locales. Gracias a la replicación síncrona del paso 1, todas las bases de datos MariaDB y los archivos de los volúmenes persistentes (PV) NFS ya están actualizados en el servidor 2: no se pierde ningún dato.

El estado del clúster se conserva, por lo que el **master de K3s** del servidor 2 sigue funcionando. Detecta que se ha perdido el agent del servidor 1 y vuelve a programar automáticamente los pods afectados en los agents de K3s restantes. El tiempo total de conmutación (RTO) es el tiempo de detección del fallo (30 segundos por defecto) más el tiempo que K3s necesita para iniciarse en el nodo secundario.

Mientras el servidor 1 está caído, MariaDB y NFS siguen funcionando en el servidor 2 y escriben los cambios solo de forma local.

### Paso 3: failback y reintegración automática {#step-3-failback-and-automatic-reintegration}

El **failback** se produce cuando el servidor 1 se reinicia tras corregir el problema. SafeKit resincroniza automáticamente los archivos de MariaDB y NFS, y copia solo los datos modificados en el servidor 2 durante la interrupción. La reintegración **no interrumpe el servicio**: el master y el agent de K3s siguen funcionando en el servidor 2.


![Resincronización automática y failback en un clúster mirror de K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit adapta el tiempo de recuperación a la forma en que se detuvo el servidor:

  * **Apagado limpio:** si SafeKit se detuvo normalmente en el servidor 1, solo se resincronizan las zonas modificadas dentro de los archivos, mediante **bitmaps de seguimiento de cambios**. La reintegración es muy rápida.
  * **Caída del sistema (por ejemplo, un corte de corriente):** si el servidor 1 se detuvo de forma anormal, los bitmaps no se usan, por seguridad. SafeKit resincroniza todos los archivos modificados después del último punto de sincronización, lo que garantiza la **integridad completa de los datos**.


### Paso 4: alta disponibilidad y distribución de la carga restablecidas {#step-4-restoring-high-availability-and-load-distribution}

Después de la reintegración, el clúster vuelve a estar en **modo espejo completo**, como en el paso 1. La alta disponibilidad se restablece: **MariaDB** y **NFS** siguen activos en el servidor 2, y SafeKit replica en tiempo real todos los cambios de archivos al servidor 1.


![Vuelta al funcionamiento normal en un clúster mirror de Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


El **master de K3s** y el **agent de K3s** se reinician automáticamente en el servidor 1. El planificador de Kubernetes vuelve a ver el servidor 1 como un nodo en buen estado y puede devolver pods para repartir la carga entre ambos servidores.

Si el administrador quiere que MariaDB y NFS vuelvan a ejecutarse en el servidor 1 (su rol PRIM original), puede iniciar manualmente un **cambio de rol** en la consola web en el momento adecuado, o automatizarlo en la configuración.

### ¿Cómo configurar un clúster mirror de SafeKit? {#safekit-mirror-cluster-configure}


![Consola web de SafeKit: configuración de un clúster mirror con redes de heartbeat, IP virtual y replicación de carpetas en tiempo real](/images/en/safekit-mirror-cluster-config.png "w:763")


La **consola web de SafeKit** le permite configurar la alta disponibilidad de sus aplicaciones críticas. En pocos pasos, configura un **clúster mirror de SafeKit**:

  * **Failover de la aplicación (pestaña Macros):** los servicios de la aplicación que se reinician automáticamente después de un fallo.
  * **Red(es) de heartbeat:** la ruta o rutas de red que los nodos usan para supervisarse mutuamente y decidir el failover.
  * **IP virtual:** la IP virtual (VIP) permite que los clientes se reconecten de forma transparente después de un failover.
  * **Replicación en tiempo real:** las carpetas críticas que se replican, con replicación síncrona a nivel de byte.
  * **Checkers:** supervisan la aplicación e inician una recuperación automática si falla un proceso.


El clúster SafeKit incluye un checker de split-brain que gestiona el aislamiento de red sin una tercera máquina testigo ni una red de heartbeat adicional. Más información sobre [heartbeat, failover y quórum en un clúster](</es/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### ¿Cómo supervisar un clúster mirror de SafeKit? {#safekit-mirror-cluster-monitoring}


![Consola web de SafeKit: supervisión en tiempo real de un clúster mirror de 2 nodos en los estados PRIM y SECOND con la replicación activa](/images/en/safekit-mirror-cluster-monitor.png "w:478")


La **consola de SafeKit** ofrece una vista única de su infraestructura de alta disponibilidad. Los administradores ven el **estado** del clúster y siguen la sincronización de datos en tiempo real.

En un clúster mirror de 2 nodos, la consola muestra el rol de cada servidor:

  * **PRIM (primario):** el nodo activo, que ejecuta la aplicación y tiene la IP virtual. Escribe en su disco local y replica en tiempo real al nodo secundario.
  * **SECOND (secundario):** el nodo en espera, que recibe las actualizaciones síncronas a nivel de byte. Está listo para tomar el relevo de inmediato si el primario falla.
  * **Estado ALONE:** indica que el clúster funciona en un solo nodo (por ejemplo, durante un mantenimiento o después de un fallo): la redundancia se pierde temporalmente.
  * **Progreso de la resincronización:** cuando un nodo que ha fallado vuelve, su estado es naranja mientras los datos se resincronizan en segundo plano, sin tiempo de inactividad.


La consola también permite **cambiar el rol primario con un clic** para un mantenimiento planificado, mientras los usuarios siguen trabajando.


{{%  insert-safekit-usage-es  %}}
 

## Comparación: SafeKit frente a la pila K3s estándar (MetalLB y Longhorn) {#safekit-k3s-ha-comparison}

**Comparación: SafeKit frente a la pila de código abierto estándar (MetalLB + Longhorn)**

Característica | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes estándar)  
---|---|---  
Arquitectura | Todo en uno: red, replicación y conmutación en un solo paquete. | Pila que debe construir usted mismo: varios paquetes separados (CNI, CSI, balanceador de carga).  
Hardware | Verdadera HA con 2 nodos: redundancia completa sin un tercer nodo testigo. | 3 nodos servidor con etcd integrado, o 2 nodos servidor con un almacén de datos externo que debe ser a su vez de alta disponibilidad. Longhorn mantiene 3 réplicas por defecto.  
Red (VIP) | Nativa: el sistema operativo gestiona la IP virtual, de forma transparente para K3s. | Compleja: MetalLB debe instalarse con una configuración L2 o BGP, con pods speaker que consumen CPU y RAM en cada nodo.  
Almacenamiento | Replicación síncrona a nivel de byte: replicación en tiempo real de las carpetas existentes, en discos del sistema estándar, con poca carga de CPU y de red. | Nivel de bloque: almacenamiento de bloques distribuido (Longhorn) con pods de almacenamiento, que consumen más recursos.  
Conmutación | Independiente: SafeKit se ejecuta fuera del runtime de contenedores. Supervisa directamente el sistema operativo y el hardware, por lo que la conmutación funciona incluso si el plano de control de Kubernetes o el motor de contenedores se bloquea. | Depende de la detección de nodos de Kubernetes: un nodo averiado pasa a NotReady tras aproximadamente 1 minuto, y los pods con un volumen Longhorn se reinician en otro nodo tras unos 5 a 7 minutos, con el parámetro de Longhorn "Pod Deletion Policy When Node is Down" o con una eliminación forzada manual.  
Administración | Sencilla: una sola consola web, sin necesidad de un experto en Kubernetes. | Especializada: requiere buenos conocimientos de YAML, Helm y los controladores de Kubernetes.  
  
**En resumen**, una pila estándar (MetalLB + Longhorn) es modular y adecuada para expertos en Kubernetes, pero la conmutación de la red y del almacenamiento depende de la detección de nodos de Kubernetes. **SafeKit** funciona como una capa independiente, fuera de Kubernetes: detecta un nodo averiado con sus propios heartbeats y conmuta la IP virtual, MariaDB y el almacenamiento NFS al otro nodo. La recuperación es automática y los datos siguen siendo coherentes, sin quórum de 3 nodos y sin configuración compleja.

SafeKit también tiene límites: el clúster solo tiene 2 nodos, y los volúmenes persistentes los sirve por NFS el nodo primario, por lo que los pods del nodo secundario acceden a ellos a través de la red.

Kubernetes es una marca registrada de The Linux Foundation.

## Guía en vídeo: configuración de un clúster HA mirror de SafeKit {#videoguide-safekit-mirror-cluster}

### Vídeo de SafeKit: clustering a nivel de aplicación (8:48) {#demo-mirror-ha-cluster}

Este vídeo muestra la alta disponibilidad de SafeKit para Microsoft SQL Server, pero también ofrece una buena visión general de cómo SafeKit protege K3s. SafeKit funciona de la misma manera para cualquier base de datos o aplicación crítica.

### Puntos destacados del vídeo {#video-highlights}

  1. 🎬 [2 nodos con SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Configurar el clúster y el módulo mirror.safe](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [Iniciar y probar la replicación SQL, la migración y la conmutación en caso de caída](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

## Preguntas frecuentes: ¿cómo implementa SafeKit un clúster de alta disponibilidad de Kubernetes K3s? {#safekit-mirror-k3s-cluster}

### ¿Cómo implementar la alta disponibilidad de un clúster Kubernetes K3s de 2 nodos? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Utilice el **módulo mirror k3s.safe de SafeKit**. Implementa un entorno redundante sin almacenamiento NFS externo, sin base de datos de configuración externa y sin conocimientos de Kubernetes.

### ¿Por qué usar K3s para el edge computing y el IoT? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) es el motor de Kubernetes preferido para el **IoT y el edge computing**. Es una distribución ligera y certificada, diseñada para entornos con recursos limitados. Es más sencillo de operar que Kubernetes estándar y sigue siendo totalmente compatible.

### ¿Cuáles son las principales funciones del módulo mirror k3s.safe? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

El módulo k3s.safe ofrece una pila HA completa para K3s:

  * **Dos nodos activos:** 2 masters/agents de K3s se ejecutan al mismo tiempo y alojan pods.
  * **Replicación de la base de datos:** replicación en tiempo real de la base de datos de configuración MariaDB entre los nodos.
  * **Almacenamiento persistente:** replicación de los volúmenes persistentes mediante un aprovisionador dinámico NFS integrado (nfs-client).
  * **Continuidad de red:** una dirección IP virtual ofrece a los clientes un acceso transparente.
  * **Recuperación automática:** conmutación y failback automáticos.


### ¿Qué otras aplicaciones y entornos puede proteger SafeKit? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit es una solución de alta disponibilidad versátil **para Windows y Linux**. Ofrece **replicación síncrona en tiempo real** y conmutación automática para muchas cargas de trabajo críticas:

  * **Entornos virtuales y físicos:** máquinas virtuales Hyper-V o KVM completas.
  * **Contenedores:** entornos Docker y Podman.
  * **Datos y servicios:** directorios de archivos, servicios y bases de datos.
  * **Infraestructura en la nube:** alta disponibilidad para aplicaciones en la nube.


SafeKit también ofrece **clústeres <span class="notranslate farm-term" translate="no">Farm</span>**, con **balanceo de carga de red y conmutación** nativos para aplicaciones sin estado, como los **servidores web**.

💡 [Vea la lista completa de soluciones HA compatibles.](</es/solutions/>)


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
