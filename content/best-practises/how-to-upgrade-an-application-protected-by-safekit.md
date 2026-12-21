---
title: "How to upgrade an application protected by SafeKit"
canonical: "https://safekit.eviden.com/best-practises/how-to-upgrade-an-application-protected-by-safekit/"
description: "How to upgrade an application protected by SafeKit: minor and major upgrades, rolling upgrades, rollback options and the VM HA approach."
category: "best-practises"
lang: "en"
topics: "Upgrading a High Availability Application Protected by SafeKit, VM-Level High Availability, Application-Level High Availability, Choosing the Right Upgrade Strategy, Conclusion"
hashpart: "upgrading-a-high-availability-application-protected-by-safekit, vm-level-ha, app-level-ha, choosing-the-right-upgrade-strategy, conclusion"
image: "/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.jpg"
display_image: "/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.webp"
image_alt: "Upgrading an application in a SafeKit cluster: an administrator installs the new package on server 1 while external users stay connected to server 2"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# How to upgrade an application protected by SafeKit {#how-to-upgrade-an-application-protected-by-safekit}

<div class="hero">

<div class="hero-copy">

How to upgrade an application protected by SafeKit: minor and major upgrades, rolling upgrades, rollback options and the VM HA approach.

</div>

![Upgrading an application in a SafeKit cluster: an administrator installs the new package on server 1 while external users stay connected to server 2](/images/en/safekit-how-to-upgrade-an-application-protected-by-safekit.webp)

</div>

## Upgrading a High Availability Application Protected by SafeKit {#upgrading-a-high-availability-application-protected-by-safekit}

Keeping business-critical applications up to date is essential for security, performance, and access to new features. When an application is protected by SafeKit, the upgrade procedure depends on the high availability architecture in use.

There are two common deployment models:

  * **Virtual Machine High Availability**, where the application runs inside a protected virtual machine managed by SafeKit.
  * **Application-Level High Availability**, where the application is installed on two servers.


Each model offers different upgrade mechanisms and rollback strategies.

## VM-Level High Availability {#vm-level-ha}

With SafeKit VM failover solutions such as **hyperv.safe** and **kvm.safe**, the application is installed only once inside a virtual machine.

SafeKit protects the entire VM, not the application itself. This significantly simplifies maintenance operations.

### Simplified Upgrade Process {#simplified-upgrade-process}

Because you are working with a single VM instance of the application, maintenance is handled at the virtualization layer rather than through application-level failover.

The upgrade procedure is straightforward:

  1. Create a checkpoint or snapshot of the virtual machine using the Hyper-V or KVM management console.
  2. Perform the application upgrade inside the virtual machine.
  3. Validate the upgraded application.
  4. If the upgrade is successful, remove the snapshot and continue normal operation.
  5. If a problem occurs, restore the virtual machine from the snapshot and immediately return to the previous known working state.


Service interruption is limited to the duration normally required by the application's own upgrade procedure.

### Benefits of VM-Level Protection {#benefits-of-vm-level-protection}

  * Only one application instance to maintain.
  * No cluster-specific upgrade procedure.
  * Fast rollback through VM snapshots.
  * Reduced operational complexity.
  * Consistent upgrade process regardless of the protected application.


This approach is particularly attractive for packaged applications and commercial off-the-shelf software where application clustering is unavailable or difficult to implement.

## Application-Level High Availability {#app-level-ha}

In a traditional SafeKit cluster, the application is installed on two nodes: node 1 and node 2. SafeKit synchronizes application data between these nodes and automatically handles failover if needed.

### Minor Version Upgrade of the Application {#app-level-ha-minor}

