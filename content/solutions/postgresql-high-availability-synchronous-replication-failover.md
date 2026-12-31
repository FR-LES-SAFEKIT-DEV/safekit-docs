---
title: "PostgreSQL high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/postgresql-high-availability-synchronous-replication-failover/"
aliases:
  - "/postgresql-high-availability-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/postgresql-high-availability-synchronous-replication-failover/"
description: "PostgreSQL high availability with SafeKit: two-node cluster with synchronous replication and automatic failover on Windows or Linux, with no SAN."
category: "solutions"
lang: "en"
topics: "SafeKit high availability: key benefits, How does the SafeKit mirror cluster work for PostgreSQL?, SafeKit High Availability Limitations, Comparison: SafeKit vs. other clustering solutions, Video guide: configuring a SafeKit mirror cluster, How does SafeKit implement a high availability cluster for PostgreSQL without a SAN?, Native high availability for PostgreSQL vs. SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL high availability with zero data loss {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects PostgreSQL with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts PostgreSQL on the other server. The solution works on Windows and Linux.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-en app="PostgreSQL" guide="/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/en/safekit-postgresql-1024.svg"  %}}

## Native high availability for PostgreSQL vs. SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
PostgreSQL streaming replication | No: manual or with an external tool | 2 servers | Database only  
Patroni | Yes | 2 database servers + 3-node etcd cluster | Database only; several components (Patroni, etcd, proxy)  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions  

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}