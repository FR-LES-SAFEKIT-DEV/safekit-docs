---
title: "Kubernetes K3s high availability with just two nodes"
canonical: "https://safekit.eviden.com/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
aliases:
  - "/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
  - "/products/high-availability-software-for-application-clustering/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Kubernetes K3s high availability on two nodes with SafeKit: synchronous replication and automatic failover, without external storage or an etcd quorum."
category: "solutions"
lang: "en"
topics: "Simple K3s high availability: why choose SafeKit instead of MetalLB and Longhorn?, How does the SafeKit mirror cluster work with Kubernetes K3s?, SafeKit High Availability Limitations, Comparison: SafeKit vs. the standard K3s stack (MetalLB and Longhorn), Video guide: configuring a SafeKit mirror HA cluster, FAQ: how does SafeKit implement a Kubernetes K3s high availability cluster?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
---

# Kubernetes K3s high availability with just two nodes {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Kubernetes K3s high availability on two nodes with SafeKit: synchronous replication and automatic failover, without external storage or an etcd quorum.

</div>

![Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit architecture for 2-node K3s high availability: virtual IP, real-time replication and automatic failover](/images/en/safekit-mirror-k3s-1024.svg "w:512")

**Shared-nothing high availability (HA) for 2-node K3s clusters**

## Simple K3s high availability: why choose SafeKit instead of MetalLB and Longhorn? {#safekit-k3s-ha-introduction}

The usual open-source add-ons for K3s high availability (MetalLB or kube-vip for the virtual IP, Longhorn for replicated storage) work well in large data centers, but they are complex for 2-node on-premises sites. **SafeKit** replaces these separate network and storage tools with a single high availability engine.

### Why use SafeKit for 2-node K3s high availability (HA)? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Real 2-node high availability:** SafeKit provides full redundancy with only **2 nodes**. You do not need a third node for the _etcd_ quorum.
  * **No data loss (RPO=0):** **synchronous byte-level replication** replaces heavy block storage, with the performance of local SSDs.
  * **File-level replication:** replication is transparent for the application. SafeKit protects the databases and all the related folders and data. You replicate the existing folders where they are installed, even on the **system disk**.
  * **Built-in virtual IP (VIP):** SafeKit manages the cluster IP address at kernel level. You do not need to configure **MetalLB**.
  * **Automatic failover and failback:** if a node fails, the other node takes over immediately. When the failed node is repaired, SafeKit **resynchronizes the data automatically**, with no manual action.
  * **Very low overhead:** SafeKit does not need storage pods (CSI/Longhorn) or network pods (CNI/MetalLB). More RAM and CPU stay available for your applications.
  * **For IT generalists:** a **simple web console** and automatic deployment scripts replace complex **infrastructure YAML** for network and storage. You focus on your applications.


<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Quick installation guide for a Kubernetes HA cluster ></a>

## How does the SafeKit mirror cluster work with Kubernetes K3s? {#safekit-mirror-cluster}

### How does SafeKit provide K3s high availability? {#safekit-k3s-architecture-table}

**Architecture and redundancy of a 2-node K3s cluster with SafeKit**

2-node K3s cluster | SafeKit PRIM (primary node) | SafeKit SECOND (secondary node)  
---|---|---  
Workload | The K3s master and agent services are active: they manage the cluster and run pods. | The K3s master and agent services are also active: they share the load and provide high availability.  
NFS storage and PVs |  • Hosts the virtual IP and the NFS port<br>• Manages the active NFS exports<br>• Stores the K3s persistent volumes (PVs)  | Synchronous mirroring: SafeKit replicates all persistent volumes in real time, with no data loss.  
Configuration database |  • Hosts the virtual IP and the MariaDB port<br>• Manages the active K3s configuration database  | Database replication: the MariaDB database is mirrored synchronously, so the cluster state is kept for a failover.  
  
**Automatic failover:** if the primary node fails, SafeKit automatically moves the virtual IPs and the storage services to the secondary node. The K3s cluster keeps running.

### Step 1: byte-level file replication in a mirror cluster {#step-1-byte-level-file-replication-in-a-mirror-cluster}

