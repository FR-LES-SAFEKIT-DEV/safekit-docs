---
title: "Tecniche di replica dei dati per l’HA"
canonical: "https://safekit.eviden.com/it/best-practises/data-replication-techniques/"
description: "Replica a livello di database, disco o file: SQL Server Always On, Oracle Data Guard, PostgreSQL e MySQL a confronto con la replica dei file SafeKit."
category: "best-practises"
lang: "it"
topics: "Tecniche di replica dei dati a livello di database a livello di disco o a livello di file?, Tabelle comparative tra le tecniche di replica dei dati, FAQ: replica del database o replica dei file"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 41 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "Tecniche di replica dei dati per l’alta disponibilità a livello di database, file e disco"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Come si confronta SafeKit con SQL Server Always On, Oracle Data Guard o la replica di PostgreSQL o MySQL?", "answer": "**SafeKit replica l’intera applicazione, non solo il database, su due server e con le edizioni standard dei database.** I gruppi di disponibilità SQL Server Always On, Oracle Data Guard, la replica in streaming di PostgreSQL e MySQL InnoDB Cluster replicano il log delle transazioni di un unico motore di database. Il loro failover automatico richiede in genere componenti aggiuntivi: Windows Server Failover Clustering per SQL Server, la Enterprise Edition e un observer su un terzo computer per Oracle Data Guard, uno strumento esterno come Patroni per PostgreSQL e almeno tre istanze per MySQL InnoDB Cluster. SafeKit replica i file del database insieme ai file di configurazione e agli altri dati dell’applicazione, in modo sincrono e in tempo reale. Riavvia il database e i servizi dell’applicazione sull’altro server e risincronizza automaticamente il server guasto quando torna disponibile. La replica nativa del database resta la scelta migliore quando servono repliche leggibili o più di due copie del database."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Tecniche di replica dei dati per l’HA {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

Tecniche di replica dei dati a confronto a livello di database, disco e file, e come SafeKit offre replica sincrona e failover senza storage condiviso.

</div>

![Tecniche di replica dei dati per l’alta disponibilità a livello di database, file e disco](/images/en/safekit-data-replication-techniques.webp)

</div>

![Replica dei dati a livello di database, disco e file con SafeKit](/images/it/data-replication-techniques.svg "w:728")

## Tecniche di replica dei dati a livello di database, a livello di disco o a livello di file? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### Panoramica {#overview}

Questo articolo confronta i pro e i contro delle tecniche di replica dei dati a livello di database, a livello di disco e a livello di file in cluster ad alta disponibilità. Vengono esaminati tre criteri: failover, failback e semplicità di implementazione.


Le tabelle di confronto riportate di seguito illustrano in dettaglio le tecniche di replica dei dati implementate da SafeKit, un prodotto software ad alta disponibilità.

### Qual è la tecnica di replica dei dati a livello di database? {#what-is-the-data-replication-technique-at-database-level}

Il sistema di gestione di database replica i suoi file di log tra due server. Un esempio è il [log delle transazioni SQL Server](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>).

Le funzionalità di replica dei database più utilizzate sono i gruppi di disponibilità Microsoft SQL Server Always On, Oracle Data Guard, la replica in streaming di PostgreSQL e MySQL InnoDB Cluster. Replicano il log delle transazioni su uno o più server di standby e il loro failover automatico richiede in genere componenti aggiuntivi:

| Replica del database | Modalità sincrona | Failover automatico | Requisiti principali |
|---|---|---|---|
| Gruppi di disponibilità SQL Server Always On | Sì (commit sincrono) | Sì | Windows Server Failover Clustering (Pacemaker su Linux). Con l’edizione Standard, i gruppi di disponibilità di base sono limitati a 2 repliche e 1 database per gruppo |
| Oracle Data Guard | Sì (Maximum Availability o Maximum Protection) | Sì, con il fast-start failover | Enterprise Edition. Observer su un terzo computer. Flashback Database per reintegrare automaticamente il precedente server primario |
| Replica in streaming di PostgreSQL | Sì, se sono configurati server di standby sincroni | Non integrato | Strumento esterno come Patroni (con un cluster etcd), repmgr o pg_auto_failover |
| MySQL InnoDB Cluster (Group Replication) | Sì (consenso tra i membri) | Sì | Almeno 3 istanze MySQL per tollerare un guasto. MySQL Router per reindirizzare i client |

