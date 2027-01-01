---
title: "Alta disponibilidad de Oracle sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de Oracle con SafeKit: replicación síncrona y conmutación por error automática en 2 nodos para cualquier edición, incluida SE2, sin RAC, Data Guard ni SAN."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de Oracle, Cómo funciona el módulo oracle.safe, Qué ocurre durante una conmutación por error de Oracle, Alta disponibilidad nativa de Oracle y SafeKit, Cuándo SafeKit no es la opción adecuada para Oracle, Preguntas frecuentes sobre la alta disponibilidad de Oracle, Páginas relacionadas"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Alta disponibilidad de Oracle sin pérdida de datos {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protege Oracle con un clúster mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia Oracle en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Clúster mirror SafeKit para Oracle: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-oracle-1024.svg "w:512")

## Qué protege SafeKit en una implementación de Oracle {#what-safekit-protects-oracle}

Oracle se instala en ambos servidores de la misma manera. SafeKit no replica el software de Oracle. Solo replica las carpetas que cambian mientras la base de datos está en funcionamiento:

  * los **archivos de datos** (datafiles) de su base de datos,
  * los **archivos de control**,
  * los **redo logs en línea**, y los redo logs archivados si utiliza el modo ARCHIVELOG.

La replicación es síncrona y a nivel de byte. Una escritura solo se confirma cuando está en ambos servidores, por lo que nunca se pierde una transacción confirmada (RPO = 0).

Los clientes se conectan a Oracle a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Guía de instalación rápida: Oracle (oracle.safe) ></a>

## Cómo funciona el módulo oracle.safe {#oracle-safe-module}

El módulo **oracle.safe** es una configuración de SafeKit lista para usar con Oracle. Existe para Windows y para Linux. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Windows | Linux |
|---|---|---|
| Servicios de Oracle iniciados por SafeKit (macro SERVICES) | `OracleService` por defecto. Introduzca el nombre del servicio de su instancia, por ejemplo `OracleServiceORCL`. Puede añadir el servicio del listener a la lista. | `oracle` por defecto. Introduzca el nombre de su servicio systemd de Oracle, normalmente `dbora`, que inicia el listener y las bases de datos con `dbstart` y `dbshut`. Si no existe, créelo antes de configurar el módulo. |
| Inicio en el arranque | SafeKit configura estos servicios como **Manual**. | SafeKit **desactiva** el inicio de estos servicios en el arranque. |
| Checker de procesos | Supervisa `oracle.exe`. Para supervisar una sola instancia, añada su SID al checker. | Supervisa los procesos en segundo plano de Oracle (`ora_*`). Para supervisar una sola instancia, añada su SID al checker. |
| Checker del listener | Opcional (`tnslsnr.exe`), desactivado por defecto. | Opcional (`tnslsnr`), desactivado por defecto. |
| Dirección IP virtual | La utiliza el listener de Oracle Net (SQL\*Net). Haga que `tnsnames.ora` o sus cadenas de conexión apunten a ella. | Igual que en Windows. |
| Carpetas replicadas | Vacías por defecto: usted introduce las carpetas de los archivos de datos, los archivos de control y los redo logs. | Igual que en Windows. |

Para reiniciar otros servicios con Oracle, por ejemplo el listener, añádalos a la lista SERVICES.

Los scripts `start_prim` y `stop_prim` del módulo son genéricos: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. No es necesario escribir scripts. Si necesita una secuencia de inicio o de parada específica, puede personalizar `start_prim` y `stop_prim` desde la consola web.

### Proteger una aplicación basada en Oracle {#oracle-based-application}

