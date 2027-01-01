---
title: "Alta disponibilità per PostgreSQL senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilità PostgreSQL con SafeKit: replica sincrona e failover automatico su 2 nodi del database e della sua applicazione, senza Patroni, etcd né SAN."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione PostgreSQL, Come funziona il modulo postgresql.safe, Cosa succede durante un failover di PostgreSQL, Alta disponibilità nativa di PostgreSQL e SafeKit, Quando SafeKit non è la scelta giusta per PostgreSQL, FAQ sull’alta disponibilità di PostgreSQL, Pagine correlate"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# Alta disponibilità per PostgreSQL senza perdita di dati {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protegge PostgreSQL con un cluster mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia PostgreSQL sull’altro server. La soluzione funziona su Windows e Linux.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit per PostgreSQL: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-postgresql-1024.svg "w:512")

## Cosa protegge SafeKit in un’installazione PostgreSQL {#safekit-mirror-ha-cluster}

PostgreSQL è installato su entrambi i server, allo stesso modo. SafeKit non replica il software PostgreSQL. Replica la **directory dei dati** del cluster di database (`PGDATA`), che contiene:

  * i **database**,
  * il **write-ahead log** (WAL, `pg_wal`),
  * i file di configurazione memorizzati nella directory dei dati (`postgresql.conf`, `pg_hba.conf`).

Se si usano tablespace al di fuori della directory dei dati, aggiungere le relative cartelle alle cartelle replicate.

La replica è sincrona e a livello di byte. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi una transazione di cui è stato eseguito il commit non va mai persa (RPO = 0).

I client si connettono a PostgreSQL tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Guida all’installazione rapida: PostgreSQL (postgresql.safe) ></a>

## Come funziona il modulo postgresql.safe {#postgresql-safe-module}

