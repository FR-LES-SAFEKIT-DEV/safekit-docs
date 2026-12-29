---
title: "Sin recursos compartidos vs. disco compartido"
canonical: "https://safekit.eviden.com/es/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Clústeres sin recursos compartidos o de disco compartido: SafeKit frente a clúster de conmutación por error de Windows, Pacemaker, Veritas InfoScale y NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "es"
topics: "Arquitectura sin recursos compartidos frente a arquitectura de disco compartido para clústeres de alta disponibilidad, Arquitectura sin recursos compartidos frente a arquitectura de disco compartido: ventajas y desventajas, Preguntas frecuentes: clúster sin recursos compartidos o clúster de disco compartido"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 51 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Arquitectura sin recursos compartidos con discos locales replicados frente a arquitectura de disco compartido con una sola cabina de discos"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "¿Puede SafeKit sustituir a un clúster de conmutación por error de disco compartido como Windows Server Failover Clustering o Pacemaker?", "answer": "**Sí, para una aplicación que se ejecuta en dos servidores y cuyos datos pueden replicarse.** Windows Server Failover Clustering, Pacemaker y Veritas InfoScale suelen basarse en una cabina de discos compartida (SAN), o en un producto de replicación de discos independiente, para los datos de la aplicación. SafeKit replica en tiempo real los directorios de la aplicación entre los discos locales de dos servidores estándar e integra en un único producto la conmutación por error, la dirección IP virtual y la supervisión de la aplicación, sin SAN ni disco de quórum. Un clúster de disco compartido sigue siendo pertinente cuando ya existe una SAN y un equipo de TI gestiona bases de datos muy grandes."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Sin recursos compartidos vs. disco compartido {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Arquitectura sin recursos compartidos frente a disco compartido en HA: cómo SafeKit replica los datos entre servidores para evitar costes de SAN y simplificar la conmutación.

</div>

