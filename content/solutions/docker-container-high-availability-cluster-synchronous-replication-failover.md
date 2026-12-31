---
title: "Docker high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
aliases:
  - "/docker-container-high-availability-cluster-synchronous-replication-failover/"
  - "/products/high-availability-software-for-application-clustering/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "Docker high availability with SafeKit: a simple Kubernetes alternative, with synchronous replication and active-active on 2 servers."
category: "solutions"
lang: "en"
topics: "How the SANless SafeKit Mirror Cluster Works with Docker, How does the SafeKit mirror cluster work for Docker?, SafeKit High Availability Limitations, Comparison: SafeKit vs. Container Orchestrators (Kubernetes/Docker Swarm/Nomad), Comparison: SafeKit SANless Cluster vs. Traditional Docker HA, Comparison: SafeKit vs. Open-Source Linux HA (Pacemaker/Corosync/DRBD), Docker High Availability Summary, FAQ: How does SafeKit implement high availability for Docker?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, docker-ha-summary-quick-installation-guide, how-safekit-implements-docker-ha"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Docker"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Docker high availability with zero data loss {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Docker high availability with SafeKit: a simple Kubernetes alternative, with synchronous replication and active-active on 2 servers.

</div>

![Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Docker active-active cluster: container 1 is primary on server 1 and container 2 on server 2, each replicated in real time to the other server](/images/en/safekit-docker-active-active-720-720.svg "w:512")

**High availability for Docker containers with the SafeKit SANless architecture.**

You can run several containers in the same 2-node cluster. Deploy the **mirror.safe** module several times under different names, one module for each container or group of containers. Each module has its own virtual IP address, its own replicated directories and its own restart scripts.

Each module replicates the data of its container in real time and fails over independently. Container 1 can run on server 1 while container 2 runs on server 2: both servers are active and share the load. This is an **active-active cluster**. If a server fails, the other server runs all the containers.

With the SafeKit web console, you can move each module from one server to the other to balance the load. Size each server so that it can run all the containers alone after a failover. A cluster can run up to 32 mirror modules.

