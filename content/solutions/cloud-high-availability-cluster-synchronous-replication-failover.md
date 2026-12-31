---
title: "Cloud high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
aliases:
  - "/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "High availability in any cloud with SafeKit: synchronous replication and automatic failover between two Windows or Linux VMs, with no cloud shared disk."
category: "solutions"
lang: "en"
topics: "Shared-nothing high availability for the cloud: no shared disk and no data loss, How does the SafeKit mirror cluster work for the cloud?, SafeKit High Availability Limitations, Comparison: SafeKit vs. native cloud HA/DR solutions, Video guide: configuring a SafeKit mirror HA cluster, FAQ: how does SafeKit implement a shared-nothing high availability cluster for the cloud?, Native HA and DR options by cloud provider"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Cloud high availability with SafeKit: two servers in two cloud availability zones with real-time replication and failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# Cloud high availability with zero data loss {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

High availability in any cloud with SafeKit: synchronous replication and automatic failover between two Windows or Linux VMs, with no cloud shared disk.

Explore the solutions and configuration details below.

</div>

![Cloud high availability with SafeKit: two servers in two cloud availability zones with real-time replication and failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-en app="Cloud" guide="/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/en/safekit-cloud-app-1024.svg"  %}}

## Native HA and DR options by cloud provider {#native-ha-dr-options-by-cloud-provider}

Each cloud provider offers native building blocks for disaster recovery and for data redundancy between Availability Zones:

Need | Azure | AWS | Google Cloud  
---|---|---|---  
Asynchronous disaster recovery | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
Disk replicated synchronously between zones | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
File storage across zones | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (regional)  
Virtual IP | Azure Load Balancer | Network Load Balancer (or route table) | Internal passthrough Network Load Balancer  

These building blocks replicate data or move an IP address, but they do not detect an application failure. You still have to fail over the disk, restart the application and redirect the virtual IP. **SafeKit** does all three steps in the same way on every cloud and on premises. See the dedicated pages for [Azure](</solutions/azure-high-availability-cluster-synchronous-replication-failover/>), [AWS](</solutions/aws-high-availability-cluster-synchronous-replication-failover/>) and [Google Cloud](</solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}