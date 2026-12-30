---
title: "Cloud: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "Hoge beschikbaarheid in elke cloud met SafeKit: synchrone replicatie en automatische failover tussen twee Windows- of Linux-VM's, zonder gedeelde cloudschijf."
category: "solutions"
lang: "nl"
topics: "Shared-nothing hoge beschikbaarheid voor de cloud: geen gedeelde schijf en geen gegevensverlies, Hoe werkt het SafeKit mirror-cluster voor de cloud?, Beperkingen van de hoge beschikbaarheid van SafeKit, Vergelijking: SafeKit versus native HA/DR-oplossingen in de cloud, Videogids: een SafeKit mirror HA-cluster configureren, FAQ: hoe implementeert SafeKit een shared-nothing-cluster met hoge beschikbaarheid voor de cloud?, Native HA- en DR-opties per cloudprovider"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Hoge beschikbaarheid in de cloud met SafeKit: twee servers in twee cloudbeschikbaarheidszones met realtime replicatie en failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Cloud: hoge beschikbaarheid zonder dataverlies {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid in elke cloud met SafeKit: synchrone replicatie en automatische failover tussen twee Windows- of Linux-VM's, zonder gedeelde cloudschijf.

Bekijk hieronder de oplossingen en configuratiedetails.

</div>

![Hoge beschikbaarheid in de cloud met SafeKit: twee servers in twee cloudbeschikbaarheidszones met realtime replicatie en failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-nl app="Cloud" guide="/nl/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/nl/safekit-cloud-app-1024.svg"  %}}

## Native HA- en DR-opties per cloudprovider {#native-ha-dr-options-by-cloud-provider}

Elke cloudprovider biedt native bouwstenen voor noodherstel en voor gegevensredundantie tussen beschikbaarheidszones:

Behoefte | Azure | AWS | Google Cloud  
---|---|---|---  
Asynchroon noodherstel | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Synchroon tussen zones gerepliceerde schijf | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
Bestandsopslag over meerdere zones | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regionaal)  
Virtueel IP-adres | Azure Load Balancer | Network Load Balancer (of routetabel) | Internal passthrough Network Load Balancer  

Deze bouwstenen repliceren gegevens of verplaatsen een IP-adres, maar detecteren geen applicatiestoring. U moet nog steeds de schijf omschakelen, de applicatie herstarten en het virtuele IP-adres omleiden. **SafeKit** voert deze drie stappen op dezelfde manier uit in elke cloud en on-premises. Zie de pagina's over [Azure](</nl/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), [AWS](</nl/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) en [Google Cloud](</nl/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}