This is a simple alternative to **Kubernetes** for sites with two servers. It has clear limits: the load sharing is static (you decide which server runs each container), the cluster has only 2 nodes, and there is no automatic scheduling or scaling of containers. In return, it is much simpler to deploy and to operate: there is no control plane, no etcd quorum with 3 nodes, and no Ingress or distributed storage layer to manage. If you need Kubernetes on two servers, see [Kubernetes K3s high availability with just two nodes](</solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## How the SANless SafeKit Mirror Cluster Works with Docker {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

SafeKit is a simple high availability solution for containers. It is designed for organizations that find **Kubernetes** too heavy or too complex for local or edge workloads.

**SafeKit** provides a 2-node **high availability cluster for Docker** on Linux, in a single software package. It replaces the complex Linux HA stack that you must build yourself: **Corosync** for node membership, **Pacemaker** for resource management and **DRBD** for block-level replication.

SafeKit uses real-time synchronous replication and an **automatically switched virtual IP address**. The result is a **SANless cluster**: no expensive shared storage is required. Clients reconnect transparently, failover is fast and automatic, and there is **no data loss (RPO=0)**.

  * ✅ **Kubernetes alternative:** high availability for containers without Kubernetes networking (Ingress, load balancers) and orchestration.
  * ✅ **Simple architecture:** a single software package replaces Corosync, Pacemaker and DRBD.
  * ✅ **No shared storage:** SANless architecture with local disks and byte-level replication.
  * ✅ **Automatic virtual IP (VIP) failover:** clients reconnect transparently after a failover.
  * ✅ **Synchronous replication:** no data loss (RPO=0) between the two nodes.
  * ✅ **Automatic failover and failback:** the application restarts quickly on the other node, with no manual scripts.



<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Quick HA installation guide for Docker ></a>

{{%  insert-safekit-mirror-en app="Docker"  %}}

{{%  insert-safekit-usage-en  %}}
 

## Comparison: SafeKit vs. Container Orchestrators (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterion | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Minimum nodes for HA | 2 | 3 control-plane nodes (etcd quorum) | 3 managers (Raft quorum) | 3 servers (Raft quorum)  
Replication of persistent data | Built in: synchronous replication | Separate storage layer: SAN/NAS or distributed storage (CSI) | External storage (volume plugins or CSI) | External storage (CSI plugins)  
Load sharing | Static: you choose the server of each container | Automatic scheduling and scaling | Automatic scheduling of replicated services | Automatic scheduling  
Deployment and operation | Simple: one product and a web console | Complex: control plane, networking and storage to manage | Simpler than Kubernetes | Simpler than Kubernetes  

Kubernetes is a registered trademark of The Linux Foundation. Docker and Docker Swarm are trademarks of Docker, Inc. HashiCorp and Nomad are trademarks of HashiCorp, Inc. DRBD is a registered trademark of LINBIT.

## Comparison: SafeKit SANless Cluster vs. Traditional Docker HA {#safekit-docker-comparison}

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
Fencing (STONITH) | Required to prevent data corruption: STONITH (Shoot The Other Node In The Head) powers off or reboots the failed server through a fence device, such as the server management board (IPMI/iDRAC/iLO), a watchdog with SBD or a cloud API. | Software-based: [split-brain resolution without extra hardware.](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual and technical: risk of data divergence or split-brain during resynchronization. | Automatic and transparent: background resynchronization and safe failback.  
Maintenance | Specialized skills are required to update and troubleshoot each component. | Easy to maintain by system administrators with the web console.  
  
## Docker High Availability Summary {#docker-ha-summary-quick-installation-guide}

**SafeKit** provides a simple **2-node HA cluster for Docker**. It is a lightweight **Kubernetes alternative** for critical workloads. It replaces the complex **Corosync, Pacemaker and DRBD** stack and requires no expensive **SAN/NAS** shared storage.

With **real-time synchronous replication** and **automatic virtual IP (VIP) failover**, SafeKit ensures **no data loss (RPO=0)** and transparent application recovery. It is the right solution for organizations that need **SANless high availability** with little configuration and administration.

## FAQ: How does SafeKit implement high availability for Docker? {#how-safekit-implements-docker-ha}

### How can I achieve high availability for Docker on two servers? {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

**SafeKit** provides high availability between two redundant servers, with no shared disk. You configure **real-time replication** of the directories that contain the persistent data of the containers. If a server fails, SafeKit fails over automatically and restarts the containers on the other server in a few seconds.

### How does automatic network failover work for Docker containers? {#how-does-automatic-network-failover-work-for-docker-containers}

SafeKit uses an **automatically switched virtual IP (VIP) address**. Clients connect to this single address. If the primary server fails, SafeKit moves the virtual IP to the other server with a **gratuitous ARP**. Clients then reconnect transparently to the same IP address, on the server where the application has restarted.

### What is a "SANless" cluster for Docker? {#what-is-a-sanless-cluster-for-docker}

A **SANless cluster** provides high availability without an expensive storage area network (SAN) or network attached storage (NAS). **SafeKit** uses **synchronous replication** to copy data between the local disks of the two servers. Shared storage is no longer a single point of failure, and the **recovery point objective (RPO) is zero**: no data is lost during a failover.

### Is it possible to set up a Docker cluster without Kubernetes skills? {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

Yes. This article explains how to [quickly set up a Docker cluster](</quick-install/safekit-quick-installation-guide-with-docker/>) without clustering skills and without Kubernetes. SafeKit **restart scripts** start and stop the containers automatically. This solution is much simpler to deploy and maintain than Kubernetes.

### How does SafeKit replication differ from block-level solutions like DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

Most SANless solutions, such as DRBD, use **block-level replication**. **SafeKit** uses **file-level replication**. This is transparent for the application: you do not need to move the data to a new replicated disk volume. You simply configure the existing application folders to replicate, even on the **system disk**. High availability is implemented where the application is already installed, with no disk reconfiguration and no change to the application.

### Can SafeKit provide high availability for other applications? {#can-safekit-provide-high-availability-for-applications-beyond-docker}

Yes. **SafeKit** is generic high availability software for **Windows and Linux**. It provides **real-time replication and automatic failover** for any directory, service or database. It supports many technologies: **Hyper-V and KVM virtual machines**, **Docker**, **K3s** and **cloud applications**. SafeKit protects critical workloads in any IT environment, with no special hardware.

### Can I run several Docker containers in an active-active cluster? {#can-i-run-several-docker-containers-in-an-active-active-cluster}

Yes. Deploy one **mirror.safe** module for each container, under a different name. Each module replicates and restarts its container independently, with its own virtual IP address. Some containers run on server 1 and others on server 2, so both servers are active. With the SafeKit console, you can move each container from one server to the other to balance the load.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
