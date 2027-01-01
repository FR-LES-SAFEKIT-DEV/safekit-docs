---
title: "Alta disponibilidad de SQL Server sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de SQL Server con SafeKit: replicación síncrona y conmutación automática en 2 nodos para todas las ediciones, incluidas Express y Standard, sin SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de SQL Server, Cómo funciona el módulo sqlserver.safe, Qué ocurre durante una conmutación por error de SQL Server, Alta disponibilidad nativa de SQL Server y SafeKit, Cuándo SafeKit no es la opción adecuada para SQL Server, Preguntas frecuentes sobre la alta disponibilidad de SQL Server, Páginas relacionadas"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# Alta disponibilidad de SQL Server sin pérdida de datos {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege Microsoft SQL Server con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia SQL Server en el otro servidor. La solución funciona con todas las ediciones de SQL Server.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para Microsoft SQL Server: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-sql-server-6-1024.svg "w:512")

## Qué protege SafeKit en una implementación de SQL Server {#what-safekit-protects-sqlserver}

SQL Server se instala en ambos servidores de la misma manera. SafeKit no replica el software de SQL Server. Solo replica las carpetas que cambian mientras SQL Server está en funcionamiento:

  * los **archivos de datos** (`.mdf`, `.ndf`) de sus bases de datos,
  * los **archivos de registro de transacciones** (`.ldf`),
  * las **bases de datos del sistema** (`master`, `msdb`, `model`), para que los inicios de sesión, los trabajos del Agente SQL Server y la configuración también estén en el otro servidor.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a SQL Server a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Guía de instalación rápida: SQL Server (sqlserver.safe) ></a>

## Cómo funciona el módulo sqlserver.safe {#sqlserver-safe-module}

El módulo **sqlserver.safe** es una configuración de SafeKit lista para usar con Microsoft SQL Server en Windows. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Valor en sqlserver.safe |
|---|---|
| Servicios de SQL Server iniciados por SafeKit (macro SERVICES) | `MSSQLServer` por defecto, para la instancia predeterminada. Para una instancia con nombre, introduzca `MSSQL$<instance>`. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. |
| Checker de procesos | Supervisa `sqlservr.exe`. Si se detiene, SafeKit reinicia SQL Server. |
| Dirección IP virtual | Los clientes y las aplicaciones se conectan a ella, por ejemplo en el puerto 1433 para la instancia predeterminada. |
| Carpetas replicadas | Por defecto, las carpetas `DATA` y `Log` de una instancia predeterminada de SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` y `...\MSSQL\Log`). Cámbielas según su versión, su instancia y las carpetas de sus bases de datos. |

Para reiniciar otros servicios con SQL Server, por ejemplo el Agente SQL Server (`SQLSERVERAGENT`, o `SQLAgent$<instance>` para una instancia con nombre), añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en SQL Server {#sqlserver-based-application}

Si su aplicación utiliza SQL Server, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de SQL Server. SafeKit los inicia después de SQL Server, los detiene antes de SQL Server y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos SQL Server. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `sqlservr.exe` del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de SQL Server. Los grupos de disponibilidad Always On y las instancias de clúster de conmutación por error solo protegen SQL Server: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de SQL Server {#sqlserver-failover-sequence}

  1. **Funcionamiento normal:** SQL Server se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en las carpetas replicadas hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de SQL Server, SafeKit primero reinicia SQL Server en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de SQL Server.
  4. **Recuperación:** SQL Server se inicia y realiza su recuperación normal tras una caída a partir de los registros de transacciones. Como los registros se replicaron de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. SQL Server sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación de SQL Server.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de SQL Server y SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
SQL Server Always On availability groups | Sí | 2 servidores + testigo de quórum | Enterprise Edition (grupos de disponibilidad básicos en Standard Edition: una base de datos por grupo)  
SQL Server Always On failover cluster instances | Sí | 2 servidores + testigo de quórum | Almacenamiento compartido  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

Más información: [SafeKit, una alternativa a Always On para SQL Server Express y Standard](</es/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Cuándo SafeKit no es la opción adecuada para SQL Server {#sqlserver-safekit-limits}

  * **Necesita una réplica secundaria legible** para informes o copias de seguridad: utilice los grupos de disponibilidad Always On (Enterprise Edition).
  * **Necesita más de dos nodos:** utilice los grupos de disponibilidad Always On o una instancia de clúster de conmutación por error.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Compruebe las condiciones de licencia de Microsoft para el servidor secundario. Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/): SQL Server se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de SQL Server](/es/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de SQL Server {#sqlserver-ha-faq}

### ¿Funciona SafeKit con SQL Server Express y Standard? {#sqlserver-express-standard}

Sí. SafeKit replica los archivos de las bases de datos, por lo que funciona con todas las ediciones de SQL Server, incluida Express. Los grupos de disponibilidad Always On con varias bases de datos y réplicas secundarias legibles requieren la Enterprise Edition. Consulte también [SafeKit, una alternativa a Always On para SQL Server Express y Standard](/es/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### ¿Puedo proteger una instancia con nombre o varias instancias? {#sqlserver-named-instances}

Sí. Indique el servicio de cada instancia (`MSSQL$<instance>`) en la lista SERVICES y añada las carpetas de cada instancia a las carpetas replicadas.

### ¿Se conmutan también los trabajos del Agente SQL Server y los inicios de sesión? {#sqlserver-agent-logins}

Sí, si las bases de datos del sistema están en las carpetas replicadas. Añada el servicio del Agente SQL Server a la lista SERVICES para que los trabajos se ejecuten en el nuevo servidor primario.

### ¿Necesito Active Directory o un clúster de conmutación por error de Windows? {#sqlserver-no-ad}

No. SafeKit no utiliza Windows Server Failover Clustering y no necesita un dominio, un testigo de quórum ni almacenamiento compartido.

### ¿Puede SafeKit proteger SQL Server en Linux? {#sqlserver-linux}

Sí. El módulo sqlserver.safe es para Windows. En Linux, parta del módulo genérico **mirror.safe**: indique el servicio `mssql-server` en la lista SERVICES, añada un checker en el proceso `sqlservr` y replique la carpeta `/var/opt/mssql`, que contiene las bases de datos y sus registros.

### ¿Puede SafeKit proteger también la aplicación que utiliza SQL Server? {#sqlserver-application-protection}

Sí. Consulte [Proteger una aplicación basada en SQL Server](#sqlserver-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: SQL Server (sqlserver.safe)](/es/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MariaDB](/es/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidad de Firebird](/es/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

Microsoft y SQL Server son marcas del grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-es  %}}