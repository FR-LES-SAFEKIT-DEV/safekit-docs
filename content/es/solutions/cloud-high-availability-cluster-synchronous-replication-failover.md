---
title: "Alta disponibilidad en la nube sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "Alta disponibilidad en cualquier nube con SafeKit: replicación síncrona y conmutación por error automática entre dos VM Windows o Linux, sin disco compartido cloud."
category: "solutions"
lang: "es"
topics: "Alta disponibilidad sin compartir para la nube: sin disco compartido y sin pérdida de datos, ¿Cómo funciona el clúster mirror de SafeKit para la nube?, Limitaciones de la alta disponibilidad de SafeKit, Comparación: SafeKit frente a las soluciones HA/DR nativas de la nube, Guía en vídeo: configurar un clúster HA mirror de SafeKit, Preguntas frecuentes: ¿cómo implementa SafeKit un clúster de alta disponibilidad sin compartir para la nube?, Opciones nativas de HA y DR por proveedor de nube"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilidad en la nube con SafeKit: dos servidores en dos zonas de disponibilidad de nube con replicación en tiempo real y conmutación por error"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Alta disponibilidad en la nube sin pérdida de datos {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad en cualquier nube con SafeKit: replicación síncrona y conmutación por error automática entre dos VM Windows o Linux, sin disco compartido cloud.

Explore las soluciones y los detalles de configuración a continuación.

</div>

![Alta disponibilidad en la nube con SafeKit: dos servidores en dos zonas de disponibilidad de nube con replicación en tiempo real y conmutación por error](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-es app="Cloud" guide="/es/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/es/safekit-cloud-app-1024.svg"  %}}

## Opciones nativas de HA y DR por proveedor de nube {#native-ha-dr-options-by-cloud-provider}

Cada proveedor de nube ofrece componentes nativos para la recuperación ante desastres y para la redundancia de datos entre zonas de disponibilidad:

Necesidad | Azure | AWS | Google Cloud  
---|---|---|---  
Recuperación ante desastres asíncrona | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Disco replicado de forma síncrona entre zonas | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
Almacenamiento de archivos multizona | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regional)  
IP virtual | Azure Load Balancer | Network Load Balancer (o tabla de rutas) | Internal passthrough Network Load Balancer  

Estos componentes replican datos o mueven una dirección IP, pero no detectan el fallo de una aplicación. Todavía hay que conmutar el disco, reiniciar la aplicación y redirigir la IP virtual. **SafeKit** realiza estos tres pasos de la misma forma en todas las nubes y en las instalaciones locales. Consulte las páginas dedicadas a [Azure](</es/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), [AWS](</es/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) y [Google Cloud](</es/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}