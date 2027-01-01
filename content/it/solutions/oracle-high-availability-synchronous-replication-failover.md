---
title: "Alta disponibilità per Oracle senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilità Oracle con SafeKit: replica sincrona e failover automatico su 2 nodi per qualsiasi edizione, inclusa SE2, senza RAC, Data Guard né SAN."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione Oracle, Come funziona il modulo oracle.safe, Cosa succede durante un failover di Oracle, Alta disponibilità nativa di Oracle e SafeKit, Quando SafeKit non è la scelta giusta per Oracle, FAQ sull’alta disponibilità di Oracle, Pagine correlate"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Alta disponibilità per Oracle senza perdita di dati {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protegge Oracle con un cluster mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia Oracle sull’altro server. La soluzione funziona su Windows e Linux.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit per Oracle: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-oracle-1024.svg "w:512")

## Cosa protegge SafeKit in un’installazione Oracle {#what-safekit-protects-oracle}

Oracle è installato su entrambi i server, allo stesso modo. SafeKit non replica il software Oracle. Replica solo le cartelle che cambiano mentre il database è in esecuzione:

  * i **datafile** del database,
  * i **control file**,
  * i **redo log online**, e i redo log archiviati se si usa la modalità ARCHIVELOG.

La replica è sincrona e a livello di byte. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi una transazione di cui è stato eseguito il commit non va mai persa (RPO = 0).

I client si connettono a Oracle tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Guida all’installazione rapida: Oracle (oracle.safe) ></a>

## Come funziona il modulo oracle.safe {#oracle-safe-module}

Il modulo **oracle.safe** è una configurazione SafeKit pronta all’uso per Oracle. Esiste per Windows e per Linux. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Windows | Linux |
|---|---|---|
| Servizi Oracle avviati da SafeKit (macro SERVICES) | `OracleService` per impostazione predefinita. Inserire il nome del servizio dell’istanza, ad esempio `OracleServiceORCL`. È possibile aggiungere all’elenco il servizio del listener. | `oracle` per impostazione predefinita. Inserire il nome del servizio systemd di Oracle, di solito `dbora`, che avvia il listener e i database con `dbstart` e `dbshut`. Se non esiste, crearlo prima di configurare il modulo. |
| Avvio al boot | SafeKit imposta questi servizi su **Manuale**. | SafeKit **disattiva** l’avvio al boot di questi servizi. |
| Checker dei processi | Monitora `oracle.exe`. Per monitorare una sola istanza, aggiungere il relativo SID al checker. | Monitora i processi in background di Oracle (`ora_*`). Per monitorare una sola istanza, aggiungere il relativo SID al checker. |
| Checker del listener | Opzionale (`tnslsnr.exe`), disattivato per impostazione predefinita. | Opzionale (`tnslsnr`), disattivato per impostazione predefinita. |
| Indirizzo IP virtuale | Usato dal listener Oracle Net (SQL\*Net). Far puntare `tnsnames.ora` o le stringhe di connessione a questo indirizzo. | Come per Windows. |
| Cartelle replicate | Vuote per impostazione predefinita: si inseriscono le cartelle dei datafile, dei control file e dei redo log. | Come per Windows. |

Per riavviare altri servizi insieme a Oracle, ad esempio il listener, aggiungerli all’elenco SERVICES.

Gli script `start_prim` e `stop_prim` del modulo sono generici: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. Non è necessario scrivere script. Se serve una sequenza specifica di avvio o di arresto, è possibile personalizzare `start_prim` e `stop_prim` dalla console web.

### Proteggere un’applicazione basata su Oracle {#oracle-based-application}

Se l’applicazione usa Oracle, SafeKit può proteggere l’intera applicazione, non solo il database:

  * **Servizi applicativi:** aggiungere i servizi dell’applicazione all’elenco SERVICES, dopo i servizi Oracle. SafeKit li avvia dopo Oracle, li arresta prima di Oracle ed esegue il loro failover insieme al database.
  * **Cartelle applicative:** aggiungere le cartelle dell’applicazione (file, configurazione, documenti) alle cartelle replicate, oltre alle cartelle del database Oracle. SafeKit le replica in modo sincrono, come il database.
  * **Checker dell’applicazione:** aggiungere un checker dei processi per ogni processo dell’applicazione, come il checker `oracle.exe` (Windows) o `ora_*` (Linux) del modulo. Per un test più approfondito, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una query SQL o una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

Questa è una differenza concreta rispetto alle soluzioni native di Oracle. Data Guard e RAC proteggono solo il database: i server applicativi, i loro servizi e i loro file richiedono un’altra soluzione di alta disponibilità.

## Cosa succede durante un failover di Oracle {#oracle-failover-sequence}

  1. **Funzionamento normale:** Oracle è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nei datafile, nei control file e nei redo log.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un processo Oracle si guasta, SafeKit riavvia prima Oracle sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale e avvia i servizi Oracle.
  4. **Ripristino:** Oracle apre il database ed esegue il normale crash recovery a partire dai redo log. Poiché i redo log sono stati replicati in modo sincrono, ogni transazione di cui è stato eseguito il commit è presente.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. Oracle continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio e di crash recovery di Oracle.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di Oracle e SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
Oracle Data Guard | Sì, con un observer (Fast-Start Failover) | 2 server + observer | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sì | 2 server + storage condiviso | Storage condiviso; opzione di Enterprise Edition  
Oracle Standard Edition High Availability | Sì | 2 server + storage condiviso | Storage condiviso (Oracle ASM); Standard Edition 2  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

## Quando SafeKit non è la scelta giusta per Oracle {#oracle-safekit-limits}

  * **Serve un database standby leggibile** per report o backup: usare Oracle Active Data Guard. Con SafeKit, il server secondario è una copia standby che Oracle non apre.
  * **Servono più di due nodi o il bilanciamento del carico del database:** usare Oracle RAC.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona, ad esempio Data Guard.
  * **Il database è molto grande:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.
  * **Il database è memorizzato in Oracle ASM:** SafeKit non supporta Oracle ASM. Replica cartelle di file, quindi il database deve essere memorizzato in un file system.

Verificare le condizioni di licenza di Oracle per il server secondario. Un’alternativa è l’alta disponibilità a livello di VM con il modulo [hyperv.safe](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/) o [kvm.safe](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): Oracle viene installato una sola volta, in una macchina virtuale, e SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di Oracle](/it/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di Oracle {#oracle-ha-faq}

### SafeKit funziona con Oracle Standard Edition 2? {#oracle-se2}

Sì. SafeKit replica i file del database, quindi funziona con tutte le edizioni di Oracle. Non serve la Enterprise Edition, richiesta da Data Guard.

### È possibile proteggere più istanze Oracle sugli stessi server? {#oracle-several-instances}

Sì. Elencare i servizi di ogni istanza nella macro SERVICES, aggiungere un checker per ogni SID e aggiungere le cartelle di ogni database alle cartelle replicate.

### È necessario modificare l’applicazione? {#oracle-application-changes}

No. L’applicazione si connette all’indirizzo IP virtuale invece che all’indirizzo di un server. Il database resta nelle sue cartelle abituali.

### SafeKit può proteggere anche l’applicazione che usa Oracle? {#oracle-application-protection}

Sì. Vedere [Proteggere un’applicazione basata su Oracle](#oracle-based-application).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: Oracle (oracle.safe)](/it/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

Oracle e MySQL sono marchi registrati di Oracle e/o delle sue affiliate.

{{%  insert-safekit-4-buttons-it  %}}