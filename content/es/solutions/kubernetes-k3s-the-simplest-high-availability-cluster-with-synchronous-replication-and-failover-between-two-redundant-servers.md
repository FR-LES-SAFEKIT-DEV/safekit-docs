---
title: "Alta disponibilidad de Kubernetes K3s con solo dos nodos"
canonical: "https://safekit.eviden.com/es/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilidad de K3s en 2 nodos con SafeKit: almacén MariaDB y volúmenes NFS replicados, IP virtual y conmutación automática, sin quórum etcd ni Longhorn."
category: "solutions"
lang: "es"
topics: "Alta disponibilidad sencilla para K3s: ¿por qué elegir SafeKit en lugar de MetalLB y Longhorn?, ¿Cómo funciona el clúster mirror de SafeKit con Kubernetes K3s?, Funcionamiento del módulo k3s.safe, Comparación: SafeKit frente a la pila K3s estándar (MetalLB y Longhorn), Cuándo SafeKit no es la opción adecuada para K3s, Preguntas frecuentes: ¿cómo implementa SafeKit un clúster de alta disponibilidad de Kubernetes K3s?, Páginas relacionadas"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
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

## Funcionamiento del módulo k3s.safe {#k3s-safe-module}

El módulo **k3s.safe** es una configuración de SafeKit lista para usar para un clúster K3s de 2 nodos en Linux. El script `k3sconfig.sh`, incluido con el módulo, instala MariaDB, el servidor NFS, SafeKit y K3s en dos nodos Ubuntu 24.04 y configura el módulo.

| Parámetro | Valor en k3s.safe |
|---|---|
| `VIRTUALIP` | La dirección IP virtual del clúster. MariaDB y el servidor NFS escuchan en ella, y los clientes acceden a los servicios de K3s a través de ella. |
| Almacén de datos de K3s | K3s guarda el estado del clúster en **MariaDB** (almacén de datos externo) en lugar de etcd. SafeKit replica `/var/lib/mysql` y supervisa el proceso `mariadbd` (macro `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` por defecto. Contiene un único archivo, `replicatedVolume`, formateado con un sistema de archivos XFS. SafeKit replica esta carpeta. |
| `NFSPROVDIR` | `/var/SKexported-storage` por defecto. El nodo primario monta el archivo del volumen replicado en esta carpeta y lo exporta por NFS. |
| Volúmenes persistentes | El chart de Helm `nfs-subdir-external-provisioner` crea los volúmenes persistentes (PV) de los pods en este recurso compartido NFS, con la clase de almacenamiento `nfs-client`. |

Lo que hacen los scripts del módulo:

  * **En el nodo primario (`start_prim`):** inicia MariaDB en la IP virtual, monta el volumen replicado, inicia el servidor NFS y exporta el recurso compartido, y después inicia K3s y hace que el nodo sea planificable (`kubectl uncordon`).
  * **En el nodo secundario (`start_second`):** inicia K3s y hace que el nodo sea planificable. Ambos nodos ejecutan pods.
  * **Al detenerse (`stop_prim`):** vacía el nodo (`kubectl drain`), detiene K3s, detiene el servidor NFS y desmonta el volumen, y después detiene MariaDB.

Los scripts se pueden modificar desde la consola web si su despliegue necesita otras acciones.

### Proteger las aplicaciones que se ejecutan en K3s {#k3s-application-checkers}

Usted despliega sus aplicaciones con las herramientas habituales de Kubernetes (Helm, YAML). Utilice la clase de almacenamiento `nfs-client` para sus volúmenes persistentes: así SafeKit replica sus datos. El balanceador de carga de servicios de K3s (Klipper) escucha en la dirección IP virtual, por lo que los usuarios acceden a las aplicaciones en `http://<virtual-ip>:<port>` después de una conmutación.

  * **Sondas de Kubernetes:** K3s reinicia un pod que ha fallado con sus sondas liveness, en cualquiera de los dos nodos.
  * **Checkers de SafeKit:** añada un checker TCP en la dirección IP virtual y el puerto de un servicio crítico, o un checker personalizado: un script que pruebe la aplicación, por ejemplo con una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia el módulo en el mismo nodo o lo conmuta al otro nodo.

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

## Cuándo SafeKit no es la opción adecuada para K3s {#safekit-ha-limitations}

  * **Necesita más de dos nodos o un clúster grande:** utilice K3s con etcd integrado en tres nodos servidor, o con un almacén de datos externo de alta disponibilidad, y un almacenamiento distribuido como Longhorn.
  * **Los pods necesitan un almacenamiento muy rápido:** el nodo primario sirve los volúmenes persistentes por NFS. Los pods del nodo secundario acceden a ellos a través de la red. Para bases de datos con un uso intensivo de E/S, considere un módulo a nivel de aplicación, por ejemplo el módulo de [PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/) o de [MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/) fuera de Kubernetes.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **Los volúmenes son muy grandes:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s. Como los volúmenes persistentes están en un único archivo de volumen, el número de archivos de los pods no influye.
  * **Su distribución Linux no es Ubuntu 24.04:** `k3sconfig.sh` está escrito para Ubuntu 24.04. En otra distribución, adapte los nombres de los paquetes y las rutas en el script.

Consulte todas las limitaciones en la [guía de instalación rápida de Kubernetes K3s](/es/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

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

### ¿Necesito un tercer nodo para el quórum? {#k3s-no-third-node}

No. K3s utiliza MariaDB como almacén de datos en lugar de etcd integrado, por lo que no necesita un quórum etcd de 3 nodos. SafeKit replica MariaDB entre los dos nodos y resuelve el aislamiento de red con su checker split-brain. Puede añadir un checker split-brain que haga ping a un elemento robusto de la red, como un router.

### ¿Qué ocurre con los pods del nodo que ha fallado? {#k3s-pods-after-failover}

El servidor K3s del nodo restante sigue funcionando, porque su almacén de datos y los volúmenes persistentes ya están en este nodo después de la conmutación. Vuelve a programar los pods del nodo que ha fallado. Cuando este nodo pasa a ser primario, el módulo elimina el otro nodo del clúster, para que Kubernetes no espere al tiempo límite del nodo.

### ¿Qué clase de almacenamiento deben usar mis aplicaciones? {#k3s-storage-class}

La clase de almacenamiento `nfs-client`, creada por el chart nfs-subdir-external-provisioner. Los volúmenes creados con otra clase de almacenamiento, por ejemplo con el aprovisionador local-path de K3s, están en el disco local de un solo nodo y no se replican.

### ¿Existe una solución más sencilla sin Kubernetes? {#k3s-simpler-without-kubernetes}

Sí. Si no necesita la API de Kubernetes, los charts de Helm ni la planificación automática, ejecute sus contenedores directamente con [Docker](/es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) o [Podman](/es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) y el módulo genérico mirror.safe. Usted despliega un módulo por cada contenedor o grupo de contenedores, con su propia dirección IP virtual y sus propios volúmenes replicados. Algunos contenedores se ejecutan en el servidor 1 y otros en el servidor 2, por lo que ambos servidores están activos (activo-activo). Cada módulo conmuta de forma independiente al otro servidor. No hay plano de control de Kubernetes, ni almacén de datos, ni capa NFS que gestionar. A cambio, usted elige qué servidor ejecuta cada contenedor: no hay planificación ni escalado automáticos.

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Kubernetes K3s (k3s.safe)](/es/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Alta disponibilidad de Docker](/es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Alta disponibilidad de Podman](/es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de KVM](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}
