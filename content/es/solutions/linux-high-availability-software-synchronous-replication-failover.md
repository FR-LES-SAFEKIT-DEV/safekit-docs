---
title: "Alta disponibilidad Linux: clúster de conmutación por error sin SAN"
canonical: "https://safekit.eviden.com/es/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Alta disponibilidad para cualquier aplicación Linux: clúster de 2 nodos con replicación síncrona, IP virtual y conmutación automática, sin SAN ni Pacemaker."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en Linux, Cómo funciona el módulo mirror.safe en Linux, ¿Cómo funciona el clúster mirror de SafeKit para Linux?, Alta disponibilidad nativa de Linux y SafeKit, Cuándo SafeKit no es la opción adecuada para Linux, Preguntas frecuentes sobre la alta disponibilidad de Linux, Páginas relacionadas"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilidad Linux con SafeKit: dos servidores ejecutan aplicaciones de línea de comandos con replicación en tiempo real y usuarios conectados mediante una IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Alta disponibilidad Linux: clúster de conmutación por error sin SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit es un software de alta disponibilidad para Linux. Protege cualquier aplicación con un clúster mirror de dos servidores: replicación síncrona, dirección IP virtual y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor o la aplicación, SafeKit traslada la dirección IP virtual y reinicia la aplicación en el otro servidor, con sus datos actualizados.

</div>

![Alta disponibilidad Linux con SafeKit: dos servidores ejecutan aplicaciones de línea de comandos con replicación en tiempo real y usuarios conectados mediante una IP virtual](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Clúster mirror SafeKit para Linux: IP virtual, conmutación por error automática, failback automático y replicación en tiempo real](/images/es/safekit-linux-app-1024.svg "w:512")

## Qué protege SafeKit en Linux {#what-safekit-protects-linux}

Su aplicación se instala en ambos servidores de la misma manera. SafeKit no replica el software de la aplicación ni el sistema operativo. Solo replica las carpetas que cambian mientras la aplicación está en funcionamiento, por ejemplo `/var/lib/<app>`, `/etc/<app>` o `/opt/<app>/data`:

  * los **datos** de la aplicación, incluidas sus bases de datos,
  * sus **archivos de configuración**,
  * sus **logs** o cualquier otra carpeta que deba sobrevivir a una conmutación por error.

La replicación es síncrona y a nivel de byte, dentro de los archivos. Una escritura solo se confirma cuando está en ambos servidores, por lo que no se pierde ningún dato en una conmutación por error (RPO = 0). Las carpetas permanecen donde la aplicación las espera: no tiene que moverlas a un disco compartido.

Los clientes se conectan a la aplicación a través de una **dirección IP virtual**. Tras una conmutación por error, se vuelven a conectar a la misma dirección, sin ningún cambio en el lado del cliente.

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Guía de instalación rápida: Linux (mirror.safe) ></a>

## Cómo funciona el módulo mirror.safe en Linux {#linux-mirror-safe-module}

El módulo **mirror.safe** es el módulo genérico de SafeKit para cualquier aplicación Linux. Se entrega con SafeKit. Es un módulo vacío que usted personaliza en la consola web de SafeKit: no tiene ningún servicio ni ninguna carpeta replicada predefinidos. Usted introduce los valores de su aplicación, sin escribir ningún script:

| Parámetro | Valor |
|---|---|
| Servicios iniciados por SafeKit (macro SERVICES) | Vacío por defecto. Introduzca los nombres de los servicios systemd de su aplicación, en su orden de inicio, separados por comas. |
| Inicio en el arranque | SafeKit **desactiva** el inicio de estos servicios en el arranque: solo SafeKit los inicia, en el servidor primario. |
| Dirección IP virtual | Una dirección en la misma subred que los dos servidores. Los clientes la utilizan, o un nombre DNS que apunta a ella. En la nube, un balanceador de carga de la nube la sustituye. |
| Carpetas replicadas | Vacías por defecto. Introduzca las carpetas de los datos, la configuración y los logs de la aplicación. Deben existir en ambos servidores. |
| Checkers de procesos | Ninguno por defecto. Añada los procesos de la aplicación. Si un proceso supervisado se detiene, SafeKit reinicia la aplicación. |
| Scripts `start_prim` y `stop_prim` | Los mismos que en los demás módulos de aplicación: inician los servicios en el orden de la lista SERVICES y los detienen en el orden inverso. Si un servicio no se inicia, SafeKit detiene el módulo y registra el error. Puede editarlos en la consola web, por ejemplo para ejecutar sus propios comandos de inicio y parada. |

