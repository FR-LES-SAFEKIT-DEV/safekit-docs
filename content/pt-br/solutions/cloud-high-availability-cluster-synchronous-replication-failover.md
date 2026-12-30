---
title: "Alta disponibilidade na nuvem sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "Alta disponibilidade em qualquer nuvem com SafeKit: replicação síncrona e failover automático entre duas VMs Windows ou Linux, sem disco compartilhado na nuvem."
category: "solutions"
lang: "pt-br"
topics: "Alta disponibilidade sem compartilhamento para a nuvem: sem disco compartilhado e sem perda de dados, Como funciona o cluster mirror SafeKit para a nuvem?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit e as soluções nativas de HA/DR na nuvem, Guia em vídeo: configurar um cluster HA mirror SafeKit, FAQ: como o SafeKit implementa um cluster de alta disponibilidade sem compartilhamento para a nuvem?, Opções nativas de HA e DR por provedor de nuvem"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilidade em nuvem com SafeKit: dois servidores em duas zonas de disponibilidade de nuvem com replicação em tempo real e failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Alta disponibilidade na nuvem sem perda de dados {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade em qualquer nuvem com SafeKit: replicação síncrona e failover automático entre duas VMs Windows ou Linux, sem disco compartilhado na nuvem.

Explore as soluções e os detalhes de configuração abaixo.

</div>

![Alta disponibilidade em nuvem com SafeKit: dois servidores em duas zonas de disponibilidade de nuvem com replicação em tempo real e failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-pt-br app="Cloud" guide="/pt-br/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/pt-br/safekit-cloud-app-1024.svg"  %}}

## Opções nativas de HA e DR por provedor de nuvem {#native-ha-dr-options-by-cloud-provider}

Cada provedor de nuvem oferece componentes nativos para recuperação de desastres e para redundância de dados entre zonas de disponibilidade:

Necessidade | Azure | AWS | Google Cloud  
---|---|---|---  
Recuperação de desastres assíncrona | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Disco replicado de forma síncrona entre zonas | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
Armazenamento de arquivos multizona | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regional)  
IP virtual | Azure Load Balancer | Network Load Balancer (ou tabela de rotas) | Internal passthrough Network Load Balancer  

Esses componentes replicam dados ou movem um endereço IP, mas não detectam a falha de uma aplicação. Ainda é preciso fazer o failover do disco, reiniciar a aplicação e redirecionar o IP virtual. O **SafeKit** realiza essas três etapas da mesma forma em todas as nuvens e no local. Consulte as páginas dedicadas ao [Azure](</pt-br/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), à [AWS](</pt-br/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) e ao [Google Cloud](</pt-br/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}