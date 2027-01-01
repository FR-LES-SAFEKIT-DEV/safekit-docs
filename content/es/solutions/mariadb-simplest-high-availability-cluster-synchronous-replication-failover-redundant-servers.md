---
title: "Alta disponibilidad de MariaDB sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Alta disponibilidad de MariaDB con SafeKit: replicación síncrona y conmutación automática en 2 nodos, sin tercer nodo Galera, sin MaxScale y sin SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de MariaDB, Cómo funciona el módulo mysql.safe para MariaDB, Qué ocurre durante una conmutación por error de MariaDB, Alta disponibilidad nativa de MariaDB y SafeKit, Cuándo SafeKit no es la opción adecuada para MariaDB, Preguntas frecuentes sobre la alta disponibilidad de MariaDB, Páginas relacionadas"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# Alta disponibilidad de MariaDB sin pérdida de datos {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege MariaDB con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia MariaDB en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para MariaDB: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-mariadb-1024.svg "w:512")

## Qué protege SafeKit en una implementación de MariaDB {#what-safekit-protects-mariadb}

MariaDB se instala en ambos servidores de la misma manera. SafeKit no replica el software de MariaDB. Replica el **directorio de datos de MariaDB**, que contiene:

  * las **bases de datos** y los tablespaces de InnoDB,
  * el **redo log de InnoDB** y los **registros binarios** (binary logs),
  * en Windows, el archivo de configuración `my.ini`, que se encuentra en la carpeta de datos por defecto.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a MariaDB a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Guía de instalación rápida: MariaDB (mysql.safe) ></a>

## Cómo funciona el módulo mysql.safe para MariaDB {#mariadb-safe-module}

MariaDB utiliza el módulo **mysql.safe**, una configuración de SafeKit lista para usar con MySQL y MariaDB. Existe para Windows y para Linux. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Windows | Linux |
|---|---|---|
| Servicios de MariaDB iniciados por SafeKit (macro SERVICES) | Introduzca el nombre de su servicio de MariaDB, `MariaDB` por defecto. | Introduzca `mariadb`, el nombre del servicio systemd de MariaDB. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. | SafeKit **desactiva** el inicio de estos servicios en el arranque. |
| Checker de procesos | Introduzca `mariadbd.exe` (MariaDB 10.5 y posteriores) o `mysqld.exe`. | Introduzca `mariadbd` (MariaDB 10.5 y posteriores) o `mysqld`. |
| Dirección IP virtual | Los clientes y las aplicaciones se conectan a ella, en el puerto 3306 por defecto. | Igual que en Windows. |
| Carpetas replicadas | Introduzca la carpeta de datos, por ejemplo `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` por defecto. |

Para reiniciar otros servicios con MariaDB, añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en MariaDB {#mariadb-based-application}

Si su aplicación utiliza MariaDB, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de MariaDB. SafeKit los inicia después de MariaDB, los detiene antes de MariaDB y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos MariaDB. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `mariadbd` del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de MariaDB. La replicación de MariaDB, MaxScale y Galera Cluster solo protegen MariaDB: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de MariaDB {#mariadb-failover-sequence}

  1. **Funcionamiento normal:** MariaDB se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en las carpetas replicadas hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de MariaDB, SafeKit primero reinicia MariaDB en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de MariaDB.
  4. **Recuperación:** MariaDB se inicia e InnoDB realiza su recuperación normal tras una caída a partir del redo log. Como el redo log se replicó de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. MariaDB sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación de MariaDB.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de MariaDB y SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
MariaDB replication + MaxScale | Sí, con MariaDB MaxScale | 2 servidores + MaxScale | Solo la base de datos  
MariaDB Galera Cluster | Sí | 3 servidores | Solo la base de datos; multiprimario  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

## Cuándo SafeKit no es la opción adecuada para MariaDB {#mariadb-safekit-limits}

  * **Necesita réplicas de lectura** para repartir la carga de lectura: utilice la replicación de MariaDB. Con SafeKit, el servidor secundario es una copia standby que MariaDB no abre.
  * **Necesita más de dos nodos o escrituras multiprimario:** utilice MariaDB Galera Cluster.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MariaDB se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. No es necesario configurar los servicios, los checkers ni las carpetas de MariaDB: todo el servidor se protege tal como está. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de MariaDB](/es/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de MariaDB {#mariadb-ha-faq}

### ¿Por qué MariaDB utiliza el módulo mysql.safe? {#mariadb-mysql-module}

MariaDB es compatible con MySQL y se gestiona de la misma manera: un servicio, un proceso y un directorio de datos. Solo tiene que cambiar en el módulo el nombre del servicio, el checker y la carpeta de datos.

### ¿Necesito un tercer servidor o MaxScale? {#mariadb-no-third-server}

No. Galera Cluster necesita al menos tres servidores, y la conmutación por error automática con replicación necesita MaxScale. SafeKit necesita dos servidores y proporciona él mismo la dirección IP virtual.

### ¿Puede SafeKit proteger también la aplicación que utiliza MariaDB? {#mariadb-application-protection}

Sí. Consulte [Proteger una aplicación basada en MariaDB](#mariadb-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: MariaDB (mysql.safe)](/es/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Firebird](/es/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}