---
title: "Instalar SafeKit: HA de Milestone XProtect (milestone.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/"
description: "Guía paso a paso: instale el módulo SafeKit milestone.safe para replicación en tiempo real y conmutación por error del Milestone XProtect Management Server."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Milestone XProtect, Limitaciones de alta disponibilidad SafeKit, Descripción general de la solución SafeKit/Milestone XProtect, Instalación de la solución SafeKit/Milestone XProtect en Windows (milestone.safe), Configuración paso a paso de la solución SafeKit/Milestone XProtect, Demostración de la solución mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--milestone-xprotect-solution, installation-of-the-safekit--milestone-xprotect-solution-on-windows-milestonesafe, step-by-step-configuration-of-the-safekit--milestone-xprotect-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Sala de control de videovigilancia protegida por SafeKit: muro de vídeo y cámaras conectados a dos servidores redundantes con replicación en tiempo real"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Instalar SafeKit: HA de Milestone XProtect (milestone.safe) {#install-safekit-for-milestone-xprotect-ha-milestonesafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit milestone.safe para replicación en tiempo real y conmutación por error del Milestone XProtect Management Server.

Consulte la información siguiente para obtener más detalles.

</div>

![Sala de control de videovigilancia protegida por SafeKit: muro de vídeo y cámaras conectados a dos servidores redundantes con replicación en tiempo real](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

![Instalar SafeKit: HA de Milestone XProtect (milestone.safe)](/images/es/safekit-milestone-xprotect-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Milestone XProtect" mod="milestone"  %}}
 

## Descripción general de la solución SafeKit/Milestone XProtect {#overview-of-the-safekit--milestone-xprotect-solution}

La solución se describe aquí: **💡 [La solución más sencilla para la alta disponibilidad Milestone XProtect: replicación síncrona y conmutación por error de 2 nodos](</es/solutions/milestone-xprotect-corporate-high-availability-synchronous-replication-failover/>)**.

## Instalación de la solución SafeKit/Milestone XProtect en Windows (milestone.safe) {#installation-of-the-safekit--milestone-xprotect-solution-on-windows-milestonesafe}

### Requisitos previos {#prerequisites}

  * Necesita Milestone XProtect Management y SQL instalados en 2 nodos (máquinas virtuales o servidores físicos). SQL Server y Event Server pueden ser externos, consulte las notas a continuación.


ℹ️ Nota: SQL Server puede ser externo. En este caso, en el paso 4 durante la configuración paso a paso de milestone.safe:

  * eliminar la replicación de las carpetas de datos y de registro de SQL,
  * Elimine el verificador de procesos en sqlservr.exe
  * Elimine MSSQLServer de la macro SERVICIOS.


Puede implementar la redundancia del SQL Server externo con 💡 [SafeKit y el módulo sqlserver.safe](</es/solutions/sql-server-high-availability-synchronous-replication-failover/>).

En este caso, en ambos nodos de gestión, configure la [conexión de Milestone Management a SQL](<https://doc.milestonesys.com/xprotect/xprotect-management-client/2026r1/en/change-the-location-and-name-of-a-sql-server-database.html>) con la dirección IP virtual del módulo sqlserver.safe (clave de registro HKEY_LOCAL_MACHINE > SOFTWARE > VideoOSServerConnectionString).

ℹ️ Nota: El servidor de eventos puede ser externo al servidor de gestión.

En este caso, tiene 2 clústeres con 2 instalaciones de milestone.safe: uno para el clúster de gestión y el otro para el clúster de eventos.

Para el clúster de gestión, en el paso 4 durante la configuración paso a paso de milestone.safe:

  * Elimine MilestoneEventServerService de la macro SERVICES.


Y para el clúster de eventos, en el paso 4 durante la configuración paso a paso de milestone.safe:

  * Eliminar de la macro SERVICIOS: MSSQLServer, Milestone XProtect Management Server, Milestone XProtect Log Server,
  * eliminar la replicación de las carpetas de datos y de registro de SQL,
  * Elimine el verificador de procesos en sqlservr.exe
  * durante la configuración paso a paso, [registre](</images/en/milestone-management-server-register-2020.png>) el servidor de eventos con la dirección IP virtual del **clúster de gestión** (o instale el servidor de eventos desde el Administrador de descargas y establezca la dirección IP virtual del **clúster de gestión** durante la instalación),
  * En el cliente de gestión Milestone, configure el servidor de eventos con la dirección IP virtual del **clúster de eventos** en los [servicios registrados](</images/en/milestone-url-vip.png>).


### ℹ️ Redundancia de grabadoras {#ℹ-recorder-redundancy}

  * La replicación de los registradores no es adecuada para SafeKit debido al volumen de datos.
  * La solución integrada en Milestone se puede utilizar (servidor de grabación con conmutación por error sin replicación en tiempo real).
  * Dos grabadoras también pueden funcionar en una configuración activa/activa y las cámaras se distribuyen para no perder todas las cámaras de la misma área en caso de fallo.
  * La señal de cada cámara también se puede enviar a dos grabadoras con la solución [Vega / RMF](<https://vega25.com/>).


ℹ️ En caso de migración de Milestone de la versión N a la versión N+1 en un clúster SafeKit, lea este artículo: 🛠️ [Migración de la gestión Milestone con SafeKit](</es/quick-install/safekit-quick-installation-guide-milestone-migration/>)


{{%  insert-safekit-installation-package-windows-es app="Milestone XProtect and SQL" mod="milestone"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Milestone XProtect and SQL" mod="milestone"  %}}
 

## Configuración paso a paso de la solución SafeKit/Milestone XProtect {#step-by-step-configuration-of-the-safekit--milestone-xprotect-solution}


{{%  insert-safekit-82-milestone-configuration-es app="Milestone XProtect and SQL" mod="milestone"  %}}
 

## Demostración de la solución mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}