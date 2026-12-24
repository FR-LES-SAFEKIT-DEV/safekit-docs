---
title: "Install SafeKit for PostgreSQL high availability (postgresql.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "Step-by-step guide: install the SafeKit postgresql.safe module for real-time replication and automatic failover of PostgreSQL on Windows or Linux."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for PostgreSQL, SafeKit High Availability Limitations, Overview of the SafeKit / PostgreSQL solution, Installation of the SafeKit / PostgreSQL solution on Windows and Linux (postgresql.safe), Step by step configuration of the SafeKit / PostgreSQL solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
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
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Install SafeKit for PostgreSQL high availability (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

This guide explains how to install and configure the SafeKit postgresql.safe module to protect PostgreSQL with synchronous replication and automatic failover.

Follow the steps below to set up a two-server mirror cluster without shared storage.

</div>

![Database high availability with SafeKit: two database servers with synchronous replication and automatic failover, applications connected below](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Install SafeKit for PostgreSQL high availability (postgresql.safe)](/images/en/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="PostgreSQL" mod="postgresql.safe"  %}}
 

## Overview of the SafeKit / PostgreSQL solution {#overview-of-the-safekit--postgresql-solution}

The solution is described here: **💡[The Simplest PostgreSQL High Availability: 2-Node Synchronous Replication & Failover](</solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## Installation of the SafeKit / PostgreSQL solution on Windows and Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### Prerequisites {#prerequisites}

  * You need PostgreSQL installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-windows-en app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-en app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-en app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-en app="PostgreSQL" mod="postgresql"  %}}
 

## Step by step configuration of the SafeKit / PostgreSQL solution {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-en app="PostgreSQL" mod="postgresql"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}