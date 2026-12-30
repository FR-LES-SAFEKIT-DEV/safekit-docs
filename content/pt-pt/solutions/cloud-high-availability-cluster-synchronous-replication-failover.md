---
title: "Alta disponibilidade na cloud sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "Alta disponibilidade em qualquer cloud com SafeKit: replicação síncrona e failover automático entre duas VMs Windows ou Linux, sem disco partilhado na cloud."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade sem partilha para a cloud: sem disco partilhado e sem perda de dados, Como funciona o cluster mirror SafeKit para a cloud?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit e as soluções nativas de HA/DR na cloud, Guia em vídeo: configurar um cluster HA mirror SafeKit, FAQ: como implementa o SafeKit um cluster de alta disponibilidade sem partilha para a cloud?, Opções nativas de HA e DR por fornecedor de nuvem"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilidade cloud com SafeKit: dois servidores em duas zonas de disponibilidade cloud com replicação em tempo real e failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Alta disponibilidade na cloud sem perda de dados {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade em qualquer cloud com SafeKit: replicação síncrona e failover automático entre duas VMs Windows ou Linux, sem disco partilhado na cloud.

Explore as soluções e os detalhes de configuração abaixo.

</div>

![Alta disponibilidade cloud com SafeKit: dois servidores em duas zonas de disponibilidade cloud com replicação em tempo real e failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-pt-pt app="Cloud" guide="/pt-pt/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/pt-pt/safekit-cloud-app-1024.svg"  %}}

## Opções nativas de HA e DR por fornecedor de nuvem {#native-ha-dr-options-by-cloud-provider}

Cada fornecedor de nuvem oferece componentes nativos para recuperação de desastres e para redundância de dados entre zonas de disponibilidade:

Necessidade | Azure | AWS | Google Cloud  
---|---|---|---  
Recuperação de desastres assíncrona | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Disco replicado de forma síncrona entre zonas | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
Armazenamento de ficheiros multizona | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regional)  
IP virtual | Azure Load Balancer | Network Load Balancer (ou tabela de rotas) | Internal passthrough Network Load Balancer  

Estes componentes replicam dados ou movem um endereço IP, mas não detetam a falha de uma aplicação. Continua a ser preciso fazer o failover do disco, reiniciar a aplicação e redirecionar o IP virtual. O **SafeKit** realiza estes três passos da mesma forma em todas as nuvens e no local. Consulte as páginas dedicadas ao [Azure](</pt-pt/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), à [AWS](</pt-pt/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) e ao [Google Cloud](</pt-pt/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}