Il failover automatico richiede la replica sincrona. In caso contrario, i dati delle ultime transazioni confermate vengono persi sul server secondario dopo un failover.

Questa tecnica replica un database, ma non gli altri dati di un’applicazione. Tuttavia, il failover di molte applicazioni richiede anche la replica di altri dati, come i file di configurazione.

Quando un server si arresta in modo anomalo e perde alcuni file di database, il failback non è automatico. Un DBA esperto deve ripristinare il database sul server guasto. Quando i file del database sono intatti, alcuni prodotti possono reintegrare automaticamente il precedente server primario, ad esempio Oracle Data Guard con Flashback Database.

### Qual è la tecnica di replica dei dati a livello di disco? {#what-is-the-data-replication-technique-at-disk-level}

Le modifiche all’interno di un disco vengono replicate tra due server. Un esempio è il [software open source DRBD](<https://linbit.com/drbd/>).

Per evitare la perdita di dati in caso di failover automatico, la replica tra i dischi deve essere sincrona.

Questa tecnica può replicare database e altri file, ma ha un forte impatto sull’organizzazione dei dati dell’applicazione. Tutti i dati devono essere archiviati sul disco replicato. Ciò potrebbe essere impossibile se alcuni dati da replicare si trovano sul disco di sistema, perché ogni server deve conservare il proprio disco di sistema.

Per configurare un disco replicato con un file system sono necessarie competenze specifiche. Sono inoltre necessarie competenze per spostare i dati dell’applicazione sul disco replicato.

### Qual è la tecnica di replica dei dati a livello di file? {#what-is-the-data-replication-technique-at-file-level}

Le modifiche apportate ai file vengono replicate tra i due server. Un esempio è il [software di alta disponibilità SafeKit](</it/>).

Per evitare qualsiasi perdita di dati in caso di failover automatico, è necessaria [la replica sincrona in tempo reale](</it/best-practises/synchronous-replication-vs-asynchronous-replication/>).

Questa tecnica può replicare database e altri file. Non ha alcun impatto sull’organizzazione dei dati di un’applicazione. Ad esempio, la replica di file in tempo reale funziona anche se i dati dell’applicazione si trovano sul disco di sistema.

La soluzione è molto semplice da configurare. È sufficiente configurare i percorsi delle directory da replicare.

## Tabelle comparative tra le tecniche di replica dei dati {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-it  %}}

## FAQ: replica del database o replica dei file {#faq-database-replication-vs-file-replication}

### Come si confronta SafeKit con SQL Server Always On, Oracle Data Guard o la replica di PostgreSQL o MySQL? {#how-does-safekit-compare-with-database-replication}

**SafeKit replica l’intera applicazione, non solo il database, su due server e con le edizioni standard dei database.** I gruppi di disponibilità SQL Server Always On, Oracle Data Guard, la replica in streaming di PostgreSQL e MySQL InnoDB Cluster replicano il log delle transazioni di un unico motore di database. Il loro failover automatico richiede in genere componenti aggiuntivi: Windows Server Failover Clustering per SQL Server, la Enterprise Edition e un observer su un terzo computer per Oracle Data Guard, uno strumento esterno come Patroni per PostgreSQL e almeno tre istanze per MySQL InnoDB Cluster. SafeKit replica i file del database insieme ai file di configurazione e agli altri dati dell’applicazione, in modo sincrono e in tempo reale. Riavvia il database e i servizi dell’applicazione sull’altro server e risincronizza automaticamente il server guasto quando torna disponibile. La replica nativa del database resta la scelta migliore quando servono repliche leggibili o più di due copie del database.

Microsoft, SQL Server e Windows Server sono marchi di Microsoft Corporation. Oracle e MySQL sono marchi registrati di Oracle e/o delle sue affiliate. PostgreSQL è un marchio registrato della PostgreSQL Community Association of Canada. DRBD è un marchio registrato di LINBIT.

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}