---
title: "Alta disponibilità per MariaDB senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Alta disponibilità MariaDB con SafeKit: replica sincrona e failover automatico su 2 nodi, senza terzo nodo Galera, senza MaxScale e senza SAN."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione MariaDB, Come funziona il modulo mysql.safe per MariaDB, Cosa succede durante un failover di MariaDB, Alta disponibilità nativa di MariaDB e SafeKit, Quando SafeKit non è la scelta giusta per MariaDB, FAQ sull’alta disponibilità di MariaDB, Pagine correlate"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# Alta disponibilità per MariaDB senza perdita di dati {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protegge MariaDB con un cluster mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia MariaDB sull’altro server. La soluzione funziona su Windows e Linux.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit per MariaDB: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-mariadb-1024.svg "w:512")

## Cosa protegge SafeKit in un’installazione MariaDB {#what-safekit-protects-mariadb}

MariaDB è installato su entrambi i server, allo stesso modo. SafeKit non replica il software MariaDB. Replica la **directory dei dati di MariaDB**, che contiene:

  * i **database** e i tablespace InnoDB,
  * il **redo log di InnoDB** e i **log binari** (binary log),
  * su Windows, il file di configurazione `my.ini`, che per impostazione predefinita si trova nella cartella dei dati.

La replica è sincrona e a livello di byte. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi una transazione di cui è stato eseguito il commit non va mai persa (RPO = 0).

I client si connettono a MariaDB tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Guida all’installazione rapida: MariaDB (mysql.safe) ></a>

## Come funziona il modulo mysql.safe per MariaDB {#mariadb-safe-module}

MariaDB usa il modulo **mysql.safe**, una configurazione SafeKit pronta all’uso per MySQL e MariaDB. Esiste per Windows e per Linux. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Windows | Linux |
|---|---|---|
| Servizi MariaDB avviati da SafeKit (macro SERVICES) | Inserire il nome del servizio MariaDB, `MariaDB` per impostazione predefinita. | Inserire `mariadb`, il nome del servizio systemd di MariaDB. |
| Avvio al boot | SafeKit imposta questi servizi su **Manuale**. | SafeKit **disattiva** l’avvio al boot di questi servizi. |
| Checker dei processi | Inserire `mariadbd.exe` (MariaDB 10.5 e successivi) o `mysqld.exe`. | Inserire `mariadbd` (MariaDB 10.5 e successivi) o `mysqld`. |
| Indirizzo IP virtuale | I client e le applicazioni si connettono a questo indirizzo, sulla porta 3306 per impostazione predefinita. | Come per Windows. |
| Cartelle replicate | Inserire la cartella dei dati, ad esempio `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` per impostazione predefinita. |

Per riavviare altri servizi insieme a MariaDB, aggiungerli all’elenco SERVICES.

Gli script `start_prim` e `stop_prim` del modulo sono generici: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. Non è necessario scrivere script. Se serve una sequenza specifica di avvio o di arresto, è possibile personalizzare `start_prim` e `stop_prim` dalla console web.

### Proteggere un’applicazione basata su MariaDB {#mariadb-based-application}

Se l’applicazione usa MariaDB, SafeKit può proteggere l’intera applicazione, non solo il database:

  * **Servizi applicativi:** aggiungere i servizi dell’applicazione all’elenco SERVICES, dopo i servizi MariaDB. SafeKit li avvia dopo MariaDB, li arresta prima di MariaDB ed esegue il loro failover insieme al database.
  * **Cartelle applicative:** aggiungere le cartelle dell’applicazione (file, configurazione, documenti) alle cartelle replicate, oltre alle cartelle del database MariaDB. SafeKit le replica in modo sincrono, come il database.
  * **Checker dell’applicazione:** aggiungere un checker dei processi per ogni processo dell’applicazione, come il checker `mariadbd` del modulo. Per un test più approfondito, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una query SQL o una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

Questa è una differenza concreta rispetto alle soluzioni native di MariaDB. La replica di MariaDB, MaxScale e Galera Cluster proteggono solo MariaDB: i server applicativi, i loro servizi e i loro file richiedono un’altra soluzione di alta disponibilità.

## Cosa succede durante un failover di MariaDB {#mariadb-failover-sequence}

  1. **Funzionamento normale:** MariaDB è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nelle cartelle replicate.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un processo MariaDB si guasta, SafeKit riavvia prima MariaDB sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale e avvia i servizi MariaDB.
  4. **Ripristino:** MariaDB si avvia e InnoDB esegue il normale crash recovery a partire dal redo log. Poiché il redo log è stato replicato in modo sincrono, ogni transazione di cui è stato eseguito il commit è presente.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. MariaDB continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio e di ripristino di MariaDB.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di MariaDB e SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
MariaDB replication + MaxScale | Sì, con MariaDB MaxScale | 2 server + MaxScale | Solo il database  
MariaDB Galera Cluster | Sì | 3 server | Solo il database; multi-primario  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

## Quando SafeKit non è la scelta giusta per MariaDB {#mariadb-safekit-limits}

  * **Servono repliche di lettura** per distribuire il carico di lettura: usare la replica di MariaDB. Con SafeKit, il server secondario è una copia standby che MariaDB non apre.
  * **Servono più di due nodi o scritture multi-primario:** usare MariaDB Galera Cluster.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **Il database è molto grande:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Un’alternativa è l’alta disponibilità a livello di VM con il modulo [hyperv.safe](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MariaDB viene installato una sola volta, in una macchina virtuale, e SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Non occorre configurare i servizi, i checker e le cartelle di MariaDB: l’intero server viene protetto così com’è. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di MariaDB](/it/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di MariaDB {#mariadb-ha-faq}

### Perché MariaDB usa il modulo mysql.safe? {#mariadb-mysql-module}

MariaDB è compatibile con MySQL e si gestisce allo stesso modo: un servizio, un processo e una directory dei dati. Nel modulo basta modificare il nome del servizio, il checker e la cartella dei dati.

### Servono un terzo server o MaxScale? {#mariadb-no-third-server}

No. Galera Cluster richiede almeno tre server, e il failover automatico con la replica richiede MaxScale. SafeKit richiede due server e fornisce direttamente l’indirizzo IP virtuale.

### SafeKit può proteggere anche l’applicazione che usa MariaDB? {#mariadb-application-protection}

Sì. Vedere [Proteggere un’applicazione basata su MariaDB](#mariadb-based-application).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: MariaDB (mysql.safe)](/it/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Firebird](/it/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}