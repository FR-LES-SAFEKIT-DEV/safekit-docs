---
title: "Cluster with load balancing and mirroring"
canonical: "https://safekit.eviden.com/architectures/clustering-software-load-balancing-mirroring/"
description: "Combine SafeKit farm and mirror modules: load balancing scales the front end while synchronous replication protects back-end data, on Windows and Linux."
category: "architectures"
lang: "en"
topics: "High availability and scalability of critical web and database applications with the SafeKit clustering software"
hashpart: "high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software"
image: "/images/en/safekit-clustering-software-load-balancing-mirroring.jpg"
display_image: "/images/en/safekit-clustering-software-load-balancing-mirroring.webp"
image_alt: "Multi-tier SafeKit architecture: web farm cluster with software load balancing on the servers, connected to a database mirror cluster replicating local disks in real time"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Cluster with load balancing and mirroring {#cluster-with-load-balancing-and-mirroring}

<div class="hero">

<div class="hero-copy">

Combine SafeKit farm and mirror modules: load balancing scales the front end while synchronous replication protects back-end data, on Windows and Linux.

</div>

![Multi-tier SafeKit architecture: web farm cluster with software load balancing on the servers, connected to a database mirror cluster replicating local disks in real time](/images/en/safekit-clustering-software-load-balancing-mirroring.webp)

</div>

## High availability and scalability of critical web and database applications with the SafeKit clustering software {#high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software}

### Load balancing, mirroring and failover {#load-balancing-mirroring-and-failover}


![SafeKit clustering with load balancing and mirroring](/images/en/safekit-farm-mirror-300-4.png "w:300")


### Example with the SafeKit clustering software {#example-with-the-safekit-clustering-software}

For example, with the SafeKit clustering software, you can implement load balancing for IIS and mirroring for Microsoft SQL Server.

To do this, deploy a <span class="notranslate farm-term" translate="no">farm</span> module for IIS and a mirror module for Microsoft SQL Server. Each module is configured with its own virtual IP address and its own restart scripts.

The two modules can be deployed on a single cluster of two servers, where IIS and Microsoft SQL Server both run. Alternatively, the two modules can be deployed on two separate clusters with different servers.

With the SafeKit clustering software, deploying on the same servers or on different servers works in exactly the same way.

### High availability and scalability solution {#high-availability-and-scalability-solution}

The SafeKit clustering software provides a simple high availability and scalability solution for critical web and database applications.

Network load balancing, real-time data mirroring and application failover are managed consistently in a single product.

Unlike hardware clustering, the SafeKit clustering software does not require shared disks, replicated SANs, hardware load balancers, or Enterprise editions of operating systems or databases.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}