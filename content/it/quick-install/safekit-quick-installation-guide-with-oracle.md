---
title: "Installa SafeKit per l’alta disponibilità di Oracle (oracle.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "Guida passo passo: installa il modulo SafeKit oracle.safe per la replica in tempo reale e il failover automatico dei database Oracle su Windows o Linux."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Oracle, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Oracle, Installazione della soluzione SafeKit/Oracle su Windows e Linux (oracle.safe), Configurazione passo-passo della soluzione SafeKit/Oracle, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso"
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

# Installa SafeKit per l’alta disponibilità di Oracle (oracle.safe) {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

Questa guida spiega come installare e configurare il modulo SafeKit oracle.safe per proteggere Oracle con replica sincrona e failover automatico.

Segui i passaggi seguenti per configurare un cluster Mirror a due server senza storage condiviso.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Oracle (oracle.safe)](/images/it/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Oracle" mod="oracle"  %}}
 

## Panoramica della soluzione SafeKit/Oracle {#overview-of-the-safekit--oracle-solution}

La soluzione è descritta qui: **💡 [La più semplice alta disponibilità Oracle: replica sincrona e failover a 2 nodi](</it/solutions/oracle-high-availability-synchronous-replication-failover/>)**.

## Installazione della soluzione SafeKit/Oracle su Windows e Linux (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### Prerequisiti {#prerequisites}

  * È necessario che Oracle sia installato su 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-windows-it app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-it app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-it app="Oracle" mod="oracle"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/Oracle {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-it app="Oracle" mod="oracle"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}