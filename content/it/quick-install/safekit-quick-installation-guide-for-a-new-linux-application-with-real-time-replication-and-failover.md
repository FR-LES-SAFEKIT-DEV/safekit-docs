---
title: "Installa SafeKit per l’alta disponibilità di Linux (mirror.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/"
description: "Guida passo passo: installa il modulo SafeKit mirror.safe su Linux per la replica in tempo reale e il failover automatico della tua applicazione su due server."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Linux, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Linux, Installazione della soluzione SafeKit/Linux (mirror.safe), Configurazione passo-passo della soluzione SafeKit/Linux, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-mirrorsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilità Linux con SafeKit: due server eseguono applicazioni da riga di comando con replica in tempo reale e utenti connessi tramite un IP virtuale"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# Installa SafeKit per l’alta disponibilità di Linux (mirror.safe) {#install-safekit-for-linux-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit mirror.safe su Linux per la replica in tempo reale e il failover automatico della tua applicazione su due server.

</div>

![Alta disponibilità Linux con SafeKit: due server eseguono applicazioni da riga di comando con replica in tempo reale e utenti connessi tramite un IP virtuale](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Linux (mirror.safe)](/images/it/safekit-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Linux" mod="mirror"  %}}
 

## Panoramica della soluzione SafeKit/Linux {#overview-of-the-safekit--linux-solution}

La soluzione è descritta qui: **💡 [La più semplice alta disponibilità Linux: replica sincrona a 2 nodi e failover](</it/solutions/linux-high-availability-software-synchronous-replication-failover/>).  
**

## Installazione della soluzione SafeKit/Linux (mirror.safe) {#installation-of-the-safekit--linux-solution-mirrorsafe}

### Prerequisiti {#prerequisites}

  * L’applicazione che si desidera riavviare in SafeKit deve essere installata su 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-linux-it app="" mod="mirror"  %}}
 

Nota: il modulo generico **mirror.safe** che si sta per configurare è fornito all’interno del pacchetto.

## Configurazione passo-passo della soluzione SafeKit/Linux {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-configuration-it app="Linux" mod="mirror"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-it  %}}