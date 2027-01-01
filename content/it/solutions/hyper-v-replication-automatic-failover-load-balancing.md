---
title: "Cluster di failover Hyper-V senza storage condiviso"
canonical: "https://safekit.eviden.com/it/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Alta disponibilità Hyper-V con SafeKit: replica sincrona e failover automatico delle macchine virtuali su 2 server, senza SAN, witness né Active Directory."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione Hyper-V, Come funziona il modulo hyperv.safe, Cosa succede durante un failover di Hyper-V, Alta disponibilità nativa di Hyper-V e SafeKit, Confronto tra le soluzioni di HA delle VM sul mercato, Quando SafeKit non è la scelta giusta per Hyper-V, FAQ sull’alta disponibilità di Hyper-V, Pagine correlate"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Cluster di failover Hyper-V senza storage condiviso {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilità Hyper-V senza SAN: SafeKit replica le macchine virtuali in tempo reale tra due server e le riavvia automaticamente in caso di guasto.

</div>

![Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster di alta disponibilità Hyper-V SafeKit: replica delle VM in tempo reale e failover automatico](/images/it/safekit-vm-repli-720-720.svg "w:512")

## Cosa protegge SafeKit in un’installazione Hyper-V {#safekit-hyperv-ha-cluster}

Il ruolo Hyper-V è installato su entrambi i server Windows. SafeKit replica la cartella di ogni macchina virtuale (VM). Questa cartella deve contenere **tutti i file della VM**:

  * la **configurazione della VM** (`.vmcx`, `.vmrs`),
  * i **dischi rigidi virtuali** (`.vhdx`),
  * i **checkpoint di produzione** della VM.

La VM viene creata su un solo server. Sull’altro server si crea soltanto la sua cartella vuota. Al failover, SafeKit registra la VM in Hyper-V sull’altro server a partire dalla configurazione replicata, quindi la avvia.

La replica è sincrona e a livello di byte, con le autorizzazioni NTFS dei file. Una scrittura nel disco virtuale viene confermata solo quando è presente su entrambi i server, quindi nessun dato scritto dalla VM va perso (RPO = 0).

La VM mantiene il proprio indirizzo IP. Dopo un failover, si riavvia sull’altro server con lo stesso indirizzo IP: non è necessario configurare un indirizzo IP virtuale. I due server devono trovarsi sulla stessa LAN o VLAN, con gli stessi nomi di switch virtuali.

Ogni VM viene eseguita nel proprio modulo SafeKit (fino a 32 VM). Si sceglie il server primario di ogni VM, quindi entrambi i server possono eseguire VM (attivo-attivo).

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Guida all’installazione rapida: Hyper-V (hyperv.safe) ></a>

## Come funziona il modulo hyperv.safe {#hyperv-safe-module}

Il modulo **hyperv.safe** è una configurazione SafeKit pronta all’uso per Hyper-V su Windows. Basta impostare alcuni valori nella console web di SafeKit:

| Impostazione | Valore in hyperv.safe |
|---|---|
| `VM_PATH` | La radice delle cartelle replicate, ad esempio `D:\Repli-Hyper-V`. |
| `VM_NAME` | Il nome Hyper-V della VM, ad esempio `VM1`. SafeKit replica la cartella `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` e `FORCE_STOP` | `stop` per impostazione predefinita: il sistema operativo guest si arresta. `save` salva lo stato della VM e `off` la spegne. |
| Avvio | `start_prim` avvia il servizio di gestione di Hyper-V, registra la VM se non è ancora nota su questo server e la avvia. Se un avvio normale non riesce, elimina lo stato salvato e avvia di nuovo la VM. |
| Avvio al boot | SafeKit imposta l’**Automatic Start Action** della VM su **Nothing**: è SafeKit ad avviare la VM, non l’host Hyper-V. |
| Checker della VM | Un checker personalizzato (`vmcheck.ps1`) usa l’**Hyper-V Heartbeat Service** della VM. Se la VM smette di rispondere (bloccata, in crash o arrestata), SafeKit la riavvia sullo stesso server. Dopo 3 riavvii in 24 ore, SafeKit esegue il failover della VM sull’altro server. Con l’azione `stopstart`, il failover è immediato. Il checker attende 50 secondi l’avvio della VM (`-InitialGrace 10`, a intervalli di 5 secondi). |
| VM esistente | Se i file di una VM si trovano in più cartelle, esportare la VM in un’unica cartella e importarla di nuovo. Lo script `preparevm.ps1` del modulo esegue questa operazione al posto dell’utente. |

La cartella replicata deve trovarsi su un volume **NTFS**: ReFS non è supportato. Usare solo **checkpoint di produzione**: i checkpoint standard non sono supportati.

Gli script del modulo sono generici per qualsiasi VM Hyper-V. Non è necessario scrivere script. Se serve una sequenza specifica, è possibile personalizzarli dalla console web.

### Proteggere le applicazioni eseguite nella VM {#hyperv-applications-in-the-vm}

Con l’alta disponibilità a livello di VM, SafeKit riavvia l’intera VM: il sistema operativo, le applicazioni e i relativi dati. Non è necessario conoscere le applicazioni.

Il checker della VM rileva che la VM si è arrestata, è andata in crash o è bloccata. Non rileva invece un’applicazione che si guasta all’interno di una VM in esecuzione. Per rilevarla:

  * **Checker TCP:** aggiungere un checker TCP sull’indirizzo IP della VM e sulla porta dell’applicazione.
  * **Checker personalizzato:** aggiungere uno script che testa l’applicazione, ad esempio con una query SQL o una richiesta HTTP.

Quando un checker rileva un guasto, SafeKit riavvia la VM sullo stesso server o ne esegue il failover sull’altro server.

## Cosa succede durante un failover di Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **Funzionamento normale:** la VM è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nei file della VM.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se la VM smette di rispondere all’heartbeat di Hyper-V, SafeKit la riavvia prima sullo stesso server.
  3. **Failover:** il server secondario registra la VM in Hyper-V, se necessario, e la avvia a partire dalla propria copia aggiornata dei file della VM.
  4. **Ripristino:** il sistema operativo guest si avvia come dopo un’interruzione di corrente. I file system e i database nella VM eseguono il normale crash recovery. Poiché ogni scrittura è stata replicata in modo sincrono, nessun dato di cui è stato eseguito il commit va perso.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. La VM continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio della VM.

Dalla console web è anche possibile spostare una VM sull’altro server per una manutenzione pianificata. SafeKit arresta la VM in modo pulito e la avvia sull’altro server. Non si tratta di una migrazione live: la VM viene riavviata.

## Alta disponibilità nativa di Hyper-V e SafeKit {#safekit-hyperv-ha-comparison}

Windows Server offre opzioni native di alta disponibilità per Hyper-V. Sono la scelta giusta per cluster di grandi dimensioni, con molti host e migrazione live. **SafeKit** è più semplice quando si vuole un cluster Hyper-V a 2 server senza storage condiviso, senza witness di quorum e senza Active Directory.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering su una SAN | Sì | 2 server + storage condiviso + witness di quorum | Active Directory in genere necessario (cluster in gruppo di lavoro supportati per Hyper-V a partire da Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Sì | 2 server + witness di quorum | Edizione Windows Server Datacenter  
Hyper-V Replica | No: failover manuale | 2 server | Replica asincrona, ogni 30 secondi, 5 o 15 minuti: i dati recenti possono andare persi  
SafeKit | Sì | 2 server | Replica sincrona dei file e failover delle VM in un unico prodotto; nessun witness, nessun Active Directory; Hyper-V su Windows Server o Windows 11

{{%  insert-safekit-comparison-vm-ha-it  %}}

## Quando SafeKit non è la scelta giusta per Hyper-V {#safekit-ha-limitations}

  * **Servono più di due host o la migrazione live tra molti host:** usare Windows Server Failover Clustering con storage condiviso o Storage Spaces Direct.
  * **L’applicazione non può accettare un riavvio della VM:** un failover SafeKit riavvia la VM. Per un failover più breve, proteggere direttamente l’applicazione con un modulo a livello applicativo, ad esempio il modulo [SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **I file della VM si trovano su ReFS o usano checkpoint standard:** spostarli su un volume NTFS e usare checkpoint di produzione.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona, come Hyper-V Replica.
  * **Le VM sono molto grandi:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Tutti i limiti sono descritti nella [guida all’installazione rapida di Hyper-V](/it/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di Hyper-V {#hyperv-ha-faq}

### Servono Active Directory, una SAN o un witness di quorum? {#hyperv-no-ad-san-witness}

No. SafeKit non usa Windows Server Failover Clustering. I due server possono trovarsi in un gruppo di lavoro, con soli dischi locali. Un checker split-brain sostituisce il witness di quorum.

### Entrambi i server possono eseguire VM contemporaneamente? {#hyperv-active-active}

Sì. Distribuire un modulo hyperv.safe per ogni VM e sceglierne il server primario. Ad esempio, la VM 1 viene eseguita sul server 1 e la VM 2 sul server 2. Ogni VM viene replicata sull’altro server e il suo failover avviene in modo indipendente.

### La VM mantiene il proprio indirizzo IP dopo un failover? {#hyperv-ip-address}

Sì. La VM si riavvia sull’altro server con lo stesso indirizzo IP. I due server devono trovarsi sulla stessa LAN o VLAN e gli switch virtuali usati dalla VM devono avere gli stessi nomi su entrambi i server.

### Cosa monitora il checker della VM? {#hyperv-heartbeat-checker}

Usa l’Hyper-V Heartbeat Service, un servizio di integrazione eseguito nella VM. Se la VM non risponde all’heartbeat, SafeKit la riavvia. Per la manutenzione, sospendere il checker prima di arrestare la VM o di ripristinare un checkpoint.

### Quali sistemi operativi guest sono supportati? {#hyperv-guest-os}

SafeKit non dipende dal sistema operativo guest. Replica i file della VM e avvia la VM con Hyper-V, quindi le VM Windows e Linux sono protette allo stesso modo. Il checker della VM usa l’Hyper-V Heartbeat Service: mantenere attivi i servizi di integrazione Hyper-V nella VM. Sono integrati in Windows e nei kernel Linux recenti.

### È possibile proteggere l’applicazione all’interno della VM? {#hyperv-application-protection}

Sì. Vedere [Proteggere le applicazioni eseguite nella VM](#hyperv-applications-in-the-vm).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: Hyper-V (hyperv.safe)](/it/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Alta disponibilità per KVM](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità a livello di VM o a livello di applicazione: quale scegliere?](/it/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

Microsoft, Windows Server e Hyper-V sono marchi del gruppo di società Microsoft.

{{%  insert-safekit-4-buttons-it  %}}