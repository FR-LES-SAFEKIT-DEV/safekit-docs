---
title: "Oracle high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Oracle high availability with SafeKit: two-node cluster with synchronous replication and automatic failover on Windows or Linux, with no SAN."
category: "solutions"
lang: "en"
topics: "SafeKit high availability: key benefits, How does the SafeKit mirror cluster work for Oracle?, SafeKit High Availability Limitations, Comparison: SafeKit vs. other clustering solutions, Video guide: configuring a SafeKit mirror cluster, How does SafeKit implement a high availability cluster for Oracle without a SAN?, Native high availability for Oracle vs. SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-oracle-high-availability-vs-safekit"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle high availability with zero data loss {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects Oracle with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts Oracle on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-en app="Oracle" guide="/quick-install/safekit-quick-installation-guide-with-oracle/" img="/images/en/safekit-oracle-1024.svg"  %}}

## Native high availability for Oracle vs. SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Oracle Data Guard | Yes, with an observer (Fast-Start Failover) | 2 servers + observer | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Yes | 2 servers + shared storage | Shared storage; Enterprise Edition option  
Oracle Standard Edition High Availability | Yes | 2 servers + shared storage | Shared storage (Oracle ASM); Standard Edition 2  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions  

Oracle and MySQL are registered trademarks of Oracle and/or its affiliates.

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}