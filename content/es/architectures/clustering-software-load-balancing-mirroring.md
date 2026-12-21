---
title: "Clúster con balanceo de carga y mirroring"
canonical: "https://safekit.eviden.com/es/architectures/clustering-software-load-balancing-mirroring/"
description: "Combine los módulos farm y mirror de SafeKit: el equilibrio de carga escala el front-end y la replicación síncrona protege los datos del back-end, en Windows y Linux."
category: "architectures"
lang: "es"
topics: "Alta disponibilidad y escalabilidad de aplicaciones web y de bases de datos críticas con el software de clúster SafeKit"
hashpart: "high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software"
translation: "translate_md 2026-11-21.2 | glossaire 2026-11-21.11 | Translation LLM | 51 expressions"
image: "/images/en/safekit-clustering-software-load-balancing-mirroring.jpg"
display_image: "/images/en/safekit-clustering-software-load-balancing-mirroring.webp"
image_alt: "Arquitectura SafeKit multinivel: clúster farm web con balanceo de carga por software en los servidores, conectado a un clúster mirror de base de datos que replica discos locales en tiempo real"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Clúster con balanceo de carga y mirroring {#cluster-with-load-balancing-and-mirroring}

<div class="hero">

<div class="hero-copy">

Combine los módulos farm y mirror de SafeKit: el equilibrio de carga escala el front-end y la replicación síncrona protege los datos del back-end, en Windows y Linux.

</div>

![Arquitectura SafeKit multinivel: clúster farm web con balanceo de carga por software en los servidores, conectado a un clúster mirror de base de datos que replica discos locales en tiempo real](/images/en/safekit-clustering-software-load-balancing-mirroring.webp)

</div>

## Alta disponibilidad y escalabilidad de aplicaciones web y de bases de datos críticas con el software de clúster SafeKit {#high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software}

### Equilibrio de carga, duplicación y conmutación por error {#load-balancing-mirroring-and-failover}


![Clustering SafeKit con balanceo de carga y duplicación](/images/en/safekit-farm-mirror-300-4.png "w:300")


### Ejemplo con el software de clúster SafeKit {#example-with-the-safekit-clustering-software}

Por ejemplo, con el software de clúster SafeKit, puede implementar el equilibrio de carga para IIS y la duplicación para Microsoft SQL Server.

Para ello, implemente un módulo <span class="notranslate farm-term" translate="no">farm</span> para IIS y un módulo mirror para Microsoft SQL Server. Cada módulo se configura con su propia dirección IP virtual y sus propios scripts de reinicio.

Los dos módulos se pueden implementar en un único clúster de dos servidores, donde se ejecutan IIS y Microsoft SQL Server. Alternativamente, los dos módulos se pueden implementar en dos clústeres separados con diferentes servidores.

Con el software de clúster SafeKit, la implementación en los mismos servidores o en servidores diferentes funciona exactamente de la misma manera.

### Solución de alta disponibilidad y escalabilidad {#high-availability-and-scalability-solution}

El software de clúster SafeKit proporciona una solución sencilla de alta disponibilidad y escalabilidad para aplicaciones web y de bases de datos críticas.

El equilibrio de carga de la red, la duplicación de datos en tiempo real y la conmutación por error de las aplicaciones se gestionan de forma coherente en un único producto.

A diferencia del clustering de hardware, el software de clúster SafeKit no requiere discos compartidos, SAN replicadas, balanceadores de carga de hardware ni ediciones Enterprise de sistemas operativos o bases de datos.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}