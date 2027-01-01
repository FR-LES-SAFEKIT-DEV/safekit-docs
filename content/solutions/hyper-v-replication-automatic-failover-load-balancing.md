---
title: "Hyper-V failover cluster without shared storage"
canonical: "https://safekit.eviden.com/solutions/hyper-v-replication-automatic-failover-load-balancing/"
aliases:
  - "/hyper-v-replication-automatic-failover-load-balancing/"
  - "/products/high-availability-software-for-application-clustering/hyper-v-replication-automatic-failover-load-balancing/"
description: "Hyper-V high availability with SafeKit: synchronous replication and automatic failover of virtual machines on 2 servers, with no SAN, witness or Active Directory."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a Hyper-V deployment, How the hyperv.safe module works, What happens during a Hyper-V failover, Native high availability for Hyper-V vs. SafeKit, Comparison of VM HA solutions on the market, When SafeKit is not the right choice for Hyper-V, Hyper-V high availability FAQ, Related pages"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Hyper-V failover cluster without shared storage {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Hyper-V high availability without a SAN: SafeKit replicates virtual machines in real time between two servers and restarts them automatically on failure.

</div>

![Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit Hyper-V high availability cluster: real-time VM replication and automatic failover](/images/en/safekit-vm-repli-720-720.svg "w:512")

## What SafeKit protects in a Hyper-V deployment {#safekit-hyperv-ha-cluster}

The Hyper-V role is installed on both Windows servers. SafeKit replicates the folder of each virtual machine (VM). This folder must contain **all the files of the VM**:

  * the **VM configuration** (`.vmcx`, `.vmrs`),
  * the **virtual hard disks** (`.vhdx`),
  * the **production checkpoints** of the VM.

The VM is created on one server only. On the other server, you only create its empty folder. At failover, SafeKit registers the VM in Hyper-V on the other server from the replicated configuration, then starts it.

Replication is synchronous and at byte level, with the NTFS permissions of the files. A write in the virtual disk is acknowledged only when it is on both servers, so no data written by the VM is lost (RPO = 0).

The VM keeps its own IP address. After a failover, it restarts on the other server with the same IP address: you do not configure a virtual IP address. Both servers must be on the same LAN or VLAN, with the same names of virtual switches.

Each VM runs in its own SafeKit module (up to 32 VMs). You choose the primary server of each VM, so both servers can run VMs (active-active).

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Quick installation guide: Hyper-V (hyperv.safe) ></a>

## How the hyperv.safe module works {#hyperv-safe-module}

The **hyperv.safe** module is a ready-to-use SafeKit configuration for Hyper-V on Windows. You set a few values in the SafeKit web console:

| Setting | Value in hyperv.safe |
|---|---|
| `VM_PATH` | The root of the replicated folders, for example `D:\Repli-Hyper-V`. |
| `VM_NAME` | The Hyper-V name of the VM, for example `VM1`. SafeKit replicates the folder `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` and `FORCE_STOP` | `stop` by default: the guest operating system shuts down. `save` saves the state of the VM, and `off` turns it off. |
| Start | `start_prim` starts the Hyper-V management service, registers the VM if it is not yet known on this server, and starts it. If a normal start fails, it removes the saved state and starts the VM again. |
| Start at boot | SafeKit sets the **Automatic Start Action** of the VM to **Nothing**: SafeKit starts the VM, not the Hyper-V host. |
| VM checker | A custom checker (`vmcheck.ps1`) uses the **Hyper-V Heartbeat Service** of the VM. If the VM stops responding (locked, crashed or stopped), SafeKit restarts it on the same server. After 3 restarts in 24 hours, the VM fails over to the other server. With the `stopstart` action, it fails over at once. The checker waits 50 seconds for the VM to boot (`-InitialGrace 10`, in 5-second steps). |
| Existing VM | If the files of a VM are in several folders, export the VM to one folder and import it again. The `preparevm.ps1` script of the module does it for you. |

The replicated folder must be on an **NTFS** volume: ReFS is not supported. Use **production checkpoints** only: standard checkpoints are not supported.

The scripts of the module are generic for any Hyper-V VM. You do not need to write scripts. If you need a specific sequence, you can customize them from the web console.

### Protecting the applications that run in the VM {#hyperv-applications-in-the-vm}

With VM-level high availability, SafeKit restarts the whole VM: the operating system, the applications and their data. You do not need to know the applications.

The VM checker detects that the VM is stopped, crashed or locked. It does not see an application that fails inside a running VM. To detect it:

  * **TCP checker:** add a TCP checker on the IP address of the VM and the port of the application.
  * **Custom checker:** add a script that tests the application, for example with a SQL query or an HTTP request.

