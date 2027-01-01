---
title: "Alta disponibilidad de Firebird sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de Firebird con SafeKit: replicación síncrona y conmutación automática en 2 nodos del servidor y sus bases de datos en Windows o Linux, sin SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de Firebird, Cómo funciona el módulo firebird.safe, Qué ocurre durante una conmutación por error de Firebird, Alta disponibilidad nativa de Firebird y SafeKit, Cuándo SafeKit no es la opción adecuada para Firebird, Preguntas frecuentes sobre la alta disponibilidad de Firebird, Páginas relacionadas"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Alta disponibilidad de Firebird sin pérdida de datos {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege Firebird con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia Firebird en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para Firebird: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-firebird-1024.svg "w:512")

## Qué protege SafeKit en una implementación de Firebird {#what-safekit-protects-firebird}

Firebird se instala en ambos servidores de la misma manera. SafeKit no replica el software de Firebird. Replica las carpetas que contienen:

  * sus **archivos de base de datos** (`.fdb`),
  * los archivos de configuración que modifique, por ejemplo `databases.conf`, si añade su carpeta.

Una base de datos Firebird es un único archivo que cambia con cada escritura. SafeKit replica cada escritura de forma síncrona, a nivel de byte.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a Firebird a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Guía de instalación rápida: Firebird (firebird.safe) ></a>

## Cómo funciona el módulo firebird.safe {#firebird-safe-module}

El módulo **firebird.safe** es una configuración de SafeKit lista para usar con Firebird. Existe para Windows y para Linux. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Windows | Linux |
|---|---|---|
| Servicios de Firebird iniciados por SafeKit (macro SERVICES) | `Firebird Server - DefaultInstance` por defecto. | `firebird` por defecto. Introduzca el nombre de su servicio systemd si es diferente. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. | SafeKit **desactiva** el inicio de estos servicios en el arranque. |
| Checker de procesos | Supervisa `firebird.exe`. | Supervisa `firebird`. |
| Dirección IP virtual | Los clientes y las aplicaciones se conectan a ella, en el puerto 3050 por defecto. | Igual que en Windows. |
| Carpetas replicadas | Por defecto, la carpeta de la base de datos de ejemplo de Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Sustitúyala por las carpetas de sus bases de datos. | `/opt/firebird/examples/empbuild` por defecto. Sustitúyala por las carpetas de sus bases de datos. |

Para reiniciar otros servicios con Firebird, añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en Firebird {#firebird-based-application}

Si su aplicación utiliza Firebird, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de Firebird. SafeKit los inicia después de Firebird, los detiene antes de Firebird y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos Firebird. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `firebird` del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de Firebird. La replicación de Firebird solo protege la base de datos y no ofrece conmutación por error automática: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de Firebird {#firebird-failover-sequence}

  1. **Funcionamiento normal:** Firebird se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en las carpetas replicadas hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de Firebird, SafeKit primero reinicia Firebird en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de Firebird.
  4. **Recuperación:** Firebird se inicia y abre las bases de datos. Como cada escritura se replicó de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. Firebird sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación de Firebird.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de Firebird y SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
Firebird replication | No: manual o con una herramienta externa | 2 servidores | Solo la base de datos; síncrona o asíncrona (Firebird 4 y posteriores)  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

## Cuándo SafeKit no es la opción adecuada para Firebird {#firebird-safekit-limits}

  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): Firebird se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. No es necesario configurar los servicios, los checkers ni las carpetas de Firebird: todo el servidor se protege tal como está. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de Firebird](/es/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de Firebird {#firebird-ha-faq}

### ¿Qué versiones de Firebird admite SafeKit? {#firebird-versions}

SafeKit no depende de la versión de Firebird. Inicia el servicio de Firebird y replica los archivos de la base de datos. Los valores por defecto del módulo corresponden a Firebird 3.0: cambie el nombre del servicio y las carpetas según su versión.

### ¿Ofrece la replicación de Firebird conmutación por error automática? {#firebird-native-failover}

No. Firebird 4 y posteriores replican la base de datos, pero el cambio a la réplica es manual o requiere una herramienta externa. SafeKit añade la conmutación por error automática, la dirección IP virtual y la replicación de la aplicación.

### ¿Puede SafeKit proteger también la aplicación que utiliza Firebird? {#firebird-application-protection}

Sí. Consulte [Proteger una aplicación basada en Firebird](#firebird-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Firebird (firebird.safe)](/es/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MariaDB](/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}