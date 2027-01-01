---
title: "Linux KVM failover cluster without shared storage"
canonical: "https://safekit.eviden.com/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
aliases:
  - "/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
  - "/products/high-availability-software-for-application-clustering/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "KVM high availability with SafeKit: synchronous replication and automatic failover of Linux KVM virtual machines on 2 servers, with no SAN, Ceph or DRBD."
category: "solutions"
lang: "en"
topics: "What SafeKit protects in a KVM deployment, How the kvm.safe module works, What happens during a KVM failover, Native high availability for KVM vs. SafeKit, Comparison of VM HA solutions on the market, When SafeKit is not the right choice for KVM, KVM high availability FAQ, Related pages"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Linux KVM failover cluster without shared storage {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

KVM high availability without a SAN: SafeKit replicates Linux virtual machines in real time between two servers and restarts them automatically on failure.

</div>

![Virtual machine high availability with SafeKit: virtual machines replicated between two hypervisor hosts and restarted on the second host after a failure](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit KVM high availability cluster: real-time VM replication and automatic failover](/images/en/safekit-kvm-repli-720-720.svg "w:512")

## What SafeKit protects in a KVM deployment {#safekit-kvm-ha-cluster}

KVM and libvirt are installed on both Linux servers. SafeKit replicates the folder of each virtual machine (VM), which contains:

  * the **virtual disks** of the VM (`.qcow2` or raw image files),
  * optionally, the libvirt **snapshot metadata** of the VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

The VM definition (the libvirt XML file) is not replicated. You define the VM on both servers with `virsh define`, from the same XML file. When you change the VM configuration on one server, apply it again on the other server.

Replication is synchronous and at byte level. A write in the virtual disk is acknowledged only when it is on both servers, so no data written by the VM is lost (RPO = 0).

The VM keeps its own IP address. After a failover, it restarts on the other server with the same IP address: you do not configure a virtual IP address. Both servers must be on the same LAN or VLAN.

Each VM runs in its own SafeKit module (up to 32 VMs). You choose the primary server of each VM, so both servers can run VMs (active-active).

<a class="btn-quick-install" href="/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Quick installation guide: KVM (kvm.safe) ></a>

## How the kvm.safe module works {#kvm-safe-module}

The **kvm.safe** module is a ready-to-use SafeKit configuration for KVM on Linux. You set two values in the SafeKit web console, `VM_PATH` and `VM_NAME`:

| Setting | Value in kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` by default: the root of the replicated folders. |
| `VM_NAME` | `vm1` by default: the libvirt name of the VM. SafeKit replicates the folder `VM_PATH/VM_NAME`. |
| Start | `start_prim` runs `virsh start` and checks that the VM reaches the `running` state. If it does not, SafeKit logs the error and stops the module. |
| Stop | `stop_prim` runs `virsh shutdown`: the guest operating system shuts down cleanly. A forced stop runs `virsh destroy --graceful`. |
| VM checker | A custom checker (`vmcheck`) reads the state of the VM with `virsh domstate` every 5 seconds. If the VM is not running, SafeKit restarts it on the same server. After 3 restarts in 24 hours, the VM fails over to the other server. With the `stopstart` action, it fails over at once. |
| Start at boot | Disable the libvirt autostart of the VM on both servers (`virsh autostart <VM> --disable`): SafeKit starts the VM. |
| Snapshots | To replicate the libvirt snapshots of the VM, enable the second replicated folder of the module (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Before you configure the module, put each VM in its own folder: for example, move `vm1.qcow2` to `/var/lib/libvirt/images/vm1/` and change the disk path with `virsh edit`. Set the disk cache to `none` (`cache='none'`) for data integrity after a crash.

The `start_prim` and `stop_prim` scripts are generic for any KVM VM. You do not need to write scripts. If you need a specific sequence, you can customize them from the web console.

### Protecting the applications that run in the VM {#kvm-applications-in-the-vm}

With VM-level high availability, SafeKit restarts the whole VM: the operating system, the applications and their data. You do not need to know the applications.

The VM checker detects that the VM is stopped or has crashed. It does not see an application that fails inside a running VM. To detect it:

  * **TCP checker:** add a TCP checker on the IP address of the VM and the port of the application.
  * **Custom checker:** add a script that tests the application, for example with a SQL query or an HTTP request.

When a checker detects a failure, SafeKit restarts the VM on the same server or fails it over to the other server.

## What happens during a KVM failover {#safekit-kvm-ha-how-it-works}

  1. **Normal operation:** the VM runs on the primary server. SafeKit replicates every write to its virtual disks to the secondary server in real time.
  2. **Failure:** if the primary server stops, the secondary server detects it (30 seconds by default). If the VM stops or crashes, SafeKit first restarts it on the same server.
  3. **Failover:** the secondary server starts the VM with `virsh start`, from its up-to-date copy of the virtual disks.
  4. **Recovery:** the guest operating system boots as after a power failure. The file systems and the databases in the VM run their normal crash recovery. As every write was replicated synchronously, no committed data is lost.
  5. **Failback:** when the first server is back, SafeKit resynchronizes only the modified data in the background. The VM keeps running during this time.

The failover time is the detection time plus the boot time of the VM.

With the web console, you can also move a VM to the other server for planned maintenance. SafeKit shuts the VM down cleanly and starts it on the other server. This is not a live migration: the VM restarts.

## Native high availability for KVM vs. SafeKit {#safekit-kvm-ha-comparison}

Linux has several high availability stacks for KVM. They are the right choice for large clusters, with many hosts and live migration. **SafeKit** is a simpler fit when you want a 2-server KVM cluster with no shared storage, no distributed storage and no quorum device.

Solution | Automatic failover | Minimum infrastructure | Notes  
---|---|---|---  
Pacemaker + DRBD | Yes | 2 servers + fencing (STONITH), often a quorum device | Several components to configure: Corosync, Pacemaker, DRBD, libvirt resource  
Proxmox VE HA + Ceph | Yes | 3 servers | Distributed storage (Ceph)  
Proxmox VE HA + ZFS replication | Yes | 3 servers (or 2 + an external QDevice) | Asynchronous replication, every minute or more: data written since the last replication can be lost  
SafeKit | Yes | 2 servers | Synchronous file replication and VM failover in one product; no quorum device

{{%  insert-safekit-comparison-vm-ha-en  %}}

## When SafeKit is not the right choice for KVM {#safekit-ha-limitations}

  * **You need more than two hosts or live migration between many hosts:** use a KVM cluster with shared or distributed storage, such as Proxmox VE with Ceph.
  * **The application cannot accept a VM restart:** a SafeKit failover restarts the VM. For a shorter failover, protect the application itself with an application-level module, for example the [PostgreSQL](/solutions/postgresql-high-availability-synchronous-replication-failover/) or [MySQL](/solutions/mysql-high-availability-synchronous-replication-failover/) module.
  * **The virtual disks are not files:** SafeKit replicates folders of files. VM disks stored on LVM logical volumes, Ceph RBD or iSCSI LUNs must first be converted to image files.
  * **The two sites are far apart:** synchronous replication needs a low latency, typically a round-trip time below 5 ms. For high latency, use an asynchronous replication.
  * **The VMs are very large:** after a failure, resynchronization takes about 3 hours per TB on a 1 Gb/s network and about 1 hour per TB on 10 Gb/s.

See all the limits in the [KVM quick installation guide](/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## KVM high availability FAQ {#kvm-ha-faq}

### Do I need shared storage, Ceph or DRBD? {#kvm-no-shared-storage}

No. SafeKit replicates the VM files between the local disks of the two servers. There is no SAN, no distributed storage and no separate replication layer to manage.

### Can both servers run VMs at the same time? {#kvm-active-active}

Yes. Deploy one kvm.safe module for each VM and choose its primary server. For example, VM 1 runs on server 1 and VM 2 on server 2. Each VM is replicated to the other server and fails over independently.

### Does the VM keep its IP address after a failover? {#kvm-ip-address}

Yes. The VM restarts on the other server with the same IP address. Both servers must be on the same LAN or VLAN.

### Which guest operating systems are supported? {#kvm-guest-os}

SafeKit does not depend on the guest operating system. It replicates the virtual disks and starts the VM with libvirt, so Linux and Windows VMs are protected in the same way.

### Can I protect the application inside the VM? {#kvm-application-protection}

Yes. See [Protecting the applications that run in the VM](#kvm-applications-in-the-vm).

## Related pages {#related-pages}

  * [Quick installation guide: KVM (kvm.safe)](/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hyper-V high availability](/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Mirror cluster architecture: real-time replication and failover](/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM-level or application-level high availability: which one to choose?](/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server high availability](/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle high availability](/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL high availability](/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [All SafeKit high availability solutions](/solutions/)

{{%  insert-safekit-4-buttons-en  %}}