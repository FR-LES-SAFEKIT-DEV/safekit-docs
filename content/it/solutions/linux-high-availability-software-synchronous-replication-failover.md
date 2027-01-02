---
title: "Software di alta disponibilità Linux: cluster di failover senza SAN"
canonical: "https://safekit.eviden.com/it/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Software di alta disponibilità Linux per qualsiasi applicazione: cluster a 2 nodi, replica sincrona, IP virtuale e failover automatico, senza SAN né Pacemaker."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit su Linux, Come funziona il modulo mirror.safe su Linux, Come funziona il cluster mirror SafeKit per Linux?, Alta disponibilità nativa di Linux e SafeKit, Quando SafeKit non è la scelta giusta per Linux, FAQ sull’alta disponibilità di Linux, Pagine correlate"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilità Linux con SafeKit: due server eseguono applicazioni da riga di comando con replica in tempo reale e utenti connessi tramite un IP virtuale"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Software di alta disponibilità Linux: cluster di failover senza SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit è un software di alta disponibilità per Linux. Protegge qualsiasi applicazione con un cluster mirror a due server: replica sincrona, indirizzo IP virtuale e failover automatico, senza storage condiviso.

Se un server o l’applicazione si guasta, SafeKit sposta l’indirizzo IP virtuale e riavvia l’applicazione sull’altro server, con i suoi dati aggiornati.

</div>

![Alta disponibilità Linux con SafeKit: due server eseguono applicazioni da riga di comando con replica in tempo reale e utenti connessi tramite un IP virtuale](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Cluster mirror SafeKit per Linux: IP virtuale, failover automatico, failback automatico e replica in tempo reale](/images/it/safekit-linux-app-1024.svg "w:512")

## Cosa protegge SafeKit su Linux {#what-safekit-protects-linux}

L’applicazione è installata su entrambi i server, allo stesso modo. SafeKit non replica il software dell’applicazione né il sistema operativo. Replica solo le cartelle che cambiano mentre l’applicazione è in esecuzione, ad esempio `/var/lib/<app>`, `/etc/<app>` o `/opt/<app>/data`:

  * i **dati** dell’applicazione, compresi i suoi database,
  * i suoi **file di configurazione**,
  * i suoi **log** o qualsiasi altra cartella che deve sopravvivere a un failover.

La replica è sincrona e a livello di byte, all’interno dei file. Una scrittura viene confermata solo quando è presente su entrambi i server, quindi nessun dato va perso durante il failover (RPO = 0). Le cartelle restano dove l’applicazione si aspetta di trovarle: non occorre spostarle su un disco condiviso.

I client si connettono all’applicazione tramite un **indirizzo IP virtuale**. Dopo un failover, si riconnettono allo stesso indirizzo, senza alcuna modifica lato client.

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Guida all’installazione rapida: Linux (mirror.safe) ></a>

## Come funziona il modulo mirror.safe su Linux {#linux-mirror-safe-module}

Il modulo **mirror.safe** è il modulo SafeKit generico per qualsiasi applicazione Linux. È fornito con SafeKit. È un modulo vuoto che si personalizza nella console web di SafeKit: non ha servizi né cartelle replicate preimpostati. Si inseriscono i valori della propria applicazione, senza scrivere script:

| Impostazione | Valore |
|---|---|
| Servizi avviati da SafeKit (macro SERVICES) | Vuoto per impostazione predefinita. Inserire i nomi dei servizi systemd dell’applicazione, nel loro ordine di avvio, separati da virgole. |
| Avvio al boot | SafeKit **disattiva** l’avvio al boot di questi servizi: solo SafeKit li avvia, sul server primario. |
| Indirizzo IP virtuale | Un indirizzo nella stessa subnet dei due server. I client usano questo indirizzo, oppure un nome DNS che punta a esso. Nel cloud, lo sostituisce un bilanciatore di carico cloud. |
| Cartelle replicate | Vuote per impostazione predefinita. Inserire le cartelle dei dati, della configurazione e dei log dell’applicazione. Devono esistere su entrambi i server. |
| Checker dei processi | Nessuno per impostazione predefinita. Aggiungere i processi dell’applicazione. Se un processo monitorato si arresta, SafeKit riavvia l’applicazione. |
| Script `start_prim` e `stop_prim` | Gli stessi degli altri moduli applicativi: avviano i servizi nell’ordine dell’elenco SERVICES e li arrestano nell’ordine inverso. Se un servizio non si avvia, SafeKit arresta il modulo e registra l’errore nel log. È possibile modificarli nella console web, ad esempio per eseguire i propri comandi di avvio e di arresto. |

### Proteggere l’intera applicazione {#linux-application-protection}

  * **Più servizi:** elencare tutti i servizi dell’applicazione nella macro SERVICES, ad esempio un servizio di database, poi il server applicativo, poi un front end web. SafeKit li avvia in questo ordine ed esegue il loro failover insieme.
  * **Applicazioni che non sono servizi systemd:** inserire i loro comandi di avvio e di arresto negli script `start_prim` e `stop_prim`.
  * **Checker dell’applicazione:** oltre ai checker dei processi, aggiungere un checker TCP sulla porta dell’applicazione oppure un checker personalizzato: uno script scritto dall’utente per testare l’applicazione, ad esempio con una richiesta HTTP o una query SQL. Quando un checker rileva un guasto, SafeKit riavvia l’applicazione sullo stesso server o esegue il failover sull’altro server.

## Come funziona il cluster mirror SafeKit per Linux? {#safekit-mirror-cluster}

  1. **Funzionamento normale:** l’applicazione è in esecuzione sul server primario. SafeKit replica in tempo reale e in modo sincrono sul server secondario ogni scrittura nelle cartelle replicate (RPO = 0).
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se un checker rileva un guasto dell’applicazione, SafeKit riavvia prima l’applicazione sullo stesso server.
  3. **Failover:** il server secondario prende l’indirizzo IP virtuale ed esegue `start_prim`, che avvia i servizi dell’applicazione.
  4. **Ripristino:** l’applicazione si avvia come dopo un’interruzione di corrente, con i suoi dati aggiornati. Un database esegue il suo normale crash recovery.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. L’applicazione continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio dell’applicazione.

Per i dettagli su replica, heartbeat e protezione contro lo split-brain, vedere l’[architettura del cluster mirror](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilità nativa di Linux e SafeKit {#native-linux-high-availability-vs-safekit}

Linux offre strumenti nativi di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per eseguire più di due nodi o per costruire uno stack di cluster personalizzato. **SafeKit** è più semplice quando si vuole un unico prodotto a 2 nodi che protegga l’applicazione insieme ai suoi file, senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
Pacemaker + Corosync + DRBD | Sì | 2 server (dispositivo di quorum consigliato) | Diversi strumenti da configurare; fencing obbligatorio  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: i servizi applicativi e le relative cartelle di dati; un unico prodotto per replica, IP virtuale e failover  

DRBD è un marchio registrato di LINBIT.

## Quando SafeKit non è la scelta giusta per Linux {#safekit-ha-limitations}

  * **Servono più di due nodi o lo scale-out della stessa applicazione:** usare uno stack di cluster o il clustering nativo dell’applicazione. Un modulo mirror SafeKit funziona su due server.
  * **L’applicazione non conserva dati:** possono bastare più istanze dietro un bilanciatore di carico. SafeKit fornisce anche [cluster farm](/it/architectures/network-load-balancing-cluster/) con bilanciamento del carico per le applicazioni senza stato.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **I volumi di dati sono molto grandi o contengono milioni di file:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s. Richiede più tempo anche oltre circa 1.000.000 di file.
  * **Servono più di 32 moduli indipendenti:** un cluster SafeKit esegue al massimo 32 moduli mirror.

Se non si conosce bene l’applicazione, un’alternativa è l’alta disponibilità a livello di VM con il modulo [kvm.safe](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): SafeKit replica l’intera macchina virtuale ed esegue il suo failover. Il failover richiede più tempo, perché viene riavviata l’intera macchina virtuale.

Tutti i limiti sono descritti nella [guida all’installazione rapida di Linux](/it/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di Linux {#linux-ha-faq}

### È necessario modificare l’applicazione? {#linux-application-changes}

No. L’applicazione resta nelle sue cartelle abituali. I client si connettono all’indirizzo IP virtuale invece che all’indirizzo di un server.

### È possibile proteggere un’applicazione che non è un servizio systemd? {#linux-non-service-application}

Sì. Inserire i suoi comandi di avvio e di arresto negli script `start_prim` e `stop_prim` del modulo, dalla console web.

### Cosa succede se una cartella replicata è un punto di montaggio? {#linux-mount-point}

In questo caso la configurazione può non riuscire. Per risolvere il problema, vedere SK-0030 nella [base di conoscenza di SafeKit](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf).

### È possibile proteggere più applicazioni sugli stessi due server? {#linux-several-applications}

Sì. Creare un modulo mirror per ogni applicazione, ciascuno con il proprio indirizzo IP virtuale e le proprie cartelle. Ogni modulo può essere eseguito su un server primario diverso, il che dà un [cluster active-active](/it/architectures/active-active-cluster-real-time-replication/).

### Funziona nel cloud? {#linux-cloud}

Sì. In AWS, Azure o Google Cloud, un bilanciatore di carico cloud sostituisce l’indirizzo IP virtuale. Vedere [alta disponibilità nel cloud con un cluster mirror](/it/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: Linux (mirror.safe)](/it/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Alta disponibilità per Windows](/it/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Bilanciamento del carico e failover per Linux](/it/solutions/linux-load-balancing-failover/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover e quorum in un cluster a 2 nodi](/it/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}