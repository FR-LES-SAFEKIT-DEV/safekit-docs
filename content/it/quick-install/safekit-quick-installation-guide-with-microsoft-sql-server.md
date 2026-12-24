---
title: "Installa SafeKit per l’alta disponibilità di SQL Server (sqlserver.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "Guida passo passo: installa il modulo SafeKit sqlserver.safe per la replica in tempo reale e il failover automatico di Microsoft SQL Server su due server."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Microsoft SQL Server, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Microsoft SQL Server, Installazione della soluzione SafeKit/Microsoft SQL Server su Windows (sqlserver.safe), Configurazione passo-passo della soluzione SafeKit/Microsoft SQL Server, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# Installa SafeKit per l’alta disponibilità di SQL Server (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

Questa guida spiega come installare e configurare il modulo SafeKit sqlserver.safe per proteggere Microsoft SQL Server con replica sincrona e failover automatico.

Segui i passaggi seguenti per configurare un cluster Mirror a due server senza storage condiviso.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Installa SafeKit per l’alta disponibilità di SQL Server (sqlserver.safe)](/images/it/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Panoramica della soluzione SafeKit/Microsoft SQL Server {#overview-of-the-safekit--microsoft-sql-server-solution}

Per una panoramica dettagliata della soluzione, consultare **💡 [La soluzione più semplice per l’alta disponibilità Microsoft SQL Server: replica sincrona e failover a 2 nodi](</it/solutions/sql-server-high-availability-synchronous-replication-failover/>)**.

## Installazione della soluzione SafeKit/Microsoft SQL Server su Windows (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### Prerequisiti {#prerequisites}

  * È necessario che Microsoft SQL Server sia installato su 2 nodi (macchine virtuali o server fisici).
  * SafeKit funziona con tutte le versioni di SQL, incluso SQL Express.


  * I [database di sistema SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (come master.mdf e mastlog.ldf) devono trovarsi nelle stesse directory su entrambi i nodi. Le directory verranno configurate come replicate al passaggio 4 nella configurazione dettagliata.
  * SQL deve essere installato anche nella stessa posizione nel file system su entrambi i nodi, perché il [database delle risorse SQL](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) di sola lettura si trova nel binario ed è necessario per il failover. Questo database non deve essere replicato.
  * I database utente SQL (.mdf e .ldf) devono trovarsi nelle stesse directory su entrambi i nodi. Le directory saranno configurate come replicate al passaggio 4 della configurazione dettagliata.



{{%  insert-safekit-installation-package-windows-it app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/Microsoft SQL Server {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-it app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}