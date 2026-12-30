---
title: "Installa SafeKit per l’alta disponibilità di Docker (mirror.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-docker/"
description: "Guida passo-passo: installare il modulo SafeKit mirror.safe per Docker su Linux, con replica dei dati del container in tempo reale e failover."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Docker, Limiti dell’alta disponibilità di SafeKit, Panoramica della soluzione SafeKit/Docker, Installazione della soluzione SafeKit/Docker su Linux (mirror.safe), Configurazione passo-passo della soluzione SafeKit/Docker, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Installa SafeKit per l’alta disponibilità di Docker (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit mirror.safe per Docker su Linux, con replica in tempo reale dei dati dei container e failover automatico.

</div>

![Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Docker (mirror.safe)](/images/it/safekit-docker-5-1024-install.svg "w:512")

Per eseguire più container in un cluster active-active, distribuisci il modulo **mirror.safe** più volte con nomi diversi, un modulo per ogni container. Applica questa guida di installazione una volta per ogni modulo, con il nome del container, le sue directory replicate e il suo indirizzo IP virtuale. Puoi quindi scegliere il server primario di ogni modulo per ripartire il carico tra i due server.

![Cluster Docker active-active SafeKit: il container 1 è primario sul server 1 e il container 2 sul server 2, ciascuno replicato in tempo reale sull’altro server](/images/it/safekit-docker-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Docker" mod="mirror"  %}}
 

## Panoramica della soluzione SafeKit/Docker {#overview-of-the-safekit--docker-solution}

La soluzione è descritta qui: **💡 [SafeKit: software di replica dei dati in tempo reale e alta disponibilità Docker](</it/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## Installazione della soluzione SafeKit/Docker su Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### Prerequisiti {#prerequisites}

  * È necessario che l’applicazione Docker che si desidera riavviare in SafeKit sia installata su 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-linux-it app="" mod="mirror"  %}}
 

### Esempio 1 con un’applicazione Docker Compose {#example-1-with-a-docker-compose-application}

Con un’applicazione Docker Compose, si dispone di un file **docker-compose.yml** che descrive l’applicazione e tutti i suoi container.

  * Innanzitutto, su entrambi i server, installa l’applicazione docker compose senza avviarla: **docker-compose -f docker-compose.yml up --no-start**
  * Su un server, per ogni volume in docker-compose.yml, eseguire questo comando: **docker volume inspect nome_volume**  
Restituirà le **directory host dei volumi Docker** (questi percorsi non sono specificati in docker-compose.yml).  
Verrà visualizzato un elenco di percorsi come **/var/lib/docker/volumes/ <volume_name> /_data**
  * Passare alla sezione **di configurazione passo-passo** e 
    * distribuire il modulo **mirror.safe**
    * impostare un **indirizzo IP virtuale** che verrà commutato in caso di guasto
    * impostare l’elenco di **/var/lib/docker/volumes/ <volume_name> /_data** come **directory replicate**
    * inserire rispettivamente negli script start_prim e stop_prim: **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi start** e **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi stop**


### Esempio 2 con un’applicazione Docker che avvia un set di container {#example-2-with-a-docker-application-starting-a-set-of-containers}

Supponiamo qui un’applicazione Docker **myappli** che avvia un set di container.

  * Innanzitutto, su entrambi i server, installare **myappli** senza avviarlo
  * Su un server, elenca i volumi utilizzati da myapply: **ls /var/lib/docker/volumes**  
In questo modo, otterrai un elenco di percorsi come **/var/lib/docker/volumes/ <volume_name> /_data**
  * Passare alla sezione **di configurazione passo-passo** e 
    * distribuire il modulo **mirror.safe**
    * impostare un **indirizzo IP virtuale** che verrà commutato in caso di guasto
    * impostare l’elenco di **/var/lib/docker/volumes/ <volume_name> /_data** come **directory replicate**
    * inserire rispettivamente negli script start_prim e stop_prim: **/.../myappli start** e **/.../myappli stop**


### Esempio 3 con una semplice immagine Docker {#example-3-with-a-simple-docker-image}

La configurazione è presentata sull’esempio dell’immagine Docker di nginx (server web).

  * Creazione di un volume Docker  
Su entrambi i server, creare un volume Docker con lo stesso nome: **docker volume create replicated_vol**  
Ottieni il percorso della directory in cui il volume è archiviato sull’host: **docker volume inspect replicated_vol**  
(ad esempio: **/var/lib/docker/storage/replicated_vol/_data**)
  * Creazione di un container Docker  
Su entrambi i server, creare un container docker nginx che si colleghi al volume precedente: **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
Popolare il volume con un file index.html: **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * Passare alla sezione **di configurazione passo-passo** e 
    * distribuire il modulo **mirror.safe**
    * impostare un **indirizzo IP virtuale** che verrà commutato in caso di guasto
    * impostare **/var/lib/docker/storage/replicated_vol/_data** come directory replicata
    * inserire rispettivamente negli script start_prim e stop_prim: **docker start mynginx** e **docker stop mynginx**
    * dopo la configurazione SafeKit, testare l’accesso a index.html con **http://vitual-ip:9011**


## Configurazione passo-passo della soluzione SafeKit/Docker {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-it app="Docker" mod="mirror"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}