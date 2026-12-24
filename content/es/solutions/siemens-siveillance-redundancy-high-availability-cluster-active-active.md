---
title: "Redundancia de Siemens Siveillance Suite con failover automático"
canonical: "https://safekit.eviden.com/es/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Alta disponibilidad para la suite Siemens Siveillance: SafeKit replica máquinas virtuales Hyper-V entre dos servidores activos con conmutación por error automática."
category: "solutions"
lang: "es"
topics: "SafeKit: clúster Hyper-V de 2 nodos sin SAN, ¿Cómo funciona el clúster Hyper-V de SafeKit?, Limitaciones de alta disponibilidad SafeKit, Comparación: SafeKit frente al clustering nativo de Hyper-V, Guía en vídeo: configurar un clúster Hyper-V de SafeKit, ¿Cómo implementa SafeKit un clúster de alta disponibilidad para Siemens Siveillance sin SAN?, SafeKit una solución reconocida en el mercado de la seguridad"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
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
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Redundancia de Siemens Siveillance Suite con failover automático {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad para la suite Siemens Siveillance: SafeKit replica máquinas virtuales Hyper-V entre dos servidores activos con conmutación por error automática.

Explore la solución y los detalles de configuración a continuación.

</div>

![Sala de control de videovigilancia protegida por SafeKit: muro de vídeo y cámaras conectados a dos servidores redundantes con replicación en tiempo real](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-es app="Siemens Siveillance"  %}}
 

### Notas {#notes}

  * Para Siveillance VMS y los servidores de grabación, utilice el mecanismo de conmutación por error integrado y no SafeKit. Los grabadores se pueden ejecutar a nivel de host en ambos servidores físicos, o en 2 máquinas virtuales en ambos servidores físicos (no replicados por SafeKit).
  * Existe otra solución para **💡 [Siemens Siveillance VMS](</es/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** a nivel de aplicación que puede funcionar en cualquier infraestructura (servidores físicos, cualquier hipervisor, incluido **VMware**...).



{{%  insert-safekit-siemens-license-es app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}