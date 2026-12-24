---
title: "Installa SafeKit per l’alta disponibilità di PostgreSQL (postgresql.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "Guida passo passo: installa il modulo SafeKit postgresql.safe per la replica in tempo reale e il failover automatico di PostgreSQL su Windows o Linux."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per PostgreSQL, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/PostgreSQL, Installazione della soluzione SafeKit/PostgreSQL su Windows e Linux (postgresql.safe), Configurazione passo-passo della soluzione SafeKit/PostgreSQL, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installa SafeKit per l’alta disponibilità di PostgreSQL (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

Questa guida spiega come installare e configurare il modulo SafeKit postgresql.safe per proteggere PostgreSQL con replica sincrona e failover automatico.

Segui i passaggi seguenti per configurare un cluster Mirror a due server senza storage condiviso.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installa SafeKit per l’alta disponibilità di PostgreSQL (postgresql.safe)](/images/it/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="PostgreSQL" mod="postgresql.safe"  %}}
 

## Panoramica della soluzione SafeKit/PostgreSQL {#overview-of-the-safekit--postgresql-solution}

La soluzione è descritta qui: **💡 [L’alta disponibilità PostgreSQL più semplice: replica sincrona a 2 nodi e failover](</it/solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## Installazione della soluzione SafeKit/PostgreSQL su Windows e Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### Prerequisiti {#prerequisites}

  * È necessario che PostgreSQL sia installato su 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-windows-it app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-it app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-it app="PostgreSQL" mod="postgresql"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/PostgreSQL {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-it app="PostgreSQL" mod="postgresql"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}