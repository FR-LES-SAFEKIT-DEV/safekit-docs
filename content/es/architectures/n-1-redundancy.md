---
title: "Redundancia N-1: un respaldo para N servidores"
canonical: "https://safekit.eviden.com/es/architectures/n-1-redundancy/"
description: "Redundancia N-1 con SafeKit: N aplicaciones en N+1 servidores comparten un único servidor de respaldo, con replicación en tiempo real y conmutación automática, sin SAN."
category: "architectures"
lang: "es"
topics: "Alta disponibilidad con replicación de datos y conmutación por error de aplicaciones de N servidores a 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 51 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "Redundancia N-1 con SafeKit: tres servidores primarios replican sus aplicaciones en un único servidor de respaldo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Redundancia N-1: un respaldo para N servidores {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

Redundancia N-1 con SafeKit: N aplicaciones en N+1 servidores comparten un único servidor de respaldo, con replicación en tiempo real y conmutación automática, sin SAN.

</div>

![Redundancia N-1 con SafeKit: tres servidores primarios replican sus aplicaciones en un único servidor de respaldo](/images/en/safekit-n-1-redundancy.webp)

</div>

## Alta disponibilidad con replicación de datos y conmutación por error de aplicaciones de N servidores a 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### Redundancia N-1 {#n-1-redundancy}


![Clúster de redundancia N-1 con SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### ¿Cómo funciona la redundancia N-1? {#how-the-n-1-redundancy-works}

SafeKit proporciona un clúster de redundancia N-1 sencillo: N aplicaciones se ejecutan en N servidores primarios, y un único servidor de respaldo toma el control en caso de fallo. En un clúster de redundancia N-1 SafeKit, cada aplicación trabaja en sus propios directorios replicados.

A diferencia de un [clúster activo-activo](</es/architectures/active-active-cluster-real-time-replication/>), cuando un servidor principal falla, el servidor de respaldo no tiene que gestionar una carga de trabajo doble.

Esto supone que solo falla un servidor primario a la vez en el clúster de redundancia N-1. La solución también puede gestionar varios fallos de servidor primario al mismo tiempo. En este caso, el único servidor de respaldo ejecuta la carga de trabajo combinada de todos los servidores fallidos.

### ¿Cómo implementar la redundancia N-1? {#how-to-implement-n-1-redundancy}

Para configurar un clúster de redundancia N-1 SafeKit, simplemente implemente N módulos mirror en N+1 servidores.

Notas:

  * Todas las aplicaciones (Appli1, Appli2, Appli3) deben instalarse en el servidor de respaldo para la conmutación por error de la aplicación.
  * Cada módulo mirror tiene su propia dirección IP virtual, sus propios directorios de archivos replicados y sus propios scripts de recuperación.



### ¿Por qué la redundancia N-1 es especialmente adecuada para máquinas virtuales y contenedores? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

La redundancia N-1 es especialmente adecuada para aplicaciones que se ejecutan en máquinas virtuales Hyper-V o KVM, o en contenedores Docker o Podman. Tras una conmutación por error, aplicaciones de distintos servidores primarios se ejecutan en el mismo servidor de respaldo. Aislada en su propia máquina virtual o en su propio contenedor, cada aplicación no puede interferir con las demás: sin conflictos de puertos, archivos, bibliotecas, versiones ni parámetros del sistema.

Soluciones SafeKit para estos entornos:

  * [Alta disponibilidad de Hyper-V](</es/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidad de KVM](</es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidad de Docker](</es/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidad de Podman](</es/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}