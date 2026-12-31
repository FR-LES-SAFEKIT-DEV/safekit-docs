---
title: "Linux high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/linux-high-availability-software-synchronous-replication-failover/"
aliases:
  - "/linux-high-availability-software-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/linux-high-availability-software-synchronous-replication-failover/"
description: "Linux high availability with SafeKit: two-node cluster with synchronous replication and automatic failover of your application, with no SAN."
category: "solutions"
lang: "en"
topics: "SafeKit high availability: key benefits, How does the SafeKit mirror cluster work for Linux?, SafeKit High Availability Limitations, Comparison: SafeKit vs. other clustering solutions, Video guide: configuring a SafeKit mirror cluster, How does SafeKit implement a high availability cluster for Linux without a SAN?, Native high availability for Linux vs. SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-linux-high-availability-vs-safekit"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux high availability with zero data loss {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Linux high availability with SafeKit: two-node cluster with synchronous replication and automatic failover of your application, with no SAN.

</div>

![Linux high availability with SafeKit: two servers with command-line applications and real-time replication, users connected through a virtual IP](/images/en/safekit-high-availability-solutions-linux.webp)

</div>


{{%  insert-safekit-solution-mirror-2-en app="Linux" guide="/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/" img="/images/en/safekit-linux-app-1024.svg"  %}}

## Native high availability for Linux vs. SafeKit {#native-linux-high-availability-vs-safekit}

Linux has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Pacemaker + Corosync + DRBD | Yes | 2 servers (quorum device recommended) | Several tools to configure; fencing required  
SafeKit | Yes | 2 servers | Fails over the whole application: the application services and their data folders; all editions  

DRBD is a registered trademark of LINBIT.

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}