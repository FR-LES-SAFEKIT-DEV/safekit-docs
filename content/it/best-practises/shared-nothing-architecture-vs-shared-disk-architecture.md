---
title: "Architettura shared-nothing vs. a disco condiviso"
canonical: "https://safekit.eviden.com/it/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Cluster shared-nothing o a disco condiviso: SafeKit a confronto con il clustering di failover Windows, Pacemaker, Veritas InfoScale e NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "it"
topics: "Architettura shared-nothing vs. architettura a disco condiviso per cluster ad alta disponibilità, Architettura shared-nothing vs. architettura a disco condiviso: pro e contro, FAQ: cluster shared-nothing o cluster a disco condiviso"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 41 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Architettura senza risorse condivise con dischi locali replicati rispetto a un’architettura a disco condiviso con un solo array di dischi"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit può sostituire un cluster di failover a disco condiviso come Windows Server Failover Clustering o Pacemaker?", "answer": "**Sì, per un’applicazione che funziona su due server e i cui dati possono essere replicati.** Windows Server Failover Clustering, Pacemaker e Veritas InfoScale si basano di solito su un array di dischi condiviso (SAN), o su un prodotto di replica del disco separato, per i dati dell’applicazione. SafeKit replica in tempo reale le directory dell’applicazione tra i dischi locali di due server standard e integra in un unico prodotto il failover, l’indirizzo IP virtuale e il monitoraggio dell’applicazione, senza SAN e senza disco di quorum. Un cluster a disco condiviso resta pertinente quando una SAN è già presente e un team IT gestisce database molto grandi."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Architettura shared-nothing vs. a disco condiviso {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Architettura shared-nothing o a disco condiviso per l’alta disponibilità: come SafeKit replica i dati tra server per evitare i costi SAN e semplificare il failover.

</div>

![Architettura senza risorse condivise con dischi locali replicati rispetto a un’architettura a disco condiviso con un solo array di dischi](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![Architettura SafeKit shared-nothing con storage locale replicato rispetto a un cluster a disco condiviso](/images/it/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Architettura shared-nothing vs. architettura a disco condiviso per cluster ad alta disponibilità {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Panoramica {#overview}

Questo articolo confronta due architetture per cluster ad alta disponibilità: l’architettura shared-nothing e l’architettura a disco condiviso. Spiega i loro pro e contro e tratta i vincoli hardware, l’impatto sull’organizzazione dei dati dell’applicazione, il tempo di ripristino e la semplicità di implementazione.


Le tabelle di confronto riportate di seguito illustrano in dettaglio le differenze tra l’architettura a disco condiviso e SafeKit. Questo prodotto di clustering software implementa un’architettura shared-nothing.

### Che cos’è un’architettura a disco condiviso? {#what-is-a-shared-disk-architecture}

Un’architettura a disco condiviso si basa su due server che condividono un disco. In caso di errore hardware o software, l’applicazione si riavvia automaticamente sull’altro server. Il clustering di failover Microsoft è un esempio di architettura a disco condiviso. Per i dettagli, vedere [Requisiti hardware per il clustering di failover](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

Altri cluster di failover a disco condiviso diffusi sono i cluster Pacemaker come Red Hat Enterprise Linux High Availability e SUSE Linux Enterprise High Availability, Veritas InfoScale, NEC EXPRESSCLUSTER X e VMware vSphere HA con datastore condivisi. Produttori di server come Dell documentano inoltre configurazioni cluster PowerEdge che combinano i loro server e i loro array di storage condiviso con il clustering di failover Microsoft. Per l’alta disponibilità di intere macchine virtuali, vedere [HA delle VM vs. HA delle applicazioni](</it/best-practises/vm-ha-vs-application-ha/>).

La maggior parte di questi prodotti offre anche un’opzione di replica del disco che evita lo storage condiviso:

Prodotto | Configurazione a disco condiviso | Opzione di replica del disco
---|---|---
Windows Server Failover Clustering | SAN o Cluster Shared Volumes | Storage Replica, Storage Spaces Direct o SIOS DataKeeper Cluster Edition
Pacemaker | Volumi LVM condivisi o GFS2 | DRBD
Veritas InfoScale | Gruppi di dischi condivisi | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Risorse disco su un disco condiviso | Risorse disco mirror, o risorse disco ibride che replicano un disco condiviso su un altro sito

Queste opzioni replicano i dati a livello di blocco. Le differenze con la replica di file a livello di byte di SafeKit sono illustrate in [Replica di file a livello di byte vs. replica del disco a livello di blocco](</it/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

Questa architettura presenta di solito vincoli hardware: storage condiviso esterno specifico, schede specifiche all’interno dei server e switch specifici tra i server e lo storage condiviso.

Un’architettura a disco condiviso ha un forte impatto sull’organizzazione dei dati dell’applicazione. Tutti i dati dell’applicazione devono essere localizzati sul disco condiviso, in modo che l’applicazione possa essere riavviata dopo un failover.

Inoltre, in caso di failover, una procedura di ripristino del file system viene di solito eseguita sul disco condiviso. Ciò aumenta l’obiettivo di tempo di ripristino (RTO).

Infine, la soluzione non è facile da configurare. Sono necessarie competenze hardware per configurare l’hardware specifico. Sono inoltre necessarie competenze applicative per posizionare i dati dell’applicazione sul disco condiviso.

### Che cos’è un’architettura shared-nothing? {#what-is-a-shared-nothing-architecture-}

Un’architettura shared-nothing si basa su due server che replicano i dati in tempo reale. In caso di guasto hardware o software, l’applicazione si riavvia automaticamente sull’altro server. SafeKit è un esempio di architettura shared-nothing.

Esistono due tipi di replica dei dati: replica di file a livello di byte e replica di dischi a livello di blocco. Per maggiori dettagli, vedere [Replica di file a livello di byte vs. replica di dischi a livello di blocco](</it/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). Questo articolo considera la replica di file a livello di byte, perché presenta molti vantaggi rispetto alla replica di dischi a livello di blocco.

L’architettura shared-nothing non presenta vincoli hardware. I server possono essere fisici o virtuali, con qualsiasi tipo di organizzazione del disco. La replica dei file in tempo reale avviene sulla rete standard tra i server. [La replica sincrona](</it/best-practises/synchronous-replication-vs-asynchronous-replication/>) garantisce l’assenza di perdita di dati.

Questa architettura non ha alcun impatto sull’organizzazione dei dati dell’applicazione. Ad esempio, la replica dei file in tempo reale funziona anche se i dati dell’applicazione si trovano sul disco di sistema.

In caso di failover, l’obiettivo del tempo di ripristino (RTO) è ridotto al tempo di riavvio dell’applicazione. L’applicazione si riavvia sui file replicati del server secondario.

Infine, la soluzione è molto semplice da configurare. È sufficiente configurare i percorsi delle directory da replicare.

## Architettura shared-nothing vs. architettura a disco condiviso: pro e contro {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-it  %}}

## FAQ: cluster shared-nothing o cluster a disco condiviso {#faq-shared-nothing-vs-shared-disk-cluster}

### SafeKit può sostituire un cluster di failover a disco condiviso come Windows Server Failover Clustering o Pacemaker? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Sì, per un’applicazione che funziona su due server e i cui dati possono essere replicati.** Windows Server Failover Clustering, Pacemaker e Veritas InfoScale si basano di solito su un array di dischi condiviso (SAN), o su un prodotto di replica del disco separato, per i dati dell’applicazione. SafeKit replica in tempo reale le directory dell’applicazione tra i dischi locali di due server standard e integra in un unico prodotto il failover, l’indirizzo IP virtuale e il monitoraggio dell’applicazione, senza SAN e senza disco di quorum. Un cluster a disco condiviso resta pertinente quando una SAN è già presente e un team IT gestisce database molto grandi.

Microsoft e Windows Server sono marchi di Microsoft Corporation. Red Hat è un marchio di Red Hat, Inc. SUSE è un marchio di SUSE LLC. Veritas e InfoScale sono marchi dei rispettivi proprietari. VMware e vSphere sono marchi di Broadcom Inc. DRBD è un marchio di LINBIT. EXPRESSCLUSTER è un marchio di NEC Corporation. Dell e PowerEdge sono marchi di Dell Inc. SIOS DataKeeper è un marchio di SIOS Technology Corp.


{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}