### Proteger toda la aplicación {#linux-application-protection}

  * **Varios servicios:** indique todos los servicios de la aplicación en la macro SERVICES, por ejemplo un servicio de base de datos, luego el servidor de aplicaciones y luego un front-end web. SafeKit los inicia en este orden y los conmuta juntos.
  * **Aplicaciones que no son servicios systemd:** ponga sus comandos de inicio y parada en los scripts `start_prim` y `stop_prim`.
  * **Checkers de la aplicación:** además de los checkers de procesos, añada un checker TCP en el puerto de la aplicación o un checker personalizado: un script que usted escribe para probar la aplicación, por ejemplo con una petición HTTP o una consulta SQL. Cuando un checker detecta un fallo, SafeKit reinicia la aplicación en el mismo servidor o la conmuta al otro servidor.

## ¿Cómo funciona el clúster mirror de SafeKit para Linux? {#safekit-mirror-cluster}

  1. **Funcionamiento normal:** la aplicación se ejecuta en el servidor primario. SafeKit replica en tiempo real y de forma síncrona cada escritura en las carpetas replicadas hacia el servidor secundario (RPO = 0).
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si un checker detecta un fallo de la aplicación, SafeKit primero reinicia la aplicación en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario toma la dirección IP virtual y ejecuta `start_prim`, que inicia los servicios de la aplicación.
  4. **Recuperación:** la aplicación se inicia como tras un corte de corriente, con sus datos actualizados. Una base de datos realiza su recuperación normal tras una caída.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. La aplicación sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de inicio de la aplicación.

Para más detalles sobre la replicación, los heartbeats y la protección contra el split brain, consulte la [arquitectura del clúster mirror](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidad nativa de Linux y SafeKit {#native-linux-high-availability-vs-safekit}

Linux ofrece herramientas nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para ejecutar más de dos nodos o para construir una pila de clúster a medida. **SafeKit** es más sencillo cuando se quiere un único producto de 2 nodos que proteja la aplicación junto con sus archivos, sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
Pacemaker + Corosync + DRBD | Sí | 2 servidores (dispositivo de quórum recomendado) | Varias herramientas que configurar; fencing obligatorio  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: los servicios de la aplicación y sus carpetas de datos; un único producto para la replicación, la IP virtual y la conmutación  

DRBD es una marca registrada de LINBIT.

## Cuándo SafeKit no es la opción adecuada para Linux {#safekit-ha-limitations}

  * **Necesita más de dos nodos o escalado horizontal (scale-out) de la misma aplicación:** utilice una pila de clúster o el clustering nativo de la aplicación. Un módulo mirror de SafeKit se ejecuta en dos servidores.
  * **La aplicación no guarda ningún dato:** pueden bastar varias instancias detrás de un balanceador de carga. SafeKit también ofrece [clústeres farm](/es/architectures/network-load-balancing-cluster/) con balanceo de carga para aplicaciones sin estado.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **Los volúmenes de datos son muy grandes o contienen millones de archivos:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s. También tarda más a partir de aproximadamente 1.000.000 de archivos.
  * **Necesita más de 32 módulos independientes:** un clúster SafeKit ejecuta como máximo 32 módulos mirror.

Si no conoce bien la aplicación, la alta disponibilidad a nivel de máquina virtual con el módulo [kvm.safe](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) es una alternativa: SafeKit replica y conmuta toda la máquina virtual. La conmutación por error tarda más, porque se reinicia toda la máquina virtual.

Consulte todas las limitaciones en la [guía de instalación rápida de Linux](/es/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de Linux {#linux-ha-faq}

### ¿Tengo que modificar mi aplicación? {#linux-application-changes}

No. La aplicación permanece en sus carpetas habituales. Los clientes se conectan a la dirección IP virtual en lugar de a la dirección de un servidor.

### ¿Puedo proteger una aplicación que no es un servicio systemd? {#linux-non-service-application}

Sí. Ponga sus comandos de inicio y parada en los scripts `start_prim` y `stop_prim` del módulo, desde la consola web.

### ¿Qué ocurre si una carpeta replicada es un punto de montaje? {#linux-mount-point}

En este caso, la configuración puede fallar. Consulte SK-0030 en la [base de conocimientos de SafeKit](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf) para resolverlo.

### ¿Puedo proteger varias aplicaciones en los mismos dos servidores? {#linux-several-applications}

Sí. Cree un módulo mirror por aplicación, cada uno con su propia dirección IP virtual y sus propias carpetas. Cada módulo puede ejecutarse en un servidor primario distinto, lo que da un [clúster activo-activo](/es/architectures/active-active-cluster-real-time-replication/).

### ¿Funciona en la nube? {#linux-cloud}

Sí. En AWS, Azure o Google Cloud, un balanceador de carga de la nube sustituye a la dirección IP virtual. Consulte [alta disponibilidad en la nube con un clúster mirror](/es/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Linux (mirror.safe)](/es/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Alta disponibilidad de Windows](/es/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Balanceo de carga y conmutación por error en Linux](/es/solutions/linux-load-balancing-failover/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, conmutación por error y quórum en un clúster de 2 nodos](/es/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}