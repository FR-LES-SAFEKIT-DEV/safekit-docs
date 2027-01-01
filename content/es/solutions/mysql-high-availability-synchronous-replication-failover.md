---
title: "Alta disponibilidad de MySQL sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de MySQL con SafeKit: replicación síncrona y conmutación automática en 2 nodos para Community o Enterprise, sin InnoDB Cluster ni SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de MySQL, Cómo funciona el módulo mysql.safe, Qué ocurre durante una conmutación por error de MySQL, Alta disponibilidad nativa de MySQL y SafeKit, Cuándo SafeKit no es la opción adecuada para MySQL, Preguntas frecuentes sobre la alta disponibilidad de MySQL, Páginas relacionadas"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# Alta disponibilidad de MySQL sin pérdida de datos {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege MySQL con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia MySQL en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para MySQL: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-mysql-1024.svg "w:512")

## Qué protege SafeKit en una implementación de MySQL {#what-safekit-protects-mysql}

MySQL se instala en ambos servidores de la misma manera. SafeKit no replica el software de MySQL. Replica el **directorio de datos de MySQL**, que contiene:

  * las **bases de datos** y los tablespaces de InnoDB,
  * los **redo logs de InnoDB** y los **registros binarios** (binary logs),
  * en Windows, el archivo de configuración `my.ini`, que se encuentra en la misma carpeta por defecto.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a MySQL a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Guía de instalación rápida: MySQL (mysql.safe) ></a>

## Cómo funciona el módulo mysql.safe {#mysql-safe-module}

El módulo **mysql.safe** es una configuración de SafeKit lista para usar con MySQL. Existe para Windows y para Linux. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Windows | Linux |
|---|---|---|
| Servicios de MySQL iniciados por SafeKit (macro SERVICES) | `mysql` por defecto. Introduzca el nombre de su servicio, por ejemplo `MySQL80`. | `mysqld` por defecto (familia Red Hat). En Debian y Ubuntu, el servicio es `mysql`. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. | SafeKit **desactiva** el inicio de estos servicios en el arranque. |
| Checker de procesos | Supervisa `mysqld.exe`. | Supervisa `mysqld`. |
| Dirección IP virtual | Los clientes y las aplicaciones se conectan a ella, en el puerto 3306 por defecto. | Igual que en Windows. |
| Carpetas replicadas | `C:\ProgramData\MySQL\MySQL Server 5.7` por defecto. Cámbiela según su versión, por ejemplo `MySQL Server 8.0`. | `/var/lib/mysql` por defecto. |

Para reiniciar otros servicios con MySQL, añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en MySQL {#mysql-based-application}

Si su aplicación utiliza MySQL, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de MySQL. SafeKit los inicia después de MySQL, los detiene antes de MySQL y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos MySQL. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `mysqld` del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de MySQL. La replicación de MySQL e InnoDB Cluster solo protegen MySQL: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de MySQL {#mysql-failover-sequence}

  1. **Funcionamiento normal:** MySQL se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en las carpetas replicadas hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de MySQL, SafeKit primero reinicia MySQL en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de MySQL.
  4. **Recuperación:** MySQL se inicia e InnoDB realiza su recuperación normal tras una caída a partir de los redo logs. Como los redo logs se replicaron de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. MySQL sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación de MySQL.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de MySQL y SafeKit {#native-mysql-high-availability-vs-safekit}

MySQL ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
MySQL replication | No: manual o con una herramienta externa | 2 servidores | Solo la base de datos  
MySQL InnoDB Cluster | Sí | 3 servidores | Solo la base de datos  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

## Cuándo SafeKit no es la opción adecuada para MySQL {#mysql-safekit-limits}

  * **Necesita réplicas de lectura** para repartir la carga de lectura: utilice la replicación de MySQL. Con SafeKit, el servidor secundario es una copia standby que MySQL no abre.
  * **Necesita más de dos nodos o escrituras multiprimario:** utilice MySQL InnoDB Cluster.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Si utiliza MySQL Enterprise Edition, compruebe las condiciones de licencia de Oracle para el servidor secundario. Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MySQL se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. No es necesario configurar los servicios, los checkers ni las carpetas de MySQL: todo el servidor se protege tal como está. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de MySQL](/es/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de MySQL {#mysql-ha-faq}

### ¿Funciona SafeKit con MySQL Community Edition? {#mysql-community}

Sí. SafeKit replica los archivos de las bases de datos, por lo que funciona con MySQL Community Edition y MySQL Enterprise Edition.

### ¿Necesito un tercer servidor? {#mysql-no-third-server}

No. InnoDB Cluster necesita al menos tres servidores. SafeKit necesita dos servidores, sin testigo.

### ¿Funciona SafeKit también con MariaDB? {#mysql-mariadb}

Sí. El mismo módulo mysql.safe protege MariaDB. Consulte [Alta disponibilidad de MariaDB](/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### ¿Puede SafeKit proteger también la aplicación que utiliza MySQL? {#mysql-application-protection}

Sí. Consulte [Proteger una aplicación basada en MySQL](#mysql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: MySQL (mysql.safe)](/es/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MariaDB](/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidad de Firebird](/es/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

Oracle y MySQL son marcas registradas de Oracle y/o sus filiales.

{{%  insert-safekit-4-buttons-es  %}}