When a checker detects a failure, SafeKit restarts the VM on the same server or fails it over to the other server.

## What happens during a Hyper-V failover {#safekit-hyperv-ha-how-it-works}

  1. **Normal operation:** the VM runs on the primary server. SafeKit replicates every write to the VM files to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If the VM stops responding to the Hyper-V heartbeat, SafeKit first restarts it on the same server.
  3. **Failover:** the secondary server registers the VM in Hyper-V, if needed, and starts it from its up-to-date copy of the VM files.
  4. **Recovery:** the guest operating system boots as after a power failure. The file systems and the databases in the VM run their normal crash recovery. As every write was replicated synchronously, no committed data is lost.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. The VM keeps running during this time.

The failover time is the detection time plus the boot time of the VM.

With the web console, you can also move a VM to the other server for planned maintenance. SafeKit shuts the VM down cleanly and starts it on the other server. This is not a live migration: the VM restarts.

## Native high availability for Hyper-V vs. SafeKit {#safekit-hyperv-ha-comparison}

Windows Server has native high availability options for Hyper-V. They are the right choice for large clusters, with many hosts and live migration. **SafeKit** is a simpler fit when you want a 2-server Hyper-V cluster with no shared storage, no quorum witness and no Active Directory.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering on a SAN | Yes | 2 servers + shared storage + quorum witness | Active Directory usually required (workgroup clusters supported for Hyper-V since Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Yes | 2 servers + quorum witness | Windows Server Datacenter edition  
Hyper-V Replica | No: manual failover | 2 servers | Asynchronous replication, every 30 seconds, 5 or 15 minutes: recent data can be lost  
SafeKit | Yes | 2 servers | Synchronous file replication and VM failover in one product; no witness, no Active Directory; Hyper-V on Windows Server or Windows 11

{{%  insert-safekit-comparison-vm-ha-en  %}}

## When SafeKit is not the right choice for Hyper-V {#safekit-ha-limitations}

  * **You need more than two hosts or live migration between many hosts:** use Windows Server Failover Clustering with shared storage or Storage Spaces Direct.
  * **The application cannot accept a VM restart:** a SafeKit failover restarts the VM. For a shorter failover, protect the application itself with an application-level module, for example the [SQL Server](/solutions/sql-server-high-availability-synchronous-replication-failover/) module.
  * **The VM files are on ReFS or use standard checkpoints:** move them to an NTFS volume and use production checkpoints.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication, such as Hyper-V Replica.
  * **The VMs are very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

See all the limits in the [Hyper-V quick installation guide](/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## Hyper-V high availability FAQ {#hyperv-ha-faq}

### Do I need Active Directory, a SAN or a quorum witness? {#hyperv-no-ad-san-witness}

No. SafeKit does not use Windows Server Failover Clustering. The two servers can be in a workgroup, with local disks only. A split-brain checker replaces the quorum witness.

### Can both servers run VMs at the same time? {#hyperv-active-active}

Yes. Deploy one hyperv.safe module for each VM and choose its primary server. For example, VM 1 runs on server 1 and VM 2 on server 2. Each VM is replicated to the other server and fails over independently.

### Does the VM keep its IP address after a failover? {#hyperv-ip-address}

Yes. The VM restarts on the other server with the same IP address. Both servers must be on the same LAN or VLAN, and the virtual switches used by the VM must have the same names on both servers.

### What does the VM checker monitor? {#hyperv-heartbeat-checker}

It uses the Hyper-V Heartbeat Service, an integration service that runs in the VM. If the VM does not answer the heartbeat, SafeKit restarts it. For maintenance, suspend the checker before you stop the VM or restore a checkpoint.

### Which guest operating systems are supported? {#hyperv-guest-os}

SafeKit does not depend on the guest operating system. It replicates the VM files and starts the VM with Hyper-V, so Windows and Linux VMs are protected in the same way. The VM checker uses the Hyper-V Heartbeat Service: keep the Hyper-V integration services enabled in the VM. They are built into Windows and into recent Linux kernels.

### Can I protect the application inside the VM? {#hyperv-application-protection}

Yes. See [Protecting the applications that run in the VM](#hyperv-applications-in-the-vm).

## Related pages {#related-pages}

  * [Quick installation guide: Hyper-V (hyperv.safe)](/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [KVM high availability](/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM-level or application-level high availability: which one to choose?](/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

Microsoft, Windows Server and Hyper-V are trademarks of the Microsoft group of companies.

{{%  insert-safekit-4-buttons-en  %}}