This step shows the high availability architecture between **server 1 (PRIM)** and **server 2 (SECOND)**. Both servers run the K3s master and agent components, as shown in the [architecture table](#safekit-k3s-architecture-table).


![Byte-level file replication in a Kubernetes K3s mirror cluster](/images/en/safekit-prim-second-300.png "w:300")


The **virtual IP (VIP)**, the **NFS persistent storage** and **MariaDB** are active only on server 1 (PRIM). The K3s masters on both nodes read the cluster state through the virtual IP and the MariaDB port. SafeKit provides [synchronous replication](</best-practises/synchronous-replication-vs-asynchronous-replication/>) of MariaDB and of the persistent NFS files: **no data is lost (RPO=0)** after a failure.

The K3s masters spread the workload across both nodes (or more) by talking directly to the K3s agents. External clients connect to the [virtual IP address of the cluster](</best-practises/how-a-virtual-ip-address-works/>) on the PRIM node. With standard Kubernetes mechanisms, the K3s master sends the traffic to the pods on the different nodes. The pods also access their **persistent volumes (PVs)** on the PRIM server through the virtual IP and the NFS port.

### Step 2: automatic failover and service continuity {#step-2-automatic-failover-and-service-continuity}

When **server 1 (PRIM)** fails, **server 2 (SECOND)** automatically takes over the cluster.


![Failover in a Kubernetes K3s mirror cluster](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit detects the failure and immediately moves the **virtual IP address** of the cluster to server 2. It then starts the local **MariaDB** and **NFS services**. Thanks to the synchronous replication of step 1, all MariaDB databases and NFS persistent volume (PV) files are already up to date on server 2: no data is lost.

The cluster state is kept, so the **K3s master** on server 2 keeps running. It detects that the server 1 agent is lost and automatically reschedules the affected pods on the remaining K3s agents. The total failover time (RTO) is the failure detection time (30 seconds by default) plus the time K3s needs to start on the secondary node.

While server 1 is down, MariaDB and NFS keep running on server 2 and write changes only locally.

### Step 3: failback and automatic reintegration {#step-3-failback-and-automatic-reintegration}

**Failback** happens when server 1 restarts after the problem is fixed. SafeKit automatically resynchronizes the MariaDB and NFS files, and copies only the data changed on server 2 during the outage. The reintegration does **not interrupt the service**: the K3s master and agent keep running on server 2.


![Automatic resynchronization and failback in a K3s mirror cluster](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit adapts the recovery time to how the server was stopped:

  * **Clean shutdown:** if SafeKit was stopped normally on server 1, only the changed zones inside the files are resynchronized, using **modification tracking bitmaps**. The reintegration is very fast.
  * **System crash (for example a power failure):** if server 1 stopped abnormally, the bitmaps are not used, for safety. SafeKit resynchronizes all files modified after the last synchronization point, which guarantees **full data integrity**.


### Step 4: high availability and load distribution restored {#step-4-restoring-high-availability-and-load-distribution}

After the reintegration, the cluster is again in **full mirror mode**, as in step 1. High availability is restored: **MariaDB** and **NFS** stay active on server 2, and SafeKit replicates all file changes to server 1 in real time.


![Return to normal operation in a Kubernetes K3s mirror cluster](/images/en/safekit-second-prim-300.png "w:300")


The **K3s master** and **K3s agent** restart automatically on server 1. The Kubernetes scheduler sees server 1 as a healthy node again and can move pods back to spread the load across both servers.

If the administrator wants MariaDB and NFS to run on server 1 again (its original PRIM role), a **switchover** can be started manually in the web console at a convenient time, or automated in the configuration.

### How to configure a SafeKit mirror cluster? {#safekit-mirror-cluster-configure}


![SafeKit web console: mirror cluster configuration with heartbeat networks, virtual IP and real-time folder replication](/images/en/safekit-mirror-cluster-config.png "w:763")


The **SafeKit web console** lets you set up high availability for your critical applications. In a few steps, you configure a **SafeKit mirror cluster**:

  * **Application failover (Macros tab):** the application services to restart automatically after a failure.
  * **Heartbeat network(s):** the network path(s) that the nodes use to monitor each other and decide on failover.
  * **Virtual IP:** the virtual IP (VIP) that lets clients reconnect transparently after a failover.
  * **Real-time replication:** the critical folders to replicate, with synchronous byte-level replication.
  * **Checkers:** monitor the application and start an automatic recovery if a process fails.


The SafeKit cluster includes a split-brain checker that handles network isolation without a third witness machine or an extra heartbeat network. Learn more about [heartbeat, failover and quorum in a cluster](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### How to monitor a SafeKit mirror cluster? {#safekit-mirror-cluster-monitoring}


![SafeKit web console: real-time monitoring of a 2-node mirror cluster in PRIM and SECOND states with active replication](/images/en/safekit-mirror-cluster-monitor.png "w:478")


The **SafeKit console** gives a single view of your high availability infrastructure. Administrators see the **state** of the cluster and follow data synchronization in real time.

For a 2-node mirror cluster, the console shows the role of each server:

  * **PRIM (primary):** the active node that runs the application and holds the virtual IP. It writes to its local disk and replicates in real time to the secondary node.
  * **SECOND (secondary):** the standby node that receives the synchronous byte-level updates. It is ready to take over immediately if the primary fails.
  * **ALONE state:** shows that the cluster runs on a single node (for example during maintenance or after a failure): redundancy is temporarily lost.
  * **Resynchronization progress:** when a failed node comes back, its state is orange while data is resynchronized in the background, with no downtime.


The console also lets you **move the primary role in one click** for planned maintenance, while users keep working.


{{%  insert-safekit-usage-en  %}}
 

## Comparison: SafeKit vs. the standard K3s stack (MetalLB and Longhorn) {#safekit-k3s-ha-comparison}

**Comparison: SafeKit vs. the standard open-source stack (MetalLB + Longhorn)**

Feature | SafeKit (k3s.safe) | MetalLB + Longhorn (standard Kubernetes)  
---|---|---  
Architecture | All-in-one: network, replication and failover in a single package. | Stack to build yourself: several separate packages (CNI, CSI, load balancer).  
Hardware | Real 2-node HA: full redundancy without a third witness node. | 3 server nodes with embedded etcd, or 2 server nodes with an external datastore that must itself be highly available. Longhorn keeps 3 replicas by default.  
Network (VIP) | Native: the virtual IP is managed by the operating system, transparently for K3s. | Complex: MetalLB must be installed with an L2 or BGP configuration, with speaker pods that use CPU and RAM on each node.  
Storage | Synchronous byte-level replication: real-time replication of existing folders, on standard system disks, with low CPU and network overhead. | Block level: distributed block storage (Longhorn) with storage pods, which use more resources.  
Failover | Independent: SafeKit runs outside the container runtime. It monitors the operating system and hardware directly, so failover works even if the Kubernetes control plane or the container engine hangs. | Depends on Kubernetes node detection: a failed node is NotReady after about 1 minute, and pods with a Longhorn volume restart on another node after about 5 to 7 minutes, with the Longhorn "Pod Deletion Policy When Node is Down" setting or a manual force delete.  
Administration | Simple: a single web console, no Kubernetes expert needed. | Specialized: requires good knowledge of YAML, Helm and Kubernetes controllers.  
  
**In summary**, a standard stack (MetalLB + Longhorn) is modular and suits Kubernetes experts, but network and storage failover depend on Kubernetes node detection. **SafeKit** runs as an independent layer outside Kubernetes: it detects a failed node with its own heartbeats and moves the virtual IP, MariaDB and the NFS storage to the other node. Recovery is automatic and data stays consistent, without a 3-node quorum and without complex configuration.

SafeKit also has limits: the cluster has 2 nodes only, and the persistent volumes are served over NFS by the primary node, so the pods on the secondary node access them over the network.

Kubernetes is a registered trademark of The Linux Foundation.

## Video guide: configuring a SafeKit mirror HA cluster {#videoguide-safekit-mirror-cluster}

### SafeKit video: application-level clustering (8:48) {#demo-mirror-ha-cluster}

This video shows SafeKit high availability for Microsoft SQL Server, but it is also a good overview of how SafeKit protects K3s. SafeKit works the same way for any database or critical application.

### Video highlights {#video-highlights}

  1. 🎬 [2 nodes with SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Configure the cluster and the mirror.safe module](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [Start and test SQL replication, migration and failover on crash](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

## FAQ: how does SafeKit implement a Kubernetes K3s high availability cluster? {#safekit-mirror-k3s-cluster}

### How do I implement high availability for a 2-node Kubernetes K3s cluster? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Use the **SafeKit k3s.safe mirror module**. You deploy a redundant environment without external NFS storage, without an external configuration database and without Kubernetes expertise.

### Why use K3s for edge and IoT computing? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) is the preferred Kubernetes engine for **IoT and edge computing**. It is a lightweight, certified distribution designed for environments with limited resources. It is simpler to operate than standard Kubernetes and stays fully compatible.

### What are the main features of the k3s.safe mirror module? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

The k3s.safe module provides a complete HA stack for K3s:

  * **Two active nodes:** 2 K3s masters/agents run at the same time and host pods.
  * **Database replication:** real-time replication of the MariaDB configuration database between the nodes.
  * **Persistent storage:** replication of the persistent volumes through a built-in NFS dynamic provisioner (nfs-client).
  * **Network continuity:** a virtual IP address gives clients transparent access.
  * **Automatic recovery:** automatic failover and failback.


### Which other applications and environments can SafeKit protect? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit is a versatile high availability solution **for Windows and Linux**. It provides **synchronous real-time replication** and automatic failover for many critical workloads:

  * **Virtual and physical environments:** complete Hyper-V or KVM virtual machines.
  * **Containers:** Docker and Podman environments.
  * **Data and services:** file directories, services and databases.
  * **Cloud infrastructure:** high availability for cloud applications.


SafeKit also provides **<span class="notranslate farm-term" translate="no">Farm</span> clusters**, with native **network load balancing and failover** for stateless applications such as **web servers**.

💡 [See the full list of supported HA solutions.](</solutions/>)


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}