A minor upgrade modifies only application binaries while keeping replicated data fully compatible between versions. Because the replicated data format does not change, SafeKit supports a rolling upgrade with minimal downtime. 

  1. The cluster initially runs in a **✅ PRIM (node 1) / ✅ SECOND (node 2)** configuration. The application runs on the PRIM node. The replicated data is continuously synchronized to the SECOND node.
  2. Stop the SafeKit module on the SECOND node. Its state becomes **❌ STOP (node 2)**. Upgrade the application and restart the module. During this operation, the application continues to run on node 1, in the **✅ ALONE (node 1)** state. No service interruption occurs.
  3. After restart, the upgraded node rejoins the cluster as **✅ SECOND (node 2)**. It resynchronizes the replicated data.
  4. Stop the PRIM node. Its state becomes **❌ STOP (node 1)**. SafeKit automatically performs a failover. The upgraded node becomes **✅ ALONE (node 2)**. The application is restarted on this node. Downtime is limited to the failover and application restart time.
  5. If the upgraded application works correctly on node 2, upgrade the remaining node (node 1) and restart its SafeKit module.
  6. After resynchronization, the cluster returns to a normal **✅ SECOND (node 1) / ✅ PRIM (node 2)** configuration. The original roles can be restored either manually using the SafeKit Administration Console or automatically through the SafeKit configuration.


**Rollback procedure**

  * At step 5, stop node 2, in the **✅ ALONE (node 2)** state.
  * Restart the original node (node 1) as primary, with the previous application version. Its state is **✅ ALONE (node 1)**.
  * Reinstall the previous version on the upgraded node (node 2).
  * Restore the normal **✅ PRIM (node 1) / ✅ SECOND (node 2)** configuration.


Downtime for the complete upgrade is limited to the transition from **✅ PRIM / ✅ SECOND** to **❌ STOP / ✅ ALONE**.

### Major Version Upgrade of the Application {#app-level-ha-major}

A major upgrade changes the format or structure of replicated data. Because data generated by the new version is no longer compatible with the old one, a rolling upgrade cannot be performed.

  1. The cluster initially runs in a **✅ PRIM (node 1) / ✅ SECOND (node 2)** configuration.
  2. Stop the SECOND node and then the PRIM node. The cluster transitions to **❌ STOP (node 1) / ❌ STOP (node 2)**.
  3. Upgrade the former PRIM node and restart it. The node starts alone, with the new application version. Its state is **✅ ALONE (node 1)**.
  4. Validate the upgraded application and verify that it works correctly.
  5. If validation is successful, upgrade the remaining node and restart its SafeKit module.
  6. The upgraded node becomes **✅ SECOND (node 2)**. It resynchronizes the application data. The cluster returns to a normal **✅ PRIM (node 1) / ✅ SECOND (node 2)** configuration.


**Rollback procedure**

  * At step 5, stop the upgraded node 1, in the **✅ ALONE (node 1)** state.
  * Restart the non-upgraded node (node 2) as primary. Its state is **✅ ALONE (node 2)**.
  * Reinstall the previous application version on the upgraded node.
  * Restore the original **✅ SECOND (node 1) / ✅ PRIM (node 2)** configuration.


Because replicated data is modified during the migration, downtime corresponds to the period between the **❌ STOP / ❌ STOP** state and the restart of the first upgraded node as **✅ ALONE**.

### Benefits of SafeKit for Application Upgrades {#why-safekit-simplifies-application-upgrades}

SafeKit minimizes operational risk:

  * Administrators upgrade one node at a time.
  * SafeKit maintains service availability whenever possible.
  * New versions are validated before production traffic is switched.
  * Administrators can quickly revert to the previous node if unexpected issues are detected.


## Choosing the Right Upgrade Strategy {#choosing-the-right-upgrade-strategy}

Deployment Model | Application Instances | Replicated Data Impact | Upgrade Approach  
---|---|---|---  
Application-Level HA | Two nodes | Depends on upgrade type | Rolling upgrade with failover  
VM-Level HA with hyperv.safe or kvm.safe | One VM | Managed inside VM | Snapshot, upgrade, validate, rollback if required  
  
## Conclusion {#conclusion}

SafeKit provides flexible high availability architectures that adapt to the operational requirements of different applications. Whether you protect a clustered application across two nodes or a single application instance running in a virtual machine, SafeKit enables controlled upgrades, minimizes downtime, and offers reliable recovery options whenever maintenance operations are required.


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}