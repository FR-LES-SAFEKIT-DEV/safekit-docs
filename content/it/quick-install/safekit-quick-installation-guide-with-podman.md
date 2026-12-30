---
title: "Installa SafeKit per l’alta disponibilità di Podman (mirror.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-podman/"
description: "Guida passo-passo: installare il modulo SafeKit mirror.safe per Podman su Linux, con replica dei dati del container in tempo reale e failover."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Podman, Limiti dell’alta disponibilità di SafeKit, Panoramica della soluzione SafeKit/Podman, Installazione della soluzione SafeKit/Podman su Linux (mirror.safe), Configurazione passo-passo della soluzione SafeKit/Podman, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installa SafeKit per l’alta disponibilità di Podman (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit mirror.safe per Podman su Linux, con replica in tempo reale dei dati dei container e failover automatico.

</div>

![Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Podman (mirror.safe)](/images/it/safekit-podman-5-1024-install.svg "w:512")

Per eseguire più container in un cluster active-active, distribuisci il modulo **mirror.safe** più volte con nomi diversi, un modulo per ogni container. Applica questa guida di installazione una volta per ogni modulo, con il nome del container, le sue directory replicate e il suo indirizzo IP virtuale. Puoi quindi scegliere il server primario di ogni modulo per ripartire il carico tra i due server.

![Cluster Podman active-active SafeKit: il container 1 è primario sul server 1 e il container 2 sul server 2, ciascuno replicato in tempo reale sull’altro server](/images/it/safekit-podman-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Podman" mod="mirror"  %}}
 

## Panoramica della soluzione SafeKit/Podman {#overview-of-the-safekit--podman-solution}

La soluzione è descritta qui: **💡 [SafeKit: software di alta disponibilità e replica di dati in tempo reale Podman](</it/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## Installazione della soluzione SafeKit/Podman su Linux (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### Prerequisiti {#prerequisites}

  * È necessario che l’applicazione Podman che si desidera riavviare in SafeKit sia installata su 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-linux-it app="" mod="mirror"  %}}
 

### Esempio con una semplice immagine container {#example-with-a-simple-container-image}

In questo esempio, mostreremo come SafeKit può gestire un container nginx (server web), ovvero: la replica di una directory a cui si accede nel container e il riavvio del container su un altro nodo in caso di guasto.

#### Prerequisiti {#prerequisites-1}

  * Creare una directory replicata **su entrambi i nodi**  
Creare una directory **/replicated_dir_path** che verrà replicata da SafeKit e che conterrà le pagine HTML servite da nginx
  * Popolare questa directory con un file html iniziale **su entrambi i nodi**
        
        cp index.html /replicated_dir_path

  * Creare un container **su entrambi i nodi**  
Creare un container nginx su entrambi i nodi che associ la directory **/replicated_dir_path** a **/usr/share/nginx/html** : 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### Configurazione SafeKit {#safekit-configuration}

  * Vai alla sezione **di configurazione passo-passo**
  * Creare e configurare un modulo **mirror.safe**
  * Imposta un **indirizzo IP virtuale** che verrà commutato in caso di errore
  * Imposta **/replicated_dir_path** come directory replicata
  * Inserire rispettivamente negli script start_prim e stop_prim: **podman start mynginx** e **podman stop mynginx**  
Nota: potrebbe essere necessario utilizzare "podman start --security-opt label=disable mynginx" con SE Linux.
  * Distribuire e avviare il modulo mirror SafeKit


#### Test {#tests}

  * Testare l’accesso a nginx all’indirizzo **http://vitual-ip:9011/index.html**
  * Replicazione del test:  
Sul nodo in stato PRIM SafeKit, aggiungere altri file html alla directory replicata: 
        
        cp page.html /replicated_dir_path

  * Arrestare il modulo mirror sul nodo in stato SafeKit PRIM
  * Verificare che il container sia stato riavviato sul nodo secondario
  * Testare l’accesso a **http://vitual-ip:9011/index.html** e a** http://vitual-ip:9011/page.html**


## Configurazione passo-passo della soluzione SafeKit/Podman {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-it app="Podman" mod="mirror"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}