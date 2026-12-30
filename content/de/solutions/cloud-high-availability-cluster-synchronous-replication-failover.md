---
title: "Cloud: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "Hochverfügbarkeit in jeder Cloud mit SafeKit: synchrone Replikation und automatisches Failover zwischen zwei Windows- oder Linux-VMs, ohne gemeinsame Cloud-Festplatte."
category: "solutions"
lang: "de"
topics: "Shared-Nothing-Hochverfügbarkeit für die Cloud: ohne gemeinsamen Datenträger und ohne Datenverlust, Wie funktioniert der SafeKit-Mirror-Cluster für die Cloud?, Einschränkungen der SafeKit-Hochverfügbarkeit, Vergleich: SafeKit und native Cloud-HA/DR-Lösungen, Videoanleitung: einen SafeKit-Mirror-HA-Cluster konfigurieren, FAQ: Wie implementiert SafeKit einen Shared-Nothing-Hochverfügbarkeitscluster für die Cloud?, Native HA- und DR-Optionen nach Cloud-Anbieter"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Cloud: Hochverfügbarkeit ohne Datenverlust {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Hochverfügbarkeit in jeder Cloud mit SafeKit: synchrone Replikation und automatisches Failover zwischen zwei Windows- oder Linux-VMs, ohne gemeinsame Cloud-Festplatte.

Entdecken Sie unten die Lösungen und Konfigurationsdetails.

</div>

![Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-de app="Cloud" guide="/de/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/de/safekit-cloud-app-1024.svg"  %}}

## Native HA- und DR-Optionen nach Cloud-Anbieter {#native-ha-dr-options-by-cloud-provider}

Jeder Cloud-Anbieter bietet native Bausteine für die Notfallwiederherstellung und für die Datenredundanz zwischen Availability Zones:

Bedarf | Azure | AWS | Google Cloud  
---|---|---|---  
Asynchrone Notfallwiederherstellung | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Synchron zwischen Zonen replizierter Datenträger | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
Dateispeicher über mehrere Zonen | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regional)  
Virtuelle IP | Azure Load Balancer | Network Load Balancer (oder Routing-Tabelle) | Internal passthrough Network Load Balancer  

Diese Bausteine replizieren Daten oder verschieben eine IP-Adresse, erkennen aber keinen Anwendungsausfall. Sie müssen weiterhin den Datenträger umschalten, die Anwendung neu starten und die virtuelle IP umleiten. **SafeKit** erledigt diese drei Schritte auf jeder Cloud und lokal auf dieselbe Weise. Siehe die Seiten zu [Azure](</de/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), [AWS](</de/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) und [Google Cloud](</de/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}