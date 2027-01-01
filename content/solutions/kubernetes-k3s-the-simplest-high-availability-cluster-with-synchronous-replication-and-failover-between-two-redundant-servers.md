---
title: "Kubernetes K3s high availability with just two nodes"
canonical: "https://safekit.eviden.com/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
aliases:
  - "/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
  - "/products/high-availability-software-for-application-clustering/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "K3s high availability on 2 nodes with SafeKit: replicated MariaDB datastore and NFS volumes, virtual IP and automatic failover, with no etcd quorum or Longhorn."
category: "solutions"
lang: "en"
topics: "Simple K3s high availability: why choose SafeKit instead of MetalLB and Longhorn?, How does the SafeKit mirror cluster work with Kubernetes K3s?, How the k3s.safe module works, Comparison: SafeKit vs. the standard K3s stack (MetalLB and Longhorn), When SafeKit is not the right choice for K3s, FAQ: how does SafeKit implement a Kubernetes K3s high availability cluster?, Related pages"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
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

## How the k3s.safe module works {#k3s-safe-module}

The **k3s.safe** module is a ready-to-use SafeKit configuration for a 2-node K3s cluster on Linux. The `k3sconfig.sh` script, delivered with the module, installs MariaDB, the NFS server, SafeKit and K3s on two Ubuntu 24.04 nodes and configures the module.

| Setting | Value in k3s.safe |
|---|---|
| `VIRTUALIP` | The virtual IP address of the cluster. MariaDB and the NFS server listen on it, and clients reach the K3s services through it. |
| K3s datastore | K3s stores the cluster state in **MariaDB** (external datastore) instead of etcd. SafeKit replicates `/var/lib/mysql` and monitors the `mariadbd` process (`MYSQLPROC` macro). |
| `STORAGEDIR` | `/var/SKreplicated-storage` by default. It holds one file, `replicatedVolume`, formatted as an XFS file system. SafeKit replicates this folder. |
| `NFSPROVDIR` | `/var/SKexported-storage` by default. The primary node mounts the replicated volume file on this folder and exports it over NFS. |
| Persistent volumes | The `nfs-subdir-external-provisioner` Helm chart creates the persistent volumes (PVs) of the pods on this NFS share, with the `nfs-client` storage class. |

What the scripts of the module do:

  * **On the primary node (`start_prim`):** starts MariaDB on the virtual IP, mounts the replicated volume, starts the NFS server and exports the share, then starts K3s and makes the node schedulable (`kubectl uncordon`).
  * **On the secondary node (`start_second`):** starts K3s and makes the node schedulable. Both nodes run pods.
  * **On stop (`stop_prim`):** drains the node (`kubectl drain`), stops K3s, stops the NFS server and unmounts the volume, then stops MariaDB.

The scripts are editable from the web console if your deployment needs other actions.

### Protecting the applications that run in K3s {#k3s-application-checkers}

You deploy your applications with the usual Kubernetes tools (Helm, YAML). Use the `nfs-client` storage class for their persistent volumes: their data is then replicated by SafeKit. The K3s service load balancer (Klipper) listens on the virtual IP address, so users reach the applications at `http://<virtual-ip>:<port>` after a failover.

  * **Kubernetes probes:** K3s restarts a failed pod with its liveness probes, on either node.
  * **SafeKit checkers:** add a TCP checker on the virtual IP address and the port of a critical service, or a custom checker: a script that tests the application, for example with an HTTP request. When a checker detects a failure, SafeKit restarts the module on the same node or fails it over to the other node.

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

## When SafeKit is not the right choice for K3s {#safekit-ha-limitations}

  * **You need more than two nodes or a large cluster:** use K3s with embedded etcd on three server nodes, or with an external highly available datastore, and distributed storage such as Longhorn.
  * **The pods need very fast storage:** the persistent volumes are served over NFS by the primary node. The pods on the secondary node access them over the network. For I/O-intensive databases, consider an application-level module, for example the [PostgreSQL](/solutions/postgresql-high-availability-synchronous-replication-failover/) or [MySQL](/solutions/mysql-high-availability-synchronous-replication-failover/) module outside Kubernetes.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The volumes are very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s. As the persistent volumes are in one volume file, the number of files in the pods has no impact.
  * **Your Linux distribution is not Ubuntu 24.04:** `k3sconfig.sh` is written for Ubuntu 24.04. On another distribution, adapt the package names and paths in the script.

See all the limits in the [Kubernetes K3s quick installation guide](/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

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

### Do I need a third node for the quorum? {#k3s-no-third-node}

No. K3s uses MariaDB as its datastore instead of embedded etcd, so it does not need a 3-node etcd quorum. SafeKit replicates MariaDB between the two nodes and resolves network isolation with its split-brain checker. You can add a split-brain checker that pings a robust element of the network, such as a router.

### What happens to the pods of the failed node? {#k3s-pods-after-failover}

The K3s server on the remaining node keeps running, because its datastore and the persistent volumes are already on this node after the failover. It reschedules the pods of the failed node. When it becomes primary, the module removes the other node from the cluster, so that Kubernetes does not wait for the node timeout.

### Which storage class must my applications use? {#k3s-storage-class}

The `nfs-client` storage class, created by the nfs-subdir-external-provisioner chart. Volumes created with another storage class, for example the K3s local-path provisioner, are on the local disk of one node and are not replicated.

### Is there a simpler solution without Kubernetes? {#k3s-simpler-without-kubernetes}

Yes. If you do not need the Kubernetes API, Helm charts or automatic scheduling, run your containers directly with [Docker](/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) or [Podman](/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) and the generic mirror.safe module. You deploy one module for each container or group of containers, with its own virtual IP address and replicated volumes. Some containers run on server 1 and others on server 2, so both servers are active (active-active). Each module fails over independently to the other server. There is no Kubernetes control plane, no datastore and no NFS layer to manage. In return, you choose which server runs each container: there is no automatic scheduling or scaling.

## Related pages {#related-pages}

  * [Quick installation guide: Kubernetes K3s (k3s.safe)](/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Docker high availability](/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Podman high availability](/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM high availability](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}
