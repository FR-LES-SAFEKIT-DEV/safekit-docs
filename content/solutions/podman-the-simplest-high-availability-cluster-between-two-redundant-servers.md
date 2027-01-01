---
title: "Podman high availability with zero data loss"
canonical: "https://safekit.eviden.com/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
aliases:
  - "/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
  - "/products/high-availability-software-for-application-clustering/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Podman high availability with SafeKit: a simple Kubernetes alternative, with synchronous replication and active-active on 2 servers."
category: "solutions"
lang: "en"
topics: "How the SANless SafeKit Mirror Cluster Works with Podman, What SafeKit protects in a Podman deployment, How to configure the mirror.safe module for Podman, How does the SafeKit mirror cluster work for Podman?, Comparison: SafeKit vs. Container Orchestrators (Kubernetes/Docker Swarm/Nomad), Comparison: SafeKit SANless Cluster vs. Traditional Podman HA, Comparison: SafeKit vs. Open-Source Linux HA (Pacemaker/Corosync/DRBD), When SafeKit is not the right choice for Podman, FAQ: How does SafeKit implement high availability for Podman?, Related pages"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Podman high availability with zero data loss {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Podman high availability with SafeKit: a simple Kubernetes alternative, with synchronous replication and active-active on 2 servers.

</div>

![Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Podman active-active cluster: container 1 is primary on server 1 and container 2 on server 2, each replicated in real time to the other server](/images/en/safekit-podman-active-active-720-720.svg "w:512")

**High availability for Podman containers with the SafeKit SANless architecture.**

You can run several containers in the same 2-node cluster. Deploy the **mirror.safe** module several times under different names, one module for each container or group of containers. Each module has its own virtual IP address, its own replicated directories and its own restart scripts.

Each module replicates the data of its container in real time and fails over independently. Container 1 can run on server 1 while container 2 runs on server 2: both servers are active and share the load. This is an **active-active cluster**. If a server fails, the other server runs all the containers.

With the SafeKit web console, you can move each module from one server to the other to balance the load. Size each server so that it can run all the containers alone after a failover. A cluster can run up to 32 mirror modules.

This is a simple alternative to **Kubernetes** for sites with two servers. It has clear limits: the load sharing is static (you decide which server runs each container), the cluster has only 2 nodes, and there is no automatic scheduling or scaling of containers. In return, it is much simpler to deploy and to operate: there is no control plane, no etcd quorum with 3 nodes, and no Ingress or distributed storage layer to manage. If you need Kubernetes on two servers, see [Kubernetes K3s high availability with just two nodes](</solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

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

## What SafeKit protects in a Podman deployment {#what-safekit-protects-podman}

Podman is installed on both servers. Podman has no daemon: each container runs as a normal process, so there is no engine service to fail over. SafeKit replicates only the **persistent data** of your containers:

  * the **Podman volumes**, in `/var/lib/containers/storage/volumes/<volume>/_data` for containers run by root,
  * the **host folders** mounted in the containers (bind mounts),
  * optionally, your **Quadlet files**, Compose file or configuration files, if you keep them in a replicated folder.

Do not replicate the whole container storage (`/var/lib/containers/storage`): it holds the images and the state of each server.

The container **images** are not replicated. Pull the same images, with the same tags, on both servers, for example from the same registry. Create the containers on both servers without starting them, for example with `podman create`.

Clients connect to the application through a **virtual IP address**. After a failover, they reconnect to the same address on the other server.

## How to configure the mirror.safe module for Podman {#podman-mirror-safe-configuration}

Podman uses the generic **mirror.safe** module, delivered with SafeKit. You set a few values in the SafeKit web console:

| Setting | Value for Podman |
|---|---|
| Virtual IP address | The address that clients use. Publish the ports of the containers on all the addresses of the host (the default `-p 8080:80`), so that the container answers on the virtual IP address. |
| Replicated folders | The `_data` folders of the Podman volumes (`podman volume inspect <volume>` gives the path) and the bind-mounted host folders. |
| `start_prim` script | Starts the containers, for example `podman start <container>`, `podman pod start <pod>`, or `systemctl start <container>.service` for a container defined with Quadlet. |
| `stop_prim` script | Stops them, for example `podman stop <container>`, `podman pod stop <pod>` or `systemctl stop <container>.service`. |
| Start at boot | The containers must not start at boot: SafeKit starts them on the primary server only. With Quadlet, do not add the container to a boot target. |
| SELinux | If SELinux blocks the access to a bind-mounted folder, start the container with `--security-opt label=disable`, or relabel the folder with the `:Z` option on both servers. |

SafeKit runs `start_prim` on the primary server and `stop_prim` before a failover or a switchover. You can put any command in these scripts, for example to start several containers or pods in a given order.

**Rootless containers:** the volumes of a user are in `~/.local/share/containers/storage/volumes/`. Replicate these folders, and start the containers as this user in `start_prim`, for example with `runuser -l <user> -c "podman start <container>"`.

### Protecting the application that runs in the containers {#podman-application-checkers}

  * **One module per application:** put the containers or the pod of one application (for example a web server and its database) in the same module, with their volumes. SafeKit starts them, stops them and fails them over together.
  * **Application checkers:** add a TCP checker on the virtual IP address and the port of the application, or a custom checker: a script that tests the application, for example with an HTTP request or a SQL query, or that checks with `podman ps` that the container is running. When a checker detects a failure, SafeKit restarts the containers on the same server or fails them over to the other server.

## How does the SafeKit mirror cluster work for Podman? {#safekit-mirror-cluster}

  1. **Normal operation:** the containers run on the primary server. SafeKit replicates every write to their volumes and folders to the secondary server in real time, synchronously (RPO = 0).
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If a checker detects an application failure, SafeKit first restarts the containers on the same server.
  3. **Failover:** the secondary server takes the virtual IP address and runs `start_prim`. The containers start from their up-to-date volumes.
  4. **Recovery:** the applications in the containers start as after a power failure. As every write was replicated synchronously, no committed data is lost.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. The containers keep running during this time.

The failover time is the detection time plus the start time of the containers.

For details on replication, heartbeats and split-brain protection, see the [mirror cluster architecture](/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Comparison: SafeKit vs. Container Orchestrators (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterion | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Minimum nodes for HA | 2 | 3 control-plane nodes (etcd quorum) | 3 managers (Raft quorum) | 3 servers (Raft quorum)  
Replication of persistent data | Built in: synchronous replication | Separate storage layer: SAN/NAS or distributed storage (CSI) | External storage (volume plugins or CSI) | External storage (CSI plugins)  
Load sharing | Static: you choose the server of each container | Automatic scheduling and scaling | Automatic scheduling of replicated services | Automatic scheduling  
Deployment and operation | Simple: one product and a web console | Complex: control plane, networking and storage to manage | Simpler than Kubernetes | Simpler than Kubernetes  

Kubernetes is a registered trademark of The Linux Foundation. Docker and Docker Swarm are trademarks of Docker, Inc. HashiCorp and Nomad are trademarks of HashiCorp, Inc. DRBD is a registered trademark of LINBIT.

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
Fencing (STONITH) | Required to prevent data corruption: STONITH (Shoot The Other Node In The Head) powers off or reboots the failed server through a fence device, such as the server management board (IPMI/iDRAC/iLO), a watchdog with SBD or a cloud API. | Software-based: [split-brain resolution without extra hardware.](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manual and technical: risk of data divergence or split-brain during resynchronization. | Automatic and transparent: background resynchronization and safe failback.  
Maintenance | Specialized skills are required to update and troubleshoot each component. | Easy to maintain by system administrators with the web console.

## When SafeKit is not the right choice for Podman {#safekit-ha-limitations}

  * **You need automatic scheduling, scaling or more than two nodes:** use an orchestrator such as Kubernetes. With SafeKit, you choose which server runs each group of containers.
  * **The containers are stateless:** if they keep no data, several instances behind a load balancer can be enough. SafeKit also provides [farm clusters](/architectures/network-load-balancing-cluster/) with load balancing for stateless applications.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The data volumes are very large or hold millions of files:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s. It also takes longer with more than about 1,000,000 files.
  * **You need more than 32 independent modules:** a SafeKit cluster runs at most 32 mirror modules.

See all the limits in the [Podman quick installation guide](/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations).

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

### Can I run several Podman containers in an active-active cluster? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Yes. Deploy one **mirror.safe** module for each container, under a different name. Each module replicates and restarts its container independently, with its own virtual IP address. Some containers run on server 1 and others on server 2, so both servers are active. With the SafeKit console, you can move each container from one server to the other to balance the load.

### Does SafeKit work with rootless Podman? {#podman-rootless}

Yes. Replicate the volumes stored in the home folder of the user, and start the containers as this user in the `start_prim` script. The user and its configuration must exist on both servers.

### Can I use Quadlet and systemd to manage the containers? {#podman-quadlet-systemd}

Yes. Define the containers with Quadlet files on both servers, without enabling them at boot. Then put `systemctl start` and `systemctl stop` of the generated services in `start_prim` and `stop_prim`.

## Related pages {#related-pages}

  * [Quick installation guide: Podman (mirror.safe)](/quick-install/safekit-quick-installation-guide-with-podman/)
  * [Docker high availability](/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Kubernetes K3s high availability with two nodes](/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM high availability](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}