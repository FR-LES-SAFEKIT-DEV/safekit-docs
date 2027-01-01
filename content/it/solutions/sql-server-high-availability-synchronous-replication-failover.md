---
title: "Alta disponibilità per SQL Server senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilità SQL Server con SafeKit: replica sincrona e failover automatico su 2 nodi per tutte le edizioni, incluse Express e Standard, senza SAN."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione SQL Server, Come funziona il modulo sqlserver.safe, Cosa succede durante un failover di SQL Server, Alta disponibilità nativa di SQL Server e SafeKit, Quando SafeKit non è la scelta giusta per SQL Server, FAQ sull’alta disponibilità di SQL Server, Pagine correlate"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# Alta disponibilità per SQL Server senza perdita di dati {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protegge Microsoft SQL Server con un cluster mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia SQL Server sull’altro server. La soluzione funziona con tutte le edizioni di SQL Server.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit per Microsoft SQL Server: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-sql-server-6-1024.svg "w:512")

## Cosa protegge SafeKit in un’installazione SQL Server {#what-safekit-protects-sqlserver}

SQL Server è installato su entrambi i server, allo stesso modo. SafeKit non replica il software SQL Server. Replica solo le cartelle che cambiano mentre SQL Server è in esecuzione:

  * i **file di dati** (`.mdf`, `.ndf`) dei database,
  * i **file di log delle transazioni** (`.ldf`),
  * i **database di sistema** (`master`, `msdb`, `model`), in modo che anche gli account di accesso, i job di SQL Server Agent e le impostazioni siano presenti sull’altro server.

La replica è sincrona e a livello di byte. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi una transazione di cui è stato eseguito il commit non va mai persa (RPO = 0).

I client si connettono a SQL Server tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Guida all’installazione rapida: SQL Server (sqlserver.safe) ></a>

## Come funziona il modulo sqlserver.safe {#sqlserver-safe-module}

Il modulo **sqlserver.safe** è una configurazione SafeKit pronta all’uso per Microsoft SQL Server su Windows. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Valore in sqlserver.safe |
|---|---|
| Servizi SQL Server avviati da SafeKit (macro SERVICES) | `MSSQLServer` per impostazione predefinita, per l’istanza predefinita. Per un’istanza denominata, inserire `MSSQL$<instance>`. |
| Avvio al boot | SafeKit imposta questi servizi su **Manuale**. |
| Checker dei processi | Monitora `sqlservr.exe`. Se si arresta, SafeKit riavvia SQL Server. |
| Indirizzo IP virtuale | I client e le applicazioni si connettono a questo indirizzo, ad esempio sulla porta 1433 per l’istanza predefinita. |
| Cartelle replicate | Per impostazione predefinita, le cartelle `DATA` e `Log` di un’istanza predefinita di SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` e `...\MSSQL\Log`). Modificarle in base alla versione, all’istanza e alle cartelle dei database. |

Per riavviare altri servizi insieme a SQL Server, ad esempio SQL Server Agent (`SQLSERVERAGENT`, o `SQLAgent$<instance>` per un’istanza denominata), aggiungerli all’elenco SERVICES.

Gli script `start_prim` e `stop_prim` del modulo sono generici: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. Non è necessario scrivere script. Se serve una sequenza specifica di avvio o di arresto, è possibile personalizzare `start_prim` e `stop_prim` dalla console web.

### Proteggere un’applicazione basata su SQL Server {#sqlserver-based-application}

Se l’applicazione usa SQL Server, SafeKit può proteggere l’intera applicazione, non solo il database:

  * **Servizi applicativi:** aggiungere i servizi dell’applicazione all’elenco SERVICES, dopo i servizi SQL Server. SafeKit li avvia dopo SQL Server, li arresta prima di SQL Server ed esegue il loro failover insieme al database.
  * **Cartelle applicative:** aggiungere le cartelle dell’applicazione (file, configurazione, documenti) alle cartelle replicate, oltre alle cartelle del database SQL Server. SafeKit le replica in modo sincrono, come il database.
  * **Checker dell’applicazione:** aggiungere un checker dei processi per ogni processo dell’applicazione, come il checker `sqlservr.exe` del modulo. Per un test più approfondito, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una query SQL o una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

Questa è una differenza concreta rispetto alle soluzioni native di SQL Server. I gruppi di disponibilità Always On e le istanze del cluster di failover proteggono solo SQL Server: i server applicativi, i loro servizi e i loro file richiedono un’altra soluzione di alta disponibilità.

## Cosa succede durante un failover di SQL Server {#sqlserver-failover-sequence}

  1. **Funzionamento normale:** SQL Server è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nelle cartelle replicate.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un processo SQL Server si guasta, SafeKit riavvia prima SQL Server sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale e avvia i servizi SQL Server.
  4. **Ripristino:** SQL Server si avvia ed esegue il normale crash recovery a partire dai log delle transazioni. Poiché i log sono stati replicati in modo sincrono, ogni transazione di cui è stato eseguito il commit è presente.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. SQL Server continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio e di ripristino di SQL Server.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di SQL Server e SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
SQL Server Always On availability groups | Sì | 2 server + witness di quorum | Enterprise Edition (gruppi di disponibilità di base in Standard Edition: un database per gruppo)  
SQL Server Always On failover cluster instances | Sì | 2 server + witness di quorum | Storage condiviso  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

Per saperne di più: [SafeKit, un’alternativa ad Always On per SQL Server Express e Standard](</it/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Quando SafeKit non è la scelta giusta per SQL Server {#sqlserver-safekit-limits}

  * **Serve una replica secondaria leggibile** per report o backup: usare i gruppi di disponibilità Always On (Enterprise Edition).
  * **Servono più di due nodi:** usare i gruppi di disponibilità Always On o un’istanza del cluster di failover.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **Il database è molto grande:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Verificare le condizioni di licenza di Microsoft per il server secondario. Un’alternativa è l’alta disponibilità a livello di VM con il modulo [hyperv.safe](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/): SQL Server viene installato una sola volta, in una macchina virtuale, e SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di SQL Server](/it/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di SQL Server {#sqlserver-ha-faq}

### SafeKit funziona con SQL Server Express e Standard? {#sqlserver-express-standard}

Sì. SafeKit replica i file dei database, quindi funziona con tutte le edizioni di SQL Server, inclusa Express. I gruppi di disponibilità Always On con più database e repliche secondarie leggibili richiedono la Enterprise Edition. Vedere anche [SafeKit, un’alternativa ad Always On per SQL Server Express e Standard](/it/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### È possibile proteggere un’istanza denominata o più istanze? {#sqlserver-named-instances}

Sì. Inserire il servizio di ogni istanza (`MSSQL$<instance>`) nell’elenco SERVICES e aggiungere le cartelle di ogni istanza alle cartelle replicate.

### I job di SQL Server Agent e gli account di accesso vengono trasferiti con il failover? {#sqlserver-agent-logins}

Sì, se i database di sistema si trovano nelle cartelle replicate. Aggiungere il servizio SQL Server Agent all’elenco SERVICES in modo che i job vengano eseguiti sul nuovo server primario.

### Servono Active Directory o un cluster di failover Windows? {#sqlserver-no-ad}

No. SafeKit non usa Windows Server Failover Clustering e non richiede un dominio, un witness di quorum né storage condiviso.

### SafeKit può proteggere SQL Server su Linux? {#sqlserver-linux}

Sì. Il modulo sqlserver.safe è per Windows. Su Linux, partire dal modulo generico **mirror.safe**: inserire il servizio `mssql-server` nell’elenco SERVICES, aggiungere un checker sul processo `sqlservr` e replicare la cartella `/var/opt/mssql`, che contiene i database e i relativi log.

### SafeKit può proteggere anche l’applicazione che usa SQL Server? {#sqlserver-application-protection}

Sì. Vedere [Proteggere un’applicazione basata su SQL Server](#sqlserver-based-application).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: SQL Server (sqlserver.safe)](/it/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MariaDB](/it/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilità per Firebird](/it/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

Microsoft e SQL Server sono marchi del gruppo di società Microsoft.

{{%  insert-safekit-4-buttons-it  %}}