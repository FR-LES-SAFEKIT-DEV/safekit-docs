---
title: "Install SafeKit for Docker high availability (mirror.safe)"
canonical: "https://safekit.eviden.com/quick-install/safekit-quick-installation-guide-with-docker/"
description: "Step-by-step guide: install the SafeKit mirror.safe module for Docker on Linux, with real-time container data replication and failover."
category: "quick-install"
lang: "en"
topics: "High Availability Quick Installation Guide for Docker, SafeKit High Availability Limitations, Overview of the SafeKit / Docker solution, Installation of the SafeKit / Docker solution on Linux (mirror.safe), Step by step configuration of the SafeKit / Docker solution, Demonstration of the SafeKit mirror solution"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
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

# Install SafeKit for Docker high availability (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Step-by-step guide: install the SafeKit mirror.safe module for Docker on Linux, with real-time replication of container data and automatic failover.

</div>

![Container high availability with SafeKit: containers replicated in real time between two servers with automatic failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Install SafeKit for Docker high availability (mirror.safe)](/images/en/safekit-docker-5-1024-install.svg "w:512")

To run several containers in an active-active cluster, deploy the **mirror.safe** module several times under different names, one module for each container. Apply this installation guide once for each module, with the container name, its replicated directories and its own virtual IP address. You can then choose the primary server of each module to share the load between the two servers.

![SafeKit Docker active-active cluster: container 1 is primary on server 1 and container 2 on server 2, each replicated in real time to the other server](/images/en/safekit-docker-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-en app="Docker" mod="mirror"  %}}
 

## Overview of the SafeKit / Docker solution {#overview-of-the-safekit--docker-solution}

The solution is described here: **💡[SafeKit: Docker High Availability & Real-Time Data Replication Software](</solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation of the SafeKit / Docker solution on Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### Prerequisites {#prerequisites}

  * You need the Docker application that you want to restart in SafeKit installed on 2 nodes (virtual machines or physical servers).



{{%  insert-safekit-installation-package-linux-en app="" mod="mirror"  %}}
 

### Example 1 with a Docker compose application {#example-1-with-a-docker-compose-application}

With a Docker compose application, you have a **docker-compose.yml** file describing the application and all its containers.

  * First, on both servers, install the docker compose application without starting it: **docker-compose -f docker-compose.yml up --no-start**
  * On one server, for each volume in docker-compose.yml, run this command: **docker volume inspect volume_name**  
It will return the **host directories of the docker volumes** (these paths are not given in docker-compose.yml).  
You will get a list of paths as **/var/lib/docker/volumes/ <volume_name>/_data**
  * Go to the **step-by-step configuration** section and 
    * deploy the **mirror.safe** module
    * set a **virtual IP address** that will be switched in case of failure
    * set the list of **/var/lib/docker/volumes/ <volume_name>/_data** as **replicated directories**
    * put respectively in start_prim and stop_prim scripts: **/usr/local/bin/docker-compose -f docker-compose.yml --no-ansi start** and **/usr/local/bin/docker-compose -f docker-compose.yml --no-ansi stop**


### Example 2 with a Docker application starting a set of containers {#example-2-with-a-docker-application-starting-a-set-of-containers}

We suppose here a Docker application **myappli** starting a set of containers.

  * First, on both servers, install **myappli** without starting it
  * On one server, list volumes used by myapply: **ls /var/lib/docker/volumes**  
Thus, you will get a list of paths as **/var/lib/docker/volumes/ <volume_name>/_data**
  * Go to the **step-by-step configuration** section and 
    * deploy the **mirror.safe** module
    * set a **virtual IP address** that will be switched in case of failure
    * set the list of **/var/lib/docker/volumes/ <volume_name>/_data** as **replicated directories**
    * put respectively in start_prim and stop_prim scripts: **/.../myappli start** and **/.../myappli stop**


### Example 3 with a simple Docker image {#example-3-with-a-simple-docker-image}

The configuration is presented on the example of the nginx Docker image (web server).

  * Docker volume creation  
On both servers, create a docker volume with the same name: **docker volume create replicated_vol**  
Get the directory path where the volume is stored on the host: **docker volume inspect replicated_vol**  
(for example : **/var/lib/docker/storage/replicated_vol/_data**)
  * Docker container creation  
On both servers, create a nginx docker container that bind to the previous volume: **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
Populate the volume with some index.html file: **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * Go to the **step-by-step configuration** section and 
    * deploy the **mirror.safe** module
    * set a **virtual IP address** that will be switched in case of failure
    * set **/var/lib/docker/storage/replicated_vol/_data** as a replicated directory
    * put respectively in start_prim and stop_prim scripts: **docker start mynginx** and **docker stop mynginx**
    * after SafeKit configuration, test access to index.html with **http://vitual-ip:9011**


## Step by step configuration of the SafeKit / Docker solution {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-en app="Docker" mod="mirror"  %}}
 

## Demonstration of the SafeKit mirror solution {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-en  %}}

{{%  insert-safekit-hub-en  %}}

{{%  insert-safekit-4-buttons-en  %}}