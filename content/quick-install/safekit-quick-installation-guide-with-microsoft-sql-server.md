---
title: "Install SafeKit for SQL Server HA (sqlserver.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
aliases:
  - "/products/high-availability-software-for-application-clustering/sql-server-high-availability-synchronous-replication-failover/safekit-quick-installation-guide-with-microsoft-sql-server/"
  - "/safekit-quick-installation-guide-with-microsoft-sql-server/"
  - "/sql-server-high-availability-synchronous-replication-failover/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Step-by-step guide: install the SafeKit sqlserver.safe module for real-time replication and automatic failover of Microsoft SQL Server on two servers."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Microsoft SQL Server, SafeKit High Availability Limitations, Overview of the SafeKit / Microsoft SQL Server solution, Installation of the SafeKit / Microsoft SQL Server solution on Windows (sqlserver.safe), Step by step configuration of the SafeKit / Microsoft SQL Server solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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
---

# Install SafeKit for SQL Server high availability (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

This guide explains how to install and configure the SafeKit sqlserver.safe module to protect Microsoft SQL Server with synchronous replication and automatic failover.

Follow the steps below to set up a two-server mirror cluster without shared storage.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Install SafeKit for SQL Server high availability (sqlserver.safe)](/images/en/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Overview of the SafeKit / Microsoft SQL Server solution {#overview-of-the-safekit--microsoft-sql-server-solution}

For a detailed overview of the solution, see **💡[The Simplest Microsoft SQL Server High Availability: 2-Node Synchronous Replication & Failover](</solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Installation of the SafeKit / Microsoft SQL Server solution on Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Prerequisites {#prerequisites}

  * You need Microsoft SQL Server installed on 2 nodes (virtual machines or physical servers).
  * SafeKit works with all versions of SQL including SQL Express.


  * The [SQL system databases](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (like master.mdf and mastlog.ldf) must be located in the same directories on both nodes. The directories will be configured as replicated at step 4 in the step by step configuration.
  * SQL must be also installed at the same location in the file system on both nodes because the read-only [SQL resource database](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) is located in the binary and is required for the failover. This database does not need to be replicated.
  * The SQL user databases (.mdf and .ldf) must be located in the same directories on both nodes. The directories will be configured as replicated at step 4 in the step by step configuration.



{{%  insert-safekit-installation-package-windows-en app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Step by step configuration of the SafeKit / Microsoft SQL Server solution {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-en app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}