Il modulo **postgresql.safe** è una configurazione SafeKit pronta all’uso per PostgreSQL. Esiste per Windows e per Linux. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Windows | Linux |
|---|---|---|
| Servizi PostgreSQL avviati da SafeKit (macro SERVICES) | `postgresql-9.5` per impostazione predefinita. Inserire il nome del servizio, ad esempio `postgresql-x64-16`. | `postgresql` per impostazione predefinita. Inserire il nome del servizio systemd se è diverso. |
| Avvio al boot | SafeKit imposta questi servizi su **Manuale**. | SafeKit **disattiva** l’avvio al boot di questi servizi. |
| Checker dei processi | Monitora `pg_ctl.exe`. | Monitora lo stato del servizio systemd `postgresql`. |
| Indirizzo IP virtuale | I client e le applicazioni si connettono a questo indirizzo, sulla porta 5432 per impostazione predefinita. | Come per Windows. |
| Cartelle replicate | La directory dei dati, impostata nella macro POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` per impostazione predefinita; modificarla in base alla versione). `pg_stat_tmp` e `postmaster.pid` non vengono replicati. | `/var/lib/pgsql/data` per impostazione predefinita (famiglia Red Hat). `pg_stat_tmp` non viene replicato. Su Debian e Ubuntu, inserire `/var/lib/postgresql/<version>/main` e aggiungere `/etc/postgresql/<version>/main`, che contiene la configurazione. |
| Arresto forzato | Se il servizio non si arresta, `stop_prim` elimina il file `postmaster.pid` e arresta i processi `postgres` rimanenti. | Arresto standard del servizio. |

Per riavviare altri servizi insieme a PostgreSQL, ad esempio pgBouncer, aggiungerli all’elenco SERVICES.

Gli script `start_prim` e `stop_prim` del modulo sono generici: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. Non è necessario scrivere script. Se serve una sequenza specifica di avvio o di arresto, è possibile personalizzare `start_prim` e `stop_prim` dalla console web.

### Proteggere un’applicazione basata su PostgreSQL {#postgresql-based-application}

Se l’applicazione usa PostgreSQL, SafeKit può proteggere l’intera applicazione, non solo il database:

  * **Servizi applicativi:** aggiungere i servizi dell’applicazione all’elenco SERVICES, dopo i servizi PostgreSQL. SafeKit li avvia dopo PostgreSQL, li arresta prima di PostgreSQL ed esegue il loro failover insieme al database.
  * **Cartelle applicative:** aggiungere le cartelle dell’applicazione (file, configurazione, documenti) alle cartelle replicate, oltre alle cartelle del database PostgreSQL. SafeKit le replica in modo sincrono, come il database.
  * **Checker dell’applicazione:** aggiungere un checker dei processi per ogni processo dell’applicazione, come il checker `pg_ctl.exe` (Windows) o del servizio `postgresql` (Linux) del modulo. Per un test più approfondito, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una query SQL o una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

Questa è una differenza concreta rispetto alle soluzioni native di PostgreSQL. La streaming replication e Patroni proteggono solo PostgreSQL: i server applicativi, i loro servizi e i loro file richiedono un’altra soluzione di alta disponibilità.

## Cosa succede durante un failover di PostgreSQL {#safekit-mirror-cluster}

  1. **Funzionamento normale:** PostgreSQL è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nelle cartelle replicate.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un processo PostgreSQL si guasta, SafeKit riavvia prima PostgreSQL sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale e avvia i servizi PostgreSQL.
  4. **Ripristino:** PostgreSQL si avvia e riesegue il write-ahead log, come dopo un’interruzione di corrente. Poiché il WAL è stato replicato in modo sincrono, ogni transazione di cui è stato eseguito il commit è presente.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. PostgreSQL continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio e di ripristino di PostgreSQL.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di PostgreSQL e SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
PostgreSQL streaming replication | No: manuale o con uno strumento esterno | 2 server | Solo il database  
Patroni | Sì | 2 server di database + cluster etcd a 3 nodi | Solo il database; diversi componenti (Patroni, etcd, proxy)  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

## Quando SafeKit non è la scelta giusta per PostgreSQL {#safekit-ha-limitations}

  * **Serve uno standby leggibile** (hot standby) per i report: usare la streaming replication di PostgreSQL. Con SafeKit, il server secondario è una copia standby che PostgreSQL non apre.
  * **Servono più di due nodi:** usare la streaming replication con Patroni.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **Il database è molto grande:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Un’alternativa è l’alta disponibilità a livello di VM con il modulo [hyperv.safe](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): PostgreSQL viene installato una sola volta, in una macchina virtuale, e SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Non occorre configurare i servizi, i checker e le cartelle di PostgreSQL: l’intero server viene protetto così com’è. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di PostgreSQL](/it/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di PostgreSQL {#postgresql-ha-faq}

### Quali versioni di PostgreSQL supporta SafeKit? {#postgresql-versions}

SafeKit non dipende dalla versione di PostgreSQL. Avvia il servizio PostgreSQL e replica la sua directory dei dati. Basta inserire il nome del servizio e la directory dei dati della propria versione.

### Servono Patroni, etcd o un proxy? {#postgresql-no-patroni}

No. SafeKit fornisce il failover, la replica e l’indirizzo IP virtuale con due server. Non c’è alcun cluster etcd, alcun terzo nodo né alcun proxy di connessione da installare.

### È possibile proteggere più cluster PostgreSQL sugli stessi server? {#postgresql-several-clusters}

Sì. Elencare il servizio di ogni cluster nell’elenco SERVICES e aggiungere la directory dei dati di ogni cluster alle cartelle replicate.

### SafeKit può proteggere anche l’applicazione che usa PostgreSQL? {#postgresql-application-protection}

Sì. Vedere [Proteggere un’applicazione basata su PostgreSQL](#postgresql-based-application).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: PostgreSQL (postgresql.safe)](/it/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MariaDB](/it/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilità per Firebird](/it/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}