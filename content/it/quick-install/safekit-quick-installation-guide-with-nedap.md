---
title: "Installa SafeKit per l’alta disponibilità di Nedap AEOS (nedap.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-nedap/"
description: "Guida passo passo: installa il modulo SafeKit nedap.safe per la replica in tempo reale e il failover automatico del controllo accessi Nedap AEOS su Windows."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Nedap, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Nedap, Installazione della soluzione SafeKit/Nedap su Windows (nedap.safe), Configurazione passo-passo della soluzione SafeKit/Nedap, Dimostrazione della soluzione mirror SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nedap-solution, installation-of-the-safekit--nedap-solution-on-windows-nedapsafe, step-by-step-configuration-of-the-safekit--nedap-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-eacs.jpg"
display_image: "/images/en/safekit-high-availability-solutions-eacs.webp"
image_alt: "Controllo degli accessi elettronico protetto da SafeKit: lettore di badge e tornello connessi a due server ridondanti con replica in tempo reale"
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

# Installa SafeKit per l’alta disponibilità di Nedap AEOS (nedap.safe) {#install-safekit-for-nedap-aeos-high-availability-nedapsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit nedap.safe per la replica in tempo reale e il failover automatico del controllo accessi Nedap AEOS su Windows.

Consulta le informazioni seguenti per maggiori dettagli.

</div>

![Controllo degli accessi elettronico protetto da SafeKit: lettore di badge e tornello connessi a due server ridondanti con replica in tempo reale](/images/en/safekit-high-availability-solutions-eacs.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Nedap AEOS (nedap.safe)](/images/it/safekit-nedap-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Nedap" mod="nedap"  %}}
 

**📘 [Configurazione di Nedap AOES con SafeKit (PDF)](</downloads/docs/NEDAP_AEOS_CLUSTER_SAFEKIT.pdf>)** : tutti i dettagli sono contenuti in questo documento.

## Panoramica della soluzione SafeKit/Nedap {#overview-of-the-safekit--nedap-solution}

La soluzione è descritta qui: **💡 [La più semplice alta disponibilità Nedap: replica sincrona a 2 nodi e failover](</it/solutions/nedap-high-availability-synchronous-replication-failover/>)**.

## Installazione della soluzione SafeKit/Nedap su Windows (nedap.safe) {#installation-of-the-safekit--nedap-solution-on-windows-nedapsafe}

### Prerequisiti {#prerequisites}

  * È necessario Nedap AEOS e SQL siano installati su 2 nodi (macchine virtuali o server fisici).
  * Con SQL Server sullo stesso nodo di Nedap AEOS, configurare la connessione di Nedap AEOS a SQL con l’indirizzo IP virtuale e non con l’indirizzo IP fisico del server. Altrimenti il failover non funzionerà. SQL Server può essere esterno, vedere la nota seguente.


ℹ️ Nota: SQL Server può essere esterno. In questo caso, al passaggio 4 durante la configurazione guidata:

  * rimuovere la replica delle cartelle dei dati e dei log di SQL,
  * rimuovere il controllore di processo su sqlservr.exe,
  * Rimuovere MSSQLServer dalla macro SERVICES.


È possibile implementare la ridondanza del SQL Server esterno con 💡 [SafeKit e il modulo sqlserver.safe](</it/solutions/sql-server-high-availability-synchronous-replication-failover/>). In questo caso, configurare la connessione di Nedap AEOS a SQL con l’indirizzo IP virtuale del modulo sqlserver.safe.


{{%  insert-safekit-installation-package-windows-it app="Nedap AEOS and SQL" mod="nedap"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/Nedap {#step-by-step-configuration-of-the-safekit--nedap-solution}


{{%  insert-safekit-82-configuration-it app="Nedap AEOS and SQL" mod="nedap"  %}}
 

## Dimostrazione della soluzione mirror SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}