Si su aplicación utiliza Oracle, SafeKit puede proteger toda la aplicación, no solo la base de datos:

  * **Servicios de la aplicación:** añada los servicios de su aplicación a la lista SERVICES, después de los servicios de Oracle. SafeKit los inicia después de Oracle, los detiene antes de Oracle y los conmuta junto con la base de datos.
  * **Carpetas de la aplicación:** añada las carpetas de su aplicación (archivos, configuración, documentos) a las carpetas replicadas, además de las carpetas de la base de datos Oracle. SafeKit las replica de forma síncrona, como la base de datos.
  * **Checkers de la aplicación:** añada un checker de procesos para cada proceso de su aplicación, como el checker `oracle.exe` (Windows) u `ora_*` (Linux) del módulo. Para una prueba más completa, añada un checker TCP en el puerto de su aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una consulta SQL o una petición HTTP. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

Esta es una diferencia real con respecto a las soluciones nativas de Oracle. Data Guard y RAC solo protegen la base de datos: los servidores de aplicaciones, sus servicios y sus archivos necesitan otra solución de alta disponibilidad.

## Qué ocurre durante una conmutación por error de Oracle {#oracle-failover-sequence}

  1. **Funcionamiento normal:** Oracle se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en los archivos de datos, los archivos de control y los redo logs hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si falla un proceso de Oracle, SafeKit primero reinicia Oracle en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual e inicia los servicios de Oracle.
  4. **Recuperación:** Oracle abre la base de datos y realiza su recuperación normal tras una caída a partir de los redo logs. Como los redo logs se replicaron de forma síncrona, todas las transacciones confirmadas están presentes.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. Oracle sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque y de recuperación tras una caída de Oracle.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de Oracle y SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
Oracle Data Guard | Sí, con un observador (Fast-Start Failover) | 2 servidores + observador | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sí | 2 servidores + almacenamiento compartido | Almacenamiento compartido; opción de Enterprise Edition  
Oracle Standard Edition High Availability | Sí | 2 servidores + almacenamiento compartido | Almacenamiento compartido (Oracle ASM); Standard Edition 2  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

## Cuándo SafeKit no es la opción adecuada para Oracle {#oracle-safekit-limits}

  * **Necesita una base de datos standby legible** para informes o copias de seguridad: utilice Oracle Active Data Guard. Con SafeKit, el servidor secundario es una copia standby que Oracle no abre.
  * **Necesita más de dos nodos o balanceo de carga de la base de datos:** utilice Oracle RAC.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona, por ejemplo Data Guard.
  * **La base de datos es muy grande:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.
  * **La base de datos está almacenada en Oracle ASM:** SafeKit no es compatible con Oracle ASM. Replica carpetas de archivos, por lo que la base de datos debe estar almacenada en un sistema de archivos.

Compruebe las condiciones de licencia de Oracle para el servidor secundario. Una alternativa es la alta disponibilidad a nivel de máquina virtual con el módulo [hyperv.safe](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/) o [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): Oracle se instala una sola vez, en una máquina virtual, y SafeKit replica y conmuta toda la máquina virtual. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de Oracle](/es/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de Oracle {#oracle-ha-faq}

### ¿Funciona SafeKit con Oracle Standard Edition 2? {#oracle-se2}

Sí. SafeKit replica los archivos de la base de datos, por lo que funciona con todas las ediciones de Oracle. No necesita la Enterprise Edition, que Data Guard requiere.

### ¿Puedo proteger varias instancias de Oracle en los mismos servidores? {#oracle-several-instances}

Sí. Indique los servicios de cada instancia en la macro SERVICES, añada un checker para cada SID y añada las carpetas de cada base de datos a las carpetas replicadas.

### ¿Tengo que modificar mi aplicación? {#oracle-application-changes}

No. La aplicación se conecta a la dirección IP virtual en lugar de a la dirección de un servidor. La base de datos permanece en sus carpetas habituales.

### ¿Puede SafeKit proteger también la aplicación que utiliza Oracle? {#oracle-application-protection}

Sí. Consulte [Proteger una aplicación basada en Oracle](#oracle-based-application).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Oracle (oracle.safe)](/es/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

Oracle y MySQL son marcas registradas de Oracle y/o sus filiales.

{{%  insert-safekit-4-buttons-es  %}}