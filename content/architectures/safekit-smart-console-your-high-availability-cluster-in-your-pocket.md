---
title: "SafeKit Smart Console: manage your cluster from your phone"
canonical: "https://safekit.eviden.com/architectures/safekit-smart-console-your-high-availability-cluster-in-your-pocket/"
description: "SafeKit Smart Console: configure and monitor your high availability clusters from a browser or a smartphone, with no code and with real-time notifications."
category: "architectures"
lang: "en"
topics: "Smart Console: intuitive and error-free high availability on desktop and mobile, Table of contents, How does a SafeKit mirror cluster work with the web console?, How does a SafeKit farm cluster work with the web console?, How to monitor multiple modules and multiple clusters via the web console?, How to monitor alerts in the console and manage email notifications?"
hashpart: "smart-console-intuitive-mobile-and-error-free-high-availability, table-of-contents, safekit-mirror-cluster, safekit-farm-cluster, multipe-modules-clusters, safekit-notifications-cluster"
image: "/images/en/safekit-smart-console-high-availability-cluster.jpg"
display_image: "/images/en/safekit-smart-console-high-availability-cluster.webp"
image_alt: "SafeKit Smart Console on a smartphone: monitoring and alerts for a high availability cluster"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "W_qaeZmEozA"
    name: "SafeKit Web App for Cluster Management"
    description: "In this video, we dive into the powerful capabilities of the SafeKit web application—a robust solution for managing high-availability clusters with real-time..."
    uploadDate: "2025-08-20"
    duration: 41
  - id: "arSUU45_AJs"
    name: "Email Notifications on Failover with SafeKit"
    description: "Watch how SafeKit ensures high availability with automatic failover and instant email notifications. In this demo, a primary server fails, triggering a seaml..."
    uploadDate: "2025-08-19"
    duration: 56
---

# SafeKit Smart Console: manage your cluster from your phone {#safekit-smart-console-manage-your-cluster-from-your-phone}

<div class="hero">

<div class="hero-copy">

SafeKit Smart Console: configure and monitor your high availability clusters from a browser or a smartphone, with no code and with real-time notifications.

</div>

![SafeKit Smart Console on a smartphone: monitoring and alerts for a high availability cluster](/images/en/safekit-smart-console-high-availability-cluster.webp)

</div>

## Smart Console: intuitive and error-free high availability on desktop and mobile {#smart-console-intuitive-mobile-and-error-free-high-availability}

Redefine how you manage high availability with a solution built for **speed and simplicity**. The SafeKit Web Console offers a **zero-learning-curve** experience, allowing you to configure and control your infrastructure **without writing any code**.

Whether you are at your desk or on the move, the smartphone-compatible dashboard puts total cluster control at your fingertips. By streamlining the management of mirror and <span class="notranslate farm-term" translate="no">farm</span> modules, the Smart Console **eliminates human error** and ensures a seamless failover process for your most vital systems.

