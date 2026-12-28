---
title: "Sin recursos compartidos vs. disco compartido"
canonical: "https://safekit.eviden.com/es/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Arquitectura sin recursos compartidos frente a arquitectura de disco compartido para alta disponibilidad: cómo SafeKit replica datos entre servidores y evita los costes SAN."
category: "best-practises"
lang: "es"
topics: "Arquitectura sin recursos compartidos frente a arquitectura de disco compartido para clústeres de alta disponibilidad, Arquitectura sin recursos compartidos frente a arquitectura de disco compartido: ventajas y desventajas"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons"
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

Esta arquitectura tiene limitaciones de hardware: almacenamiento compartido externo específico, tarjetas específicas dentro de los servidores y conmutadores específicos entre los servidores y el almacenamiento compartido.

Una arquitectura de disco compartido tiene un fuerte impacto en la organización de los datos de la aplicación. Todos los datos de la aplicación deben estar ubicados en el disco compartido, de modo que la aplicación pueda reiniciarse después de una conmutación por error.

Además, en caso de conmutación por error, debe ejecutarse un procedimiento de recuperación del sistema de archivos en el disco compartido. Esto aumenta el objetivo de tiempo de recuperación (RTO).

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

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}