![Arquitectura sin recursos compartidos con discos locales replicados frente a arquitectura de disco compartido con una sola cabina de discos](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![Arquitectura SafeKit sin recursos compartidos con almacenamiento local replicado frente a un cluster de disco compartido](/images/es/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Arquitectura sin recursos compartidos frente a arquitectura de disco compartido para clústeres de alta disponibilidad {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Descripción general {#overview}

Este artículo compara dos arquitecturas para clústeres de alta disponibilidad: la arquitectura sin recursos compartidos y la arquitectura de disco compartido. Explica sus ventajas y desventajas. Cubre las limitaciones del hardware, el impacto en la organización de los datos de la aplicación, el tiempo de recuperación y la simplicidad de la implementación.


Las tablas comparativas que se muestran a continuación detallan las diferencias entre una arquitectura de disco compartido y SafeKit. Este producto de clustering de software implementa una arquitectura sin recursos compartidos.

### ¿Qué es una arquitectura de disco compartido? {#what-is-a-shared-disk-architecture}

Una arquitectura de disco compartido se basa en dos servidores que comparten un disco. En caso de error de hardware o software, la aplicación se reinicia automáticamente en el otro servidor. El clúster de conmutación por error Microsoft es un ejemplo de una arquitectura de disco compartido. Para obtener más información, consulte [Requisitos de hardware de clúster de conmutación por error](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

Otros clústeres de conmutación por error de disco compartido habituales son los clústeres Pacemaker como Red Hat Enterprise Linux High Availability y SUSE Linux Enterprise High Availability, Veritas InfoScale, NEC EXPRESSCLUSTER X y VMware vSphere HA con datastores compartidos. Fabricantes de servidores como Dell también documentan configuraciones de clúster PowerEdge que combinan sus servidores y cabinas de almacenamiento compartido con el clúster de conmutación por error de Microsoft. Para la alta disponibilidad de máquinas virtuales completas, consulte [HA de VM frente a HA de aplicaciones](</es/best-practises/vm-ha-vs-application-ha/>).

La mayoría de estos productos también ofrecen una opción de replicación de discos que evita el almacenamiento compartido:

Producto | Configuración de disco compartido | Opción de replicación de discos
---|---|---
Windows Server Failover Clustering | SAN o Cluster Shared Volumes | Storage Replica, Storage Spaces Direct o SIOS DataKeeper Cluster Edition
Pacemaker | Volúmenes LVM compartidos o GFS2 | DRBD
Veritas InfoScale | Grupos de discos compartidos | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Recursos de disco en un disco compartido | Recursos de disco espejo, o recursos de disco híbrido que replican un disco compartido en otro sitio

Estas opciones replican los datos a nivel de bloque. Las diferencias con la replicación de archivos a nivel de byte de SafeKit se explican en [Replicación de archivos a nivel de byte frente a replicación de discos a nivel de bloque](</es/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

Esta arquitectura suele tener limitaciones de hardware: almacenamiento compartido externo específico, tarjetas específicas dentro de los servidores y conmutadores específicos entre los servidores y el almacenamiento compartido.

Una arquitectura de disco compartido tiene un fuerte impacto en la organización de los datos de la aplicación. Todos los datos de la aplicación deben estar ubicados en el disco compartido, de modo que la aplicación pueda reiniciarse después de una conmutación por error.

Además, en caso de conmutación por error, suele ejecutarse un procedimiento de recuperación del sistema de archivos en el disco compartido. Esto aumenta el objetivo de tiempo de recuperación (RTO).

Finalmente, la solución no es fácil de configurar. Se requieren conocimientos de hardware para configurar el hardware específico. También se requieren conocimientos de aplicaciones para colocar los datos de la aplicación en el disco compartido.

### ¿Qué es una arquitectura sin recursos compartidos? {#what-is-a-shared-nothing-architecture-}

Una arquitectura sin recursos compartidos se basa en dos servidores que replican datos en tiempo real. En caso de fallo de hardware o software, la aplicación se reinicia automáticamente en el otro servidor. SafeKit es un ejemplo de una arquitectura sin recursos compartidos.

Existen dos tipos de replicación de datos: la replicación de archivos a nivel de byte y la replicación de discos a nivel de bloque. Para obtener más información, consulte [Replicación de archivos a nivel de byte frente a replicación de discos a nivel de bloque](</es/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). Este artículo considera la replicación de archivos a nivel de byte, ya que tiene muchas ventajas sobre la replicación de discos a nivel de bloque.

La arquitectura sin recursos compartidos no tiene restricciones de hardware. Los servidores pueden ser físicos o virtuales, con cualquier tipo de organización de disco. La replicación de archivos en tiempo real se ejecuta a través de la red estándar entre los servidores. [La replicación síncrona](</es/best-practises/synchronous-replication-vs-asynchronous-replication/>) garantiza la pérdida cero de datos.

Esta arquitectura no tiene ningún impacto en la organización de los datos de la aplicación. Por ejemplo, la replicación de archivos en tiempo real funciona incluso si los datos de la aplicación están en el disco del sistema.

En caso de conmutación por error, el objetivo de tiempo de recuperación (RTO) se reduce al tiempo de reinicio de la aplicación. La aplicación se reinicia en los archivos replicados del servidor secundario.

Finalmente, la solución es muy sencilla de configurar. Solo hay que configurar las rutas de los directorios que se van a replicar.

## Arquitectura sin recursos compartidos frente a arquitectura de disco compartido: ventajas y desventajas {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-es  %}}

## Preguntas frecuentes: clúster sin recursos compartidos o clúster de disco compartido {#faq-shared-nothing-vs-shared-disk-cluster}

### ¿Puede SafeKit sustituir a un clúster de conmutación por error de disco compartido como Windows Server Failover Clustering o Pacemaker? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Sí, para una aplicación que se ejecuta en dos servidores y cuyos datos pueden replicarse.** Windows Server Failover Clustering, Pacemaker y Veritas InfoScale suelen basarse en una cabina de discos compartida (SAN), o en un producto de replicación de discos independiente, para los datos de la aplicación. SafeKit replica en tiempo real los directorios de la aplicación entre los discos locales de dos servidores estándar e integra en un único producto la conmutación por error, la dirección IP virtual y la supervisión de la aplicación, sin SAN ni disco de quórum. Un clúster de disco compartido sigue siendo pertinente cuando ya existe una SAN y un equipo de TI gestiona bases de datos muy grandes.

Microsoft y Windows Server son marcas comerciales de Microsoft Corporation. Red Hat es una marca comercial de Red Hat, Inc. SUSE es una marca comercial de SUSE LLC. Veritas e InfoScale son marcas comerciales de sus respectivos propietarios. VMware y vSphere son marcas comerciales de Broadcom Inc. DRBD es una marca comercial de LINBIT. EXPRESSCLUSTER es una marca comercial de NEC Corporation. Dell y PowerEdge son marcas comerciales de Dell Inc. SIOS DataKeeper es una marca comercial de SIOS Technology Corp.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}