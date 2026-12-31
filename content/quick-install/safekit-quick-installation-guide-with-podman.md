---
title: "Install SafeKit for Podman high availability (mirror.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-podman/"
aliases:
  - "/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/safekit-quick-installation-guide-with-podman/"
  - "/products/high-availability-software-for-application-clustering/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/safekit-quick-installation-guide-with-podman/"
  - "/safekit-quick-installation-guide-with-podman/"
description: "Step-by-step guide: install the SafeKit mirror.safe module for Podman on Linux, with real-time container data replication and failover."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Podman, SafeKit High Availability Limitations, Overview of the SafeKit / Podman solution, Installation of the SafeKit / Podman solution on Linux (mirror.safe), Step by step configuration of the SafeKit / Podman solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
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
---

# Install SafeKit for Podman high availability (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit mirror.safe module for Podman on Linux, with real-time replication of container data and automatic failover.

</div>

![Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Install SafeKit for Podman high availability (mirror.safe)](/images/en/safekit-podman-5-1024-install.svg "w:512")

To run several containers in an active-active cluster, deploy the **mirror.safe** module several times under different names, one module for each container. Apply this installation guide once for each module, with the container name, its replicated directories and its own virtual IP address. You can then choose the primary server of each module to share the load between the two servers.

![SafeKit Podman active-active cluster: container 1 is primary on server 1 and container 2 on server 2, each replicated in real time to the other server](/images/en/safekit-podman-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Podman" mod="mirror"  %}}
 

## Overview of the SafeKit / Podman solution {#overview-of-the-safekit--podman-solution}

The solution is described here: **💡[SafeKit: Podman High Availability & Real-Time Data Replication Software](</solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## Installation of the SafeKit / Podman solution on Linux (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### Prerequisites {#prerequisites}

  * You need the Podman application that you want to restart in SafeKit installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-linux-en app="" mod="mirror"  %}}
 

### Example with a simple container image {#example-with-a-simple-container-image}

In this example, we will show how SafeKit could manage a nginx (web server) container, ie : replication of a directory accessed in the container and restart of the container on another node in case of failure.

#### Prerequisites {#prerequisites-1}

  * Create a replicated directory **on both nodes**  
Create a directory **/replicated_dir_path** that will be replicated by SafeKit and that will contain html pages served by nginx
  * Populate this directory with an initial html file **on both nodes**
        
        cp index.html /replicated_dir_path

  * Create a container **on both nodes**  
Create a nginx container on both nodes that bind the **/replicated_dir_path** directory to **/usr/share/nginx/html** : 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### SafeKit configuration {#safekit-configuration}

  * Go to the **step-by-step configuration** section
  * Create and configure a **mirror.safe** module
  * Set a **virtual IP address** that will be switched in case of failure
  * Set **/replicated_dir_path** as a replicated directory
  * Put respectively in start_prim and stop_prim scripts: **podman start mynginx** and **podman stop mynginx**  
Note: You may have to use "podman start --security-opt label=disable mynginx" with SE Linux.
  * Deploy and start the SafeKit mirror module


#### Tests {#tests}

  * Test access to nginx at **http://vitual-ip:9011/index.html**
  * Test replication:  
On the node in SafeKit PRIM state, add some other html files to the replicated directory: 
        
        cp page.html /replicated_dir_path

  * Stop the mirror module on the node in SafeKit PRIM state
  * Test that container has been restarted on the secondary node
  * Test access to **http://vitual-ip:9011/index.html** and to **http://vitual-ip:9011/page.html**


## Step by step configuration of the SafeKit / Podman solution {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-en app="Podman" mod="mirror"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}