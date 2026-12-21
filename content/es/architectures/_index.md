---
title: "Arquitecturas de clúster SafeKit"
canonical: "https://safekit.eviden.com/es/architectures/"
description: "Arquitecturas de clúster SafeKit: clústeres mirror con replicación en tiempo real, clústeres farm con equilibrio de carga, activo-activo y redundancia N-1, sin SAN."
category: "architectures"
lang: "es"
topics: "¿Cuáles son las diferentes arquitecturas de alta disponibilidad y los diferentes clústeres de software con SafeKit?, ¿Cómo crear clústeres de alta disponibilidad con SafeKit?"
hashpart: "what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit, how-to-build-high-availability-clusters-with-safekit"
translation: "translate_md 2026-11-06.18 | glossaire 2026-11-06.13 | Translation LLM | 15 expressions"
image: "/images/en/safekit-high-availability-architectures.jpg"
display_image: "/images/en/safekit-high-availability-architectures.webp"
image_alt: "Arquitecturas de alta disponibilidad con SafeKit: clúster mirror, clúster farm, clúster activo-activo y redundancia N-1"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "CollectionPage"
---

# Arquitecturas de clúster SafeKit {#safekit-cluster-architectures}

<div class="hero">

<div class="hero-copy">

Arquitecturas de clúster SafeKit: clústeres mirror con replicación en tiempo real, clústeres farm con equilibrio de carga, activo-activo y redundancia N-1, sin SAN.

</div>

![Arquitecturas de alta disponibilidad con SafeKit: clúster mirror, clúster farm, clúster activo-activo y redundancia N-1](/images/en/safekit-high-availability-architectures.webp)

</div>

## ¿Cuáles son las diferentes arquitecturas de alta disponibilidad y los diferentes clústeres de software con SafeKit? {#what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit}

### Clúster mirror {#mirror-cluster}


![clúster mirror SafeKit](/images/en/safekit-prim-second-300.png "w:300")


[Más información](</es/architectures/file-replication-byte-level-with-failover-mirror-cluster/>)

### Clúster <span class="notranslate farm-term" translate="no">farm</span> {#farm-cluster}


![clúster farm SafeKit](/images/en/safekit-up-up-up-300.png "w:300")


[Más información](</es/architectures/network-load-balancing-cluster/>)

### <span class="notranslate farm-term" translate="no">Farm</span> + clúster mirror {#farmmirror-cluster}


![Clúster farm y clúster mirror de SafeKit](/images/en/safekit-farm-mirror-300-4.png "w:300")


[Más información](</es/architectures/clustering-software-load-balancing-mirroring/>)

### Clúster activo/activo {#activeactive-cluster}


![Clúster activo-activo SafeKit con replicación en tiempo real](/images/en/safekit-mirror-mirror-300-1.png "w:300")


[Más información](</es/architectures/active-active-cluster-real-time-replication/>)

### Clúster N-1 {#n-1-cluster}


![Clúster de redundancia SafeKit N-1](/images/en/safekit-n-1-300-3.png "w:300")


[Más información](</es/architectures/n-1-redundancy/>)

## ¿Cómo crear clústeres de alta disponibilidad con SafeKit? {#how-to-build-high-availability-clusters-with-safekit}

### Utilizar módulos de aplicación {#use-high-availability-modules}

Un módulo de aplicación es una personalización de SafeKit para una aplicación. Hay dos tipos de módulos: el módulo mirror con replicación de datos en tiempo real y conmutación por error, y el módulo <span class="notranslate farm-term" translate="no">farm</span> con equilibrio de carga y conmutación por error.

Si implementa un módulo mirror en 2 servidores, entonces crea un clúster mirror y si implementa un módulo <span class="notranslate farm-term" translate="no">farm</span> en N servidores, entonces crea un clúster <span class="notranslate farm-term" translate="no">farm</span>.

Varios módulos de aplicación pueden implementarse en los mismos servidores. Por lo tanto, se pueden implementar arquitecturas de clúster avanzadas como las presentadas anteriormente (<span class="notranslate farm-term" translate="no">farm</span> + mirror, activo/activo, N-1).

### ¿Qué es un módulo de aplicación? {#what-is-an-application-module}

En la práctica, un módulo de aplicación es un archivo «.Safe» (tipo zip) que incluye:

1 - el archivo de configuración userconfig.xml, que contiene:

  * dirección IP virtual del clúster,
  * directorios de archivos para replicar en tiempo real (para un módulo mirror),
  * criterios de equilibrio de carga de la red (para un módulo <span class="notranslate farm-term" translate="no">farm</span>),
  * Configuración de los detectores de fallos de software y hardware


2 - los scripts para iniciar y detener la aplicación.

### Implementación "plug and play" de módulos de aplicación {#plug-and-play-deployment-of-high-availability-modules}

Una vez que un módulo de aplicación se configura y se prueba con una aplicación, su implementación no requiere conocimientos informáticos específicos:

  1. Instale la aplicación en 2 servidores estándar (físicos o virtuales)
  2. Instale el software SafeKit en ambos servidores
  3. Instale el módulo de la aplicación en ambos servidores.



{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}