---
title: "Podman high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Podman high availability with SafeKit: synchronous replication of container data and automatic failover between two Linux servers, with no SAN."
category: "solutions"
lang: "en"
topics: "How the SANless SafeKit Mirror Cluster Works with Podman, How does the SafeKit mirror cluster work for Podman?, SafeKit High Availability Limitations, Comparison: SafeKit SANless Cluster vs. Traditional Podman HA, Comparison: SafeKit vs. Open-Source Linux HA (Pacemaker/Corosync/DRBD), Podman High Availability Summary, FAQ: How does SafeKit implement high availability for Podman?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit high availability module for containers between two clustered servers with real-time replication and automatic failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Podman"]
---

# Podman high availability with zero data loss {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Podman high availability with SafeKit: synchronous replication of container data and automatic failover between two Linux servers, with no SAN.

</div>

![SafeKit high availability module for containers between two clustered servers with real-time replication and automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit High Availability Cluster Architecture for Podman providing Virtual IP, Automatic Failover, Automatic Failback, and Real-time replication](/images/en/safekit-podman-5-1024.svg "w:512")

**High availability for Podman containers with the SafeKit SANless architecture.**

## How the SANless SafeKit Mirror Cluster Works with Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit is a simple high availability solution for containers. It is designed for organizations that find **Kubernetes** too heavy or too complex for local or edge workloads.

**SafeKit** provides a 2-node **high availability cluster for Podman** on Linux, in a single software package. It replaces the complex Linux HA stack that you must build yourself: **Corosync** for node membership, **Pacemaker** for resource management and **DRBD** for block-level replication.

SafeKit uses real-time synchronous replication and an **automatically switched virtual IP address**. The result is a **SANless cluster**: no expensive shared storage is required. Clients reconnect transparently, failover is fast and automatic, and there is **no data loss (RPO=0)**.

  * ✅ **Kubernetes alternative:** high availability for containers without Kubernetes networking (Ingress, load balancers) and orchestration.
  * ✅ **Simple architecture:** a single software package replaces Corosync, Pacemaker and DRBD.
  * ✅ **No shared storage:** SANless architecture with local disks and byte-level replication.
  * ✅ **Automatic virtual IP (VIP) failover:** clients reconnect transparently after a failover.
  * ✅ **Synchronous replication:** no data loss (RPO=0) between the two nodes.
  * ✅ **Automatic failover and failback:** the application restarts quickly on the other node, with no manual scripts.



<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Quick HA installation guide for Podman ></a>

{{%  insert-safekit-mirror-en app="Podman"  %}}

{{%  insert-safekit-usage-en  %}}
 

## Comparison: SafeKit SANless Cluster vs. Traditional Podman HA {#safekit-podman-comparison}

Feature | Traditional HA (Kubernetes / shared storage) | SafeKit (SANless mirror)  
---|---|---  
Storage architecture | Requires an expensive **SAN or NAS** (shared disk) | Shared-nothing: local disks only  
Replication type | Often block-level (complex to configure) | Byte-level file replication (transparent)  
Data consistency | Depends on the reliability of the external storage | Synchronous replication (RPO=0)  
Network setup | Complex (load balancers, Ingress, etc.) | Automatic virtual IP (VIP) failover  
Required skills | Expert (Kubernetes and clustering specialists) | Simple: no special skills required  
Failback | Manual or complex resynchronization | Automatic resynchronization of modified data  
  
## Comparison: SafeKit vs. Open-Source Linux HA (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Feature | Linux HA stack (Pacemaker + Corosync + DRBD) | SafeKit (SANless mirror)  
---|---|---  
Architecture | Modular: 3 or more separate tools and kernel modules to manage. | All-in-one: a single software for replication and failover.  
Replication level | Block-level (DRBD): replicates the whole partition or disk volume. | Byte-level (SafeKit): replicates only the modified data inside the files.  
Configuration | Complex: command-line expertise is required to program ordering constraints (virtual IP, mounts), recovery scripts and quorum/fencing rules. | Simple: web console and ready-to-use application modules.  
Fencing (STONITH) | Required to prevent data corruption: STONITH (Shoot The Other Node In The Head) needs special hardware (IPMI/iDRAC) to power off or reboot the failed server. | Software-based: [split-brain resolution without extra hardware.](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual and technical: risk of data divergence or split-brain during resynchronization. | Automatic and transparent: background resynchronization and safe failback.  
Maintenance | Specialized skills are required to update and troubleshoot each component. | Easy to maintain by system administrators with the web console.  
  
## Podman High Availability Summary {#podman-ha-summary-quick-installation-guide}

**SafeKit** provides a simple **2-node HA cluster for Podman**. It is a lightweight **Kubernetes alternative** for critical workloads. It replaces the complex **Corosync, Pacemaker and DRBD** stack and requires no expensive **SAN/NAS** shared storage.

With **real-time synchronous replication** and **automatic virtual IP (VIP) failover**, SafeKit ensures **no data loss (RPO=0)** and transparent application recovery. It is the right solution for organizations that need **SANless high availability** with little configuration and administration.

## FAQ: How does SafeKit implement high availability for Podman? {#how-safekit-implements-podman-ha}

### How can I achieve high availability for Podman on two servers? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** provides high availability between two redundant servers, with no shared disk. You configure **real-time replication** of the directories that contain the persistent data of the containers. If a server fails, SafeKit fails over automatically and restarts the containers on the other server in a few seconds.

### How does automatic network failover work for Podman containers? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit uses an **automatically switched virtual IP (VIP) address**. Clients connect to this single address. If the primary server fails, SafeKit moves the virtual IP to the other server with a **gratuitous ARP**. Clients then reconnect transparently to the same IP address, on the server where the application has restarted.

### What is a "SANless" cluster for Podman? {#what-is-a-sanless-cluster-for-podman}

A **SANless cluster** provides high availability without an expensive storage area network (SAN) or network attached storage (NAS). **SafeKit** uses **synchronous replication** to copy data between the local disks of the two servers. Shared storage is no longer a single point of failure, and the **recovery point objective (RPO) is zero**: no data is lost during a failover.

### Is it possible to set up a Podman cluster without Kubernetes skills? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Yes. This article explains how to [quickly set up a Podman cluster](</quick-install/safekit-quick-installation-guide-with-podman/>) without clustering skills and without Kubernetes. SafeKit **restart scripts** start and stop the containers automatically. This solution is much simpler to deploy and maintain than Kubernetes.

### How does SafeKit replication differ from block-level solutions like DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

Most SANless solutions, such as DRBD, use **block-level replication**. **SafeKit** uses **file-level replication**. This is transparent for the application: you do not need to move the data to a new replicated disk volume. You simply configure the existing application folders to replicate, even on the **system disk**. High availability is implemented where the application is already installed, with no disk reconfiguration and no change to the application.

### Can SafeKit provide high availability for other applications? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Yes. **SafeKit** is generic high availability software for **Windows and Linux**. It provides **real-time replication and automatic failover** for any directory, service or database. It supports many technologies: **Hyper-V and KVM virtual machines**, **Podman**, **K3s** and **cloud applications**. SafeKit protects critical workloads in any IT environment, with no special hardware.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
