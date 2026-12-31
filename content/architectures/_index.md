---
title: "SafeKit cluster architectures"
canonical: "https://safekit.eviden.com/architectures/"
aliases:
  - "/high-availability-architectures/"
  - "/products/high-availability-software-for-application-clustering/high-availability-architectures/"
description: "SafeKit cluster architectures: mirror clusters with real-time replication, farm clusters with load balancing, active-active and N-1 redundancy, with no SAN."
category: "architectures"
lang: "en"
topics: "What are the different high availability architectures and the different software clusters with SafeKit?, How to build high availability clusters with SafeKit?"
hashpart: "what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit, how-to-build-high-availability-clusters-with-safekit"
image: "/images/en/safekit-high-availability-architectures.jpg"
display_image: "/images/en/safekit-high-availability-architectures.webp"
image_alt: "High availability architectures with SafeKit: mirror cluster, farm cluster, active-active cluster and N-1 redundancy"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "CollectionPage"
---

# SafeKit cluster architectures {#safekit-cluster-architectures}

<div class="hero">

<div class="hero-copy">

SafeKit cluster architectures: mirror clusters with real-time replication, farm clusters with load balancing, active-active and N-1 redundancy, with no SAN.

</div>

![High availability architectures with SafeKit: mirror cluster, farm cluster, active-active cluster and N-1 redundancy](/images/en/safekit-high-availability-architectures.webp)

</div>

## What are the different high availability architectures and the different software clusters with SafeKit? {#what-are-the-different-high-availability-architectures-and-the-different-software-clusters-with-safekit}

### Mirror cluster {#mirror-cluster}


![SafeKit mirror cluster](/images/en/safekit-prim-second-300.png "w:300")


[More information](</architectures/file-replication-byte-level-with-failover-mirror-cluster/>)

### <span class="notranslate farm-term" translate="no">Farm</span> cluster {#farm-cluster}


![SafeKit farm cluster](/images/en/safekit-up-up-up-300.png "w:300")


[More information](</architectures/network-load-balancing-cluster/>)

### <span class="notranslate farm-term" translate="no">Farm</span>+mirror cluster {#farmmirror-cluster}


![SafeKit farm + mirror cluster](/images/en/safekit-farm-mirror-300-4.png "w:300")


[More information](</architectures/clustering-software-load-balancing-mirroring/>)

### Active/active cluster {#activeactive-cluster}


![SafeKit active active cluster with real-time replication](/images/en/safekit-mirror-mirror-300-1.png "w:300")


[More information](</architectures/active-active-cluster-real-time-replication/>)

### N-1 cluster {#n-1-cluster}


![SafeKit N-1 redundancy cluster](/images/en/safekit-n-1-300-3.png "w:300")


[More information](</architectures/n-1-redundancy/>)

## How to build high availability clusters with SafeKit? {#how-to-build-high-availability-clusters-with-safekit}

### Use application modules {#use-high-availability-modules}

An application module is a customization of SafeKit for an application. There are two types of modules: the mirror module with real-time data replication and failover and the <span class="notranslate farm-term" translate="no">farm</span> module with load balancing and failover.

If you deploy a mirror module on 2 servers, then you create a mirror cluster and if you deploy a <span class="notranslate farm-term" translate="no">farm</span> module on N servers, then you create a <span class="notranslate farm-term" translate="no">farm</span> cluster.

Several application modules can be deployed on the same servers. Thus, advanced clustering architectures can be implemented like those presented previously (<span class="notranslate farm-term" translate="no">farm</span>+mirror, active/active, N-1).

### What is an application module? {#what-is-an-application-module}

In practice, an application module is a “.Safe” file (zip type) including:

1 - the configuration file userconfig.xml which contains:

  * virtual IP address of the cluster,
  * file directories to replicate in real time (for a mirror module),
  * network load balancing criteria (for a <span class="notranslate farm-term" translate="no">farm</span> module),
  * configuration of software and hardware failures detectors


2 - the scripts to start and stop the application.

### Plug and play deployment of application modules {#plug-and-play-deployment-of-high-availability-modules}

Once an application module is configured and tested with an application, deployment requires no specific IT skills:

  1. install the application on 2 standard servers (physical or virtual),
  2. install the SafeKit software on both servers,
  3. install the application module on both servers.



{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}