## Table of contents {#table-of-contents}

  * [How does a SafeKit mirror cluster work with the web console?](#safekit-mirror-cluster)
  * [How does a SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster work with the web console?](#safekit-farm-cluster)
  * [How to monitor multiple modules and multiple clusters via the web console?](#multipe-modules-clusters)
  * [How to monitor alerts in the console and manage email notifications?](#safekit-notifications-cluster)


## How does a SafeKit mirror cluster work with the web console? {#safekit-mirror-cluster}

### How to configure a SafeKit mirror cluster? {#safekit-mirror-cluster-configure}


![SafeKit Web Console: High Availability configuration dashboard showing heartbeat networks, virtual IP setup, and real-time directory replication for a mirror cluster.](/images/en/safekit-mirror-cluster-config.png "w:763")


The **SafeKit web console** provides an intuitive interface to orchestrate high availability for your critical applications. In just a few steps, you can configure a **SafeKit mirror cluster** to ensure business continuity:

  * **Application Failover (Macros Tab):** Define the specific application services to be automatically restarted in the event of a failure.
  * **Heartbeat network(s):** Dedicated communication path(s) used by cluster nodes to continuously monitor each other's health and availability and synchronize failover decisions.
  * **Virtual IP Management:** Set up the Virtual IP (VIP) for transparent client reconnection after a failover.
  * **Real-Time Replication:** Select the critical directories for host-based, synchronous byte-level replication.
  * **Checkers:** Monitor the health of the application and trigger an automatic recovery if a process failure is detected.


The SafeKit cluster includes a dedicated split-brain checker to resolve network isolation issues without the need for a third witness machine or an additional heartbeat network. Learn more about [heartbeat, failover and quorum in a cluster](</best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### How to monitor a SafeKit mirror cluster? {#safekit-mirror-cluster-monitoring}


![SafeKit Web Console: Real-time monitoring of a 2-node mirror cluster showing PRIM and SECOND states with active data replication.](/images/en/safekit-mirror-cluster-monitor.png "w:478")


The **SafeKit management console** offers a unified view of your high availability infrastructure. It allows administrators to monitor the **operational state** of the cluster and track data synchronization in real-time.

For a 2-node mirror cluster, the console clearly displays the roles of each server:

  * **PRIM (Primary):** The active node currently running the application and managing the Virtual IP. It performs writes to the local storage and real-time replication to the secondary node.
  * **SECOND (Secondary):** The standby node receiving synchronous byte-level updates. It is ready to take over instantly if the Primary fails.
  * **ALONE State:** Visually alerts you when the cluster is running on a single node (e.g., during maintenance or after a failure), indicating that redundancy is temporarily lost.
  * **Resynchronization Progress:** When a failed node recovers, its status turns orange during background data reintegration, ensuring no downtime during the "return to normal" phase.


Beyond simple status icons, the interface provides **one-click failover orchestration** via the **`...` menu**, allowing you to manually reassign the primary role for planned maintenance while ensuring continuous availability for user activity.

## How does a SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster work with the web console? {#safekit-farm-cluster}

### How to configure a SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster? {#safekit-farm-cluster-configuration}


![SafeKit Web Console: farm cluster configuration for network load balancing and virtual IP management.](/images/en/safekit-farm-cluster-config.png "w:966")


The **SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster** is designed for high availability and scalability of services. The configuration focuses on distributing incoming traffic across both nodes simultaneously:

  * **Load Balanced Services (Macros tab):** Define the specific application services (e.g., Apache, IIS, Nginx) to be kept active on all nodes.
  * **Heartbeat network(s):** Communication path(s) used to detect if a node has left the <span class="notranslate farm-term" translate="no">farm</span>, triggering an immediate redistribution of the load.
  * **Virtual IP (<span class="notranslate farm-term" translate="no">farm</span> VIP):** Unlike in a mirror cluster, the virtual IP address of a <span class="notranslate farm-term" translate="no">farm</span> cluster is shared between all nodes, and a kernel filtering algorithm distributes the network traffic.
  * **Load Balancing Rules:** Define the traffic distribution policy based on the source IP address or port.
  * **Checkers:** Monitor the health of the application and trigger an automatic restart if a process failure is detected.


### How to monitor a SafeKit <span class="notranslate farm-term" translate="no">farm</span> cluster? {#safekit-farm-cluster-monitoring}


![SafeKit Console: Monitoring a 2-node farm cluster showing both nodes in UP state with active load balancing.](/images/en/safekit-farm-cluster-monitor.png "w:473")


Monitoring a <span class="notranslate farm-term" translate="no">farm</span> cluster provides visibility into the **active-active** nature of the infrastructure, where all nodes contribute to the application's performance (showing 2 nodes in this example; scalable to additional nodes):

  * **UP State (50% on 2 nodes):** In a healthy <span class="notranslate farm-term" translate="no">farm</span>, both nodes are in the "UP" (50%) state, meaning they are both actively receiving and processing client requests via the shared Virtual IP.
  * **Automatic Re-balancing:** If one node fails, the console visually shows the remaining node taking 100% of the traffic. There is no "failover" delay, as the surviving node is already active (aside from a detection time of a few seconds).
  * **Node Insertion:** When a repaired node is restarted, it transitions from "STOP" to "UP" and automatically starts receiving its portion of the load without administrator intervention.
  * **No Data Sync:** Note that in a <span class="notranslate farm-term" translate="no">farm</span> cluster, there is no orange resynchronization state, as nodes are expected to be stateless or share a backend database (which can be protected separately in a mirror cluster).


Beyond simple status icons, the interface provides one-click node management via the **`...` menu**, allowing you to manually stop or start a node for planned maintenance while the shared Virtual IP automatically redistributes traffic without interrupting user activity.

## How to monitor multiple modules and multiple clusters via the web console? {#multipe-modules-clusters}

### Multi-module visualization within a single cluster {#safekit-multi-module}


![SafeKit Web Console: 4 Hyper-V modules deployed on the same 2-node cluster.](/images/en/safekit-hyperv-console-4.jpg "w:966")


When deploying **multiple modules** on a single 2-node cluster, the SafeKit Web Console provides **individual monitoring widgets** for each module. This is particularly valuable for **SafeKit Hyper-V** solutions. 

**Example:** In the figure with a setup with 4 protected VMs:

  * The console is connected to node1 which acts as a proxy to communicate with node2.
  * The console displays **4 widgets** (one for each VM).
  * Each VM runs on its PRIM node and is replicated to its SECOND node.
  * Administrators can see in real time which VMs are active on each node: VM1 and VM2 on node1, VM3 and VM4 on node2.
  * Administrators can easily migrate a VM from one node to the other using the **`...` menu**.


This granular visibility ensures that even in high-density environments, you maintain total control and immediate awareness of every replicated workload. 

### Multi-cluster visualization {#safekit-multi-cluster}


![SafeKit Web Console: 4 clusters deployed on 8 servers.](/images/en/safekit-console-north-south-east-west-801.jpg "w:966")


When deploying **multiple clusters** across several servers, you can either use multiple browser tabs to connect to each cluster or utilize the console's PWA (Progressive Web App) feature. By using the PWA, you remove the browser's navigation menus, saving screen space to better organize cluster monitoring on your desktop. 

**Example:** The figure shows four PWA consoles monitoring four video surveillance clusters located in the north, south, west and east.

**Note:** When you have too many clusters to display on a single desktop, SafeKit offers notifications to help detect errors across numerous clusters. 

## How to monitor alerts in the console and manage email notifications? {#safekit-notifications-cluster}

### How can I receive instant alerts for module state changes and critical events? {#how-can-i-receive-instant-alerts-for-module-state-changes-and-critical-events}

The SafeKit web console leverages native browser capabilities to emit **instant notifications** whenever a module state change occurs. This ensures critical events are brought to your attention immediately, even when the console is in a background tab.

  * **Security:** Notifications require access via **HTTPS** or localhost.
  * **PWA Integration:** Install the console as a Progressive Web App (PWA) on desktop or mobile for a native app-like experience.
  * **Mobile Alerts:** On mobile, notifications are available exclusively through the PWA, with HTTPS being mandatory.


This mechanism alerts users immediately about critical events, enhancing prompt awareness of cluster status and reducing response times.

### SafeKit Video: Console on Smartphone (0:42) {#demo-console}

  * 🎬 [Console on Smartphone for Cluster Management](https://www.youtube.com/watch?v=W_qaeZmEozA&t=0s) (0:42)

### How can I set up automated email alerts in SafeKit? {#how-can-i-set-up-automated-email-alerts-in-safekit}

SafeKit automatically logs all **major cluster events into the system logs**, enabling seamless integration with any monitoring tool on the market. Additionally, it includes a dedicated **Email Notification Agent** designed to monitor these logs and deliver critical alerts directly to your inbox. This ensures that stakeholders remain informed even when the web console is not being actively monitored. 

  * **Smart Grouping:** To reduce noise, the agent groups events occurring within a short period into a single summary email.
  * **Full Coverage:** The agent is installed on all nodes and must be explicitly configured with SMTP details to be enabled.
  * **Customizable Recipients:** Direct alerts to specific IT teams or management aliases to ensure a prompt response.


By combining real-time PWA alerts with intelligent email grouping, SafeKit provides a multi-layered notification strategy for mission-critical operations.

### SafeKit Video: Email Notifications on Failover (0:56) {#demo-notifications}

  * 🎬 [Email Notifications on Failover](https://www.youtube.com/watch?v=arSUU45_AJs&t=0s) (0:56)


{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}