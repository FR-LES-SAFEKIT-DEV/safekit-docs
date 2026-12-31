---
title: "N-1 redundancy: one backup for N servers"
canonical: "https://safekit.eviden.com/architectures/n-1-redundancy/"
aliases:
  - "/n-1-redundancy/"
  - "/products/high-availability-software-for-application-clustering/n-1-redundancy/"
description: "N-1 redundancy with SafeKit: N applications on N+1 servers share a single backup server, with real-time replication and automatic failover, without a SAN."
category: "architectures"
lang: "en"
topics: "High availability with data replication and application failover from N servers to 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "N-1 redundancy with SafeKit: three primary servers replicating their applications to a single backup server"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# N-1 redundancy: one backup for N servers {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

N-1 redundancy with SafeKit: N applications on N+1 servers share a single backup server, with real-time replication and automatic failover, without a SAN.

</div>

![N-1 redundancy with SafeKit: three primary servers replicating their applications to a single backup server](/images/en/safekit-n-1-redundancy.webp)

</div>

## High availability with data replication and application failover from N servers to 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### N-1 redundancy {#n-1-redundancy}


![N-1 redundancy cluster with SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### How Does N-1 Redundancy Work? {#how-the-n-1-redundancy-works}

SafeKit provides a simple N-1 redundancy cluster: N applications run on N primary servers, and a single backup server takes over in case of failure. In a SafeKit N-1 redundancy cluster, each application works on its own replicated directories.

Unlike in an [active-active cluster](</architectures/active-active-cluster-real-time-replication/>), when one primary server fails, the backup server does not have to handle a double workload.

This assumes that only one primary server fails at a time in the N-1 redundancy cluster. The solution can also handle several primary server failures at the same time. In this case, the single backup server runs the combined workload of all the failed servers.

### How to Implement N-1 Redundancy? {#how-to-implement-n-1-redundancy}

To configure a SafeKit N-1 redundancy cluster, simply deploy N mirror modules on N+1 servers.

Notes:

  * All applications (Appli1, Appli2, Appli3) must be installed on the backup server for application failover.
  * Each mirror module has its own virtual IP address, its own replicated file directories and its own recovery scripts.



### Why Is N-1 Redundancy Well Suited to Virtual Machines and Containers? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

N-1 redundancy is particularly well suited to applications running in Hyper-V or KVM virtual machines, or in Docker or Podman containers. After a failover, applications from different primary servers run on the same backup server. Isolated in its own virtual machine or container, each application cannot interfere with the others: no conflict of ports, files, libraries, versions or system settings.

SafeKit solutions for these environments:

  * [Hyper-V high availability](</solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [KVM high availability](</solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Docker high availability](</solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Podman high availability](</solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}