---
title: "SQL Server high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/sql-server-high-availability-synchronous-replication-failover/"
aliases:
  - "/products/high-availability-software-for-application-clustering/sql-server-high-availability-synchronous-replication-failover/"
description: "SQL Server high availability with SafeKit: two-node cluster with synchronous replication and automatic failover, for all editions, with no SAN."
category: "solutions"
lang: "en"
topics: "SafeKit high availability: key benefits, How does the SafeKit mirror cluster work for Microsoft SQL Server?, SafeKit High Availability Limitations, Comparison: SafeKit vs. other clustering solutions, Video guide: configuring a SafeKit mirror cluster, How does SafeKit implement a high availability cluster for Microsoft SQL Server without a SAN?, Native high availability for SQL Server vs. SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-sqlserver-high-availability-vs-safekit"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server high availability with zero data loss {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protects Microsoft SQL Server with a two-server mirror cluster using synchronous replication and automatic failover, without shared storage.

If a server fails, SafeKit transfers the virtual IP address and restarts SQL Server on the other server. The solution works with all SQL Server editions.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-en app="Microsoft SQL Server" guide="/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/" img="/images/en/safekit-sql-server-6-1024.svg"  %}}

## Native high availability for SQL Server vs. SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server has native high availability options. They are the right choice in some cases, for example to get readable replicas, more than two nodes or a very short database failover. **SafeKit** is a simpler fit when you want a single 2-node solution that protects the database or the application together with its files, with any edition and no shared storage.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
SQL Server Always On availability groups | Yes | 2 servers + quorum witness | Enterprise Edition (Basic availability groups in Standard Edition: one database per group)  
SQL Server Always On failover cluster instances | Yes | 2 servers + quorum witness | Shared storage  
SafeKit | Yes | 2 servers | Fails over the whole application: the database, other application services and their data folders; all editions  

Learn more: [SafeKit, an alternative to Always On for SQL Server Express and Standard](</best-practises/alternative-always-on-sql-server-express-standard-editions/>).

Microsoft and SQL Server are trademarks of the Microsoft group of companies.

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}