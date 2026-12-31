---
title: "Clúster activo-activo con replicación en tiempo real"
canonical: "https://safekit.eviden.com/es/architectures/active-active-cluster-real-time-replication/"
description: "Clúster SafeKit activo-activo: dos servidores se respaldan mutuamente con varios módulos mirror, replicación síncrona y conmutación por error mutua."
category: "architectures"
lang: "es"
topics: "¿Cómo funciona un clúster activo-activo con replicación en tiempo real?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 51 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Clúster activo-activo con SafeKit: dos servidores ejecutan cada uno su propia aplicación, con replicación en tiempo real y conmutación por error mutua"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Clúster activo-activo con replicación en tiempo real {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

Clúster SafeKit activo-activo: dos servidores se respaldan mutuamente con varios módulos mirror, replicación síncrona y conmutación por error mutua en Windows y Linux.

</div>

![Clúster activo-activo con SafeKit: dos servidores ejecutan cada uno su propia aplicación, con replicación en tiempo real y conmutación por error mutua](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## ¿Cómo funciona un clúster activo-activo con replicación en tiempo real? {#how-the-active-active-cluster-with-real-time-replication-works}

### Clúster activo-activo con replicación en tiempo real {#active--active-cluster-with-real-time-replication}

Dos servidores ejecutan aplicaciones y se respaldan mutuamente. Esto se llama conmutación por error mutua: cada servidor es la copia de seguridad del otro servidor. Cada aplicación utiliza sus propios directorios de archivos replicados.


![Clúster activo-activo SafeKit con replicación en tiempo real](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Si un servidor falla en un clúster activo-activo, todas las aplicaciones se ejecutan en el servidor restante. Cuando el servidor fallido se reinicia, cada aplicación vuelve a su servidor primario predeterminado.

### ¿Cómo funciona? {#how-it-works}

Para configurar un clúster activo-activo con SafeKit, simplemente implemente dos módulos mirror con replicación en tiempo real. Cada módulo mirror tiene su propia configuración: una dirección IP virtual, directorios replicados en tiempo real y scripts de reinicio.

Notas:

  * Ambas aplicaciones (Appli1 y Appli2) deben estar instaladas en cada servidor para la conmutación por error de la aplicación.
  * Esta arquitectura no se limita a dos aplicaciones. Puede implementar hasta 25 módulos de aplicación en los mismos dos servidores.
  * Cada módulo mirror tiene su propia dirección IP virtual, sus propios directorios de archivos replicados y sus propios scripts de recuperación.


### ¿Por qué un clúster activo-activo es especialmente adecuado para máquinas virtuales y contenedores? {#why-active-active-suits-virtual-machines-and-containers}

Un clúster activo-activo es especialmente adecuado para aplicaciones que se ejecutan en máquinas virtuales Hyper-V o KVM, o en contenedores Docker o Podman. Tras una conmutación por error, todas las aplicaciones se ejecutan en el mismo servidor. Aislada en su propia máquina virtual o en su propio contenedor, cada aplicación no puede interferir con las demás: sin conflictos de puertos, archivos, bibliotecas, versiones ni parámetros del sistema.

Soluciones SafeKit para estos entornos:

  * [Alta disponibilidad de Hyper-V](</es/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidad de KVM](</es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidad de Docker](</es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidad de Podman](</es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Ejemplo de un clúster activo-activo {#example-of-an-active-active-cluster}

La solución [Hyper-V](</es/solutions/hyper-v-replication-automatic-failover-load-balancing/>) o [KVM](</es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>) es un ejemplo de clúster activo-activo. Esta solución proporciona replicación, conmutación por error automática y equilibrio de carga de máquinas virtuales. En este clúster, N módulos mirror replican N máquinas virtuales entre dos servidores físicos.

En esta configuración, cada módulo mirror replica una máquina virtual completa y la reinicia si se produce un error.

Este tipo de módulo no necesita una dirección IP virtual. Cuando la máquina virtual se reinicia en el otro servidor, su propia dirección IP se mueve con ella automáticamente.

En esta arquitectura, la aplicación crítica se instala dentro de una máquina virtual.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}