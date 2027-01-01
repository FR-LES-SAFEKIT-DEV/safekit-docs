---
title: "Alta disponibilità per Firebird senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Alta disponibilità Firebird con SafeKit: replica sincrona e failover automatico su 2 nodi del server e dei suoi database su Windows o Linux, senza SAN."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione Firebird, Come funziona il modulo firebird.safe, Cosa succede durante un failover di Firebird, Alta disponibilità nativa di Firebird e SafeKit, Quando SafeKit non è la scelta giusta per Firebird, FAQ sull’alta disponibilità di Firebird, Pagine correlate"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Alta disponibilità per Firebird senza perdita di dati {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit protegge Firebird con un cluster mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia Firebird sull’altro server. La soluzione funziona su Windows e Linux.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit per Firebird: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-firebird-1024.svg "w:512")

## Cosa protegge SafeKit in un’installazione Firebird {#what-safekit-protects-firebird}

Firebird è installato su entrambi i server, allo stesso modo. SafeKit non replica il software Firebird. Replica le cartelle che contengono:

  * i **file di database** (`.fdb`),
  * i file di configurazione modificati, ad esempio `databases.conf`, se si aggiunge la relativa cartella.

Un database Firebird è un unico file che cambia a ogni scrittura. SafeKit replica ogni scrittura in modo sincrono, a livello di byte.

La replica è sincrona e a livello di byte. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi una transazione di cui è stato eseguito il commit non va mai persa (RPO = 0).

I client si connettono a Firebird tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Guida all’installazione rapida: Firebird (firebird.safe) ></a>

## Come funziona il modulo firebird.safe {#firebird-safe-module}

Il modulo **firebird.safe** è una configurazione SafeKit pronta all’uso per Firebird. Esiste per Windows e per Linux. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Windows | Linux |
|---|---|---|
| Servizi Firebird avviati da SafeKit (macro SERVICES) | `Firebird Server - DefaultInstance` per impostazione predefinita. | `firebird` per impostazione predefinita. Inserire il nome del servizio systemd se è diverso. |
| Avvio al boot | SafeKit imposta questi servizi su **Manuale**. | SafeKit **disattiva** l’avvio al boot di questi servizi. |
| Checker dei processi | Monitora `firebird.exe`. | Monitora `firebird`. |
| Indirizzo IP virtuale | I client e le applicazioni si connettono a questo indirizzo, sulla porta 3050 per impostazione predefinita. | Come per Windows. |
| Cartelle replicate | Per impostazione predefinita, la cartella del database di esempio di Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Sostituirla con le cartelle dei propri database. | `/opt/firebird/examples/empbuild` per impostazione predefinita. Sostituirla con le cartelle dei propri database. |

Per riavviare altri servizi insieme a Firebird, aggiungerli all’elenco SERVICES.

Gli script `start_prim` e `stop_prim` del modulo sono generici: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. Non è necessario scrivere script. Se serve una sequenza specifica di avvio o di arresto, è possibile personalizzare `start_prim` e `stop_prim` dalla console web.

### Proteggere un’applicazione basata su Firebird {#firebird-based-application}

Se l’applicazione usa Firebird, SafeKit può proteggere l’intera applicazione, non solo il database:

  * **Servizi applicativi:** aggiungere i servizi dell’applicazione all’elenco SERVICES, dopo i servizi Firebird. SafeKit li avvia dopo Firebird, li arresta prima di Firebird ed esegue il loro failover insieme al database.
  * **Cartelle applicative:** aggiungere le cartelle dell’applicazione (file, configurazione, documenti) alle cartelle replicate, oltre alle cartelle del database Firebird. SafeKit le replica in modo sincrono, come il database.
  * **Checker dell’applicazione:** aggiungere un checker dei processi per ogni processo dell’applicazione, come il checker `firebird` del modulo. Per un test più approfondito, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una query SQL o una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

Questa è una differenza concreta rispetto alle soluzioni native di Firebird. La replica di Firebird protegge solo il database e non offre il failover automatico: i server applicativi, i loro servizi e i loro file richiedono un’altra soluzione di alta disponibilità.

## Cosa succede durante un failover di Firebird {#firebird-failover-sequence}

  1. **Funzionamento normale:** Firebird è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nelle cartelle replicate.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un processo Firebird si guasta, SafeKit riavvia prima Firebird sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale e avvia i servizi Firebird.
  4. **Ripristino:** Firebird si avvia e apre i database. Poiché ogni scrittura è stata replicata in modo sincrono, ogni transazione di cui è stato eseguito il commit è presente.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. Firebird continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio e di ripristino di Firebird.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di Firebird e SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
Firebird replication | No: manuale o con uno strumento esterno | 2 server | Solo il database; sincrona o asincrona (Firebird 4 e successivi)  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

## Quando SafeKit non è la scelta giusta per Firebird {#firebird-safekit-limits}

  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **Il database è molto grande:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Un’alternativa è l’alta disponibilità a livello di VM con il modulo [hyperv.safe](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) o [kvm.safe](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): Firebird viene installato una sola volta, in una macchina virtuale, e SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Non occorre configurare i servizi, i checker e le cartelle di Firebird: l’intero server viene protetto così com’è. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di Firebird](/it/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di Firebird {#firebird-ha-faq}

### Quali versioni di Firebird supporta SafeKit? {#firebird-versions}

SafeKit non dipende dalla versione di Firebird. Avvia il servizio Firebird e replica i file di database. I valori predefiniti del modulo sono per Firebird 3.0: modificare il nome del servizio e le cartelle in base alla propria versione.

### La replica di Firebird offre il failover automatico? {#firebird-native-failover}

No. Firebird 4 e successivi replicano il database, ma il passaggio alla replica è manuale o richiede uno strumento esterno. SafeKit aggiunge il failover automatico, l’indirizzo IP virtuale e la replica dell’applicazione.

### SafeKit può proteggere anche l’applicazione che usa Firebird? {#firebird-application-protection}

Sì. Vedere [Proteggere un’applicazione basata su Firebird](#firebird-based-application).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: Firebird (firebird.safe)](/it/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per MariaDB](/it/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}