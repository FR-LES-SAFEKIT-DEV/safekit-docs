---
title: "Alta disponibilidad de PostgreSQL sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de PostgreSQL con SafeKit: replicación síncrona y conmutación automática en 2 nodos de la base de datos y su aplicación, sin Patroni, etcd ni SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de PostgreSQL, Cómo funciona el módulo postgresql.safe, Qué ocurre durante una conmutación por error de PostgreSQL, Alta disponibilidad nativa de PostgreSQL y SafeKit, Cuándo SafeKit no es la opción adecuada para PostgreSQL, Preguntas frecuentes sobre la alta disponibilidad de PostgreSQL, Páginas relacionadas"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# Alta disponibilidad de PostgreSQL sin pérdida de datos {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege PostgreSQL con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia PostgreSQL en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para PostgreSQL: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-postgresql-1024.svg "w:512")

## Qué protege SafeKit en una implementación de PostgreSQL {#safekit-mirror-ha-cluster}

PostgreSQL se instala en ambos servidores de la misma manera. SafeKit no replica el software de PostgreSQL. Replica el **directorio de datos** del clúster de bases de datos (`PGDATA`), que contiene:

  * las **bases de datos**,
  * el **registro de escritura anticipada** (WAL, `pg_wal`),
  * los archivos de configuración almacenados en el directorio de datos (`postgresql.conf`, `pg_hba.conf`).

Si utiliza tablespaces fuera del directorio de datos, añada sus carpetas a las carpetas replicadas.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a PostgreSQL a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Guía de instalación rápida: PostgreSQL (postgresql.safe) ></a>

## Cómo funciona el módulo postgresql.safe {#postgresql-safe-module}

El módulo **postgresql.safe** es una configuración de SafeKit lista para usar con PostgreSQL. Existe para Windows y para Linux. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Windows | Linux |
|---|---|---|
| Servicios de PostgreSQL iniciados por SafeKit (macro SERVICES) | `postgresql-9.5` por defecto. Introduzca el nombre de su servicio, por ejemplo `postgresql-x64-16`. | `postgresql` por defecto. Introduzca el nombre de su servicio systemd si es diferente. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. | SafeKit **desactiva** el inicio de estos servicios en el arranque. |
| Checker de procesos | Supervisa `pg_ctl.exe`. | Supervisa el estado del servicio systemd `postgresql`. |
| Dirección IP virtual | Los clientes y las aplicaciones se conectan a ella, en el puerto 5432 por defecto. | Igual que en Windows. |
| Carpetas replicadas | El directorio de datos, definido en la macro POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` por defecto; cámbielo según su versión). `pg_stat_tmp` y `postmaster.pid` no se replican. | `/var/lib/pgsql/data` por defecto (familia Red Hat). `pg_stat_tmp` no se replica. En Debian y Ubuntu, introduzca `/var/lib/postgresql/<version>/main` y añada `/etc/postgresql/<version>/main`, que contiene la configuración. |
| Parada forzada | Si el servicio no se detiene, `stop_prim` elimina el archivo `postmaster.pid` y detiene los procesos `postgres` restantes. | Parada estándar del servicio. |

Para reiniciar otros servicios con PostgreSQL, por ejemplo pgBouncer, añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en PostgreSQL {#postgresql-based-application}

Si su aplicación utiliza PostgreSQL, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de PostgreSQL. SafeKit los inicia después de PostgreSQL, los detiene antes de PostgreSQL y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos PostgreSQL. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `pg_ctl.exe` (Windows) o del servicio `postgresql` (Linux) del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de PostgreSQL. La streaming replication y Patroni solo protegen PostgreSQL: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de PostgreSQL {#safekit-mirror-cluster}

  1. **Funcionamiento normal:** PostgreSQL se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en las carpetas replicadas hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de PostgreSQL, SafeKit primero reinicia PostgreSQL en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de PostgreSQL.
  4. **Recuperación:** PostgreSQL se inicia y vuelve a aplicar el registro de escritura anticipada, como tras un corte de alimentación. Como el WAL se replicó de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. PostgreSQL sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación de PostgreSQL.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de PostgreSQL y SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
PostgreSQL streaming replication | No: manual o con una herramienta externa | 2 servidores | Solo la base de datos  
Patroni | Sí | 2 servidores de base de datos + clúster etcd de 3 nodos | Solo la base de datos; varios componentes (Patroni, etcd, proxy)  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

## Cuándo SafeKit no es la opción adecuada para PostgreSQL {#safekit-ha-limitations}

  * **Necesita un standby legible** (hot standby) para informes: utilice la streaming replication de PostgreSQL. Con SafeKit, el servidor secundario es una copia standby que PostgreSQL no abre.
  * **Necesita más de dos nodos:** utilice la streaming replication con Patroni.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): PostgreSQL se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. No es necesario configurar los servicios, los checkers ni las carpetas de PostgreSQL: todo el servidor se protege tal como está. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de PostgreSQL](/es/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de PostgreSQL {#postgresql-ha-faq}

### ¿Qué versiones de PostgreSQL admite SafeKit? {#postgresql-versions}

SafeKit no depende de la versión de PostgreSQL. Inicia el servicio de PostgreSQL y replica su directorio de datos. Usted introduce el nombre del servicio y el directorio de datos de su versión.

### ¿Necesito Patroni, etcd o un proxy? {#postgresql-no-patroni}

No. SafeKit proporciona la conmutación por error, la replicación y la dirección IP virtual con dos servidores. No hay que instalar ningún clúster etcd, ningún tercer nodo ni ningún proxy de conexión.

### ¿Puedo proteger varios clústeres de PostgreSQL en los mismos servidores? {#postgresql-several-clusters}

Sí. Indique el servicio de cada clúster en la lista SERVICES y añada el directorio de datos de cada clúster a las carpetas replicadas.

### ¿Puede SafeKit proteger también la aplicación que utiliza PostgreSQL? {#postgresql-application-protection}

Sí. Consulte [Proteger una aplicación basada en PostgreSQL](#postgresql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: PostgreSQL (postgresql.safe)](/es/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MariaDB](/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidad de Firebird](/es/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}