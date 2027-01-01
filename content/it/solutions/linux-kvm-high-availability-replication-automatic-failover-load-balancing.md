---
title: "Cluster di failover Linux KVM senza storage condiviso"
canonical: "https://safekit.eviden.com/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Alta disponibilità KVM con SafeKit: replica sincrona e failover automatico delle macchine virtuali Linux KVM su 2 server, senza SAN, Ceph né DRBD."
category: "solutions"
lang: "it"
topics: "Cosa protegge SafeKit in un’installazione KVM, Come funziona il modulo kvm.safe, Cosa succede durante un failover di KVM, Alta disponibilità nativa di KVM e SafeKit, Confronto tra le soluzioni di HA delle VM sul mercato, Quando SafeKit non è la scelta giusta per KVM, FAQ sull’alta disponibilità di KVM, Pagine correlate"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Cluster di failover Linux KVM senza storage condiviso {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilità KVM senza SAN: SafeKit replica le macchine virtuali Linux in tempo reale tra due server e le riavvia automaticamente in caso di guasto.

</div>

![Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster di alta disponibilità KVM SafeKit: replica delle VM in tempo reale e failover automatico](/images/it/safekit-kvm-repli-720-720.svg "w:512")

## Cosa protegge SafeKit in un’installazione KVM {#safekit-kvm-ha-cluster}

KVM e libvirt sono installati su entrambi i server Linux. SafeKit replica la cartella di ogni macchina virtuale (VM), che contiene:

  * i **dischi virtuali** della VM (file immagine `.qcow2` o raw),
  * facoltativamente, i **metadati degli snapshot** libvirt della VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

La definizione della VM (il file XML di libvirt) non viene replicata. La VM viene definita su entrambi i server con `virsh define`, a partire dallo stesso file XML. Quando si modifica la configurazione della VM su un server, applicarla di nuovo sull’altro server.

La replica è sincrona e a livello di byte. Una scrittura nel disco virtuale viene confermata solo quando è presente su entrambi i server, quindi nessun dato scritto dalla VM va perso (RPO = 0).

La VM mantiene il proprio indirizzo IP. Dopo un failover, si riavvia sull’altro server con lo stesso indirizzo IP: non è necessario configurare un indirizzo IP virtuale. I due server devono trovarsi sulla stessa LAN o VLAN.

Ogni VM viene eseguita nel proprio modulo SafeKit (fino a 32 VM). Si sceglie il server primario di ogni VM, quindi entrambi i server possono eseguire VM (attivo-attivo).

<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Guida all’installazione rapida: KVM (kvm.safe) ></a>

## Come funziona il modulo kvm.safe {#kvm-safe-module}

Il modulo **kvm.safe** è una configurazione SafeKit pronta all’uso per KVM su Linux. Basta impostare due valori nella console web di SafeKit, `VM_PATH` e `VM_NAME`:

| Impostazione | Valore in kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` per impostazione predefinita: la radice delle cartelle replicate. |
| `VM_NAME` | `vm1` per impostazione predefinita: il nome libvirt della VM. SafeKit replica la cartella `VM_PATH/VM_NAME`. |
| Avvio | `start_prim` esegue `virsh start` e verifica che la VM raggiunga lo stato `running`. In caso contrario, SafeKit registra l’errore nel log e arresta il modulo. |
| Arresto | `stop_prim` esegue `virsh shutdown`: il sistema operativo guest si arresta in modo pulito. Un arresto forzato esegue `virsh destroy --graceful`. |
| Checker della VM | Un checker personalizzato (`vmcheck`) legge lo stato della VM con `virsh domstate` ogni 5 secondi. Se la VM non è in esecuzione, SafeKit la riavvia sullo stesso server. Dopo 3 riavvii in 24 ore, SafeKit esegue il failover della VM sull’altro server. Con l’azione `stopstart`, il failover è immediato. |
| Avvio al boot | Disattivare l’avvio automatico libvirt della VM su entrambi i server (`virsh autostart <VM> --disable`): è SafeKit ad avviare la VM. |
| Snapshot | Per replicare gli snapshot libvirt della VM, attivare la seconda cartella replicata del modulo (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Prima di configurare il modulo, collocare ogni VM in una cartella dedicata: ad esempio, spostare `vm1.qcow2` in `/var/lib/libvirt/images/vm1/` e modificare il percorso del disco con `virsh edit`. Impostare la cache del disco su `none` (`cache='none'`) per garantire l’integrità dei dati dopo un crash.

Gli script `start_prim` e `stop_prim` sono generici per qualsiasi VM KVM. Non è necessario scrivere script. Se serve una sequenza specifica, è possibile personalizzarli dalla console web.

### Proteggere le applicazioni eseguite nella VM {#kvm-applications-in-the-vm}

Con l’alta disponibilità a livello di VM, SafeKit riavvia l’intera VM: il sistema operativo, le applicazioni e i relativi dati. Non è necessario conoscere le applicazioni.

Il checker della VM rileva che la VM si è arrestata o è andata in crash. Non rileva invece un’applicazione che si guasta all’interno di una VM in esecuzione. Per rilevarla:

  * **Checker TCP:** aggiungere un checker TCP sull’indirizzo IP della VM e sulla porta dell’applicazione.
  * **Checker personalizzato:** aggiungere uno script che testa l’applicazione, ad esempio con una query SQL o una richiesta HTTP.

Quando un checker rileva un guasto, SafeKit riavvia la VM sullo stesso server o ne esegue il failover sull’altro server.

## Cosa succede durante un failover di KVM {#safekit-kvm-ha-how-it-works}

  1. **Funzionamento normale:** la VM è in esecuzione sul server primario. SafeKit replica in tempo reale sul server secondario ogni scrittura nei suoi dischi virtuali.
  2. **Guasto:** se il server primario si arresta, il server secondario lo rileva (30 secondi per impostazione predefinita). Se la VM si arresta o va in crash, SafeKit la riavvia prima sullo stesso server.
  3. **Failover:** il server secondario avvia la VM con `virsh start`, a partire dalla propria copia aggiornata dei dischi virtuali.
  4. **Ripristino:** il sistema operativo guest si avvia come dopo un’interruzione di corrente. I file system e i database nella VM eseguono il normale crash recovery. Poiché ogni scrittura è stata replicata in modo sincrono, nessun dato di cui è stato eseguito il commit va perso.
  5. **Failback:** quando il primo server torna disponibile, SafeKit risincronizza in background solo i dati modificati. La VM continua a funzionare durante questa fase.

Il tempo di failover è pari al tempo di rilevamento più il tempo di avvio della VM.

Dalla console web è anche possibile spostare una VM sull’altro server per una manutenzione pianificata. SafeKit arresta la VM in modo pulito e la avvia sull’altro server. Non si tratta di una migrazione live: la VM viene riavviata.

## Alta disponibilità nativa di KVM e SafeKit {#safekit-kvm-ha-comparison}

Linux dispone di diversi stack di alta disponibilità per KVM. Sono la scelta giusta per cluster di grandi dimensioni, con molti host e migrazione live. **SafeKit** è più semplice quando si vuole un cluster KVM a 2 server senza storage condiviso, senza storage distribuito e senza dispositivo di quorum.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
Pacemaker + DRBD | Sì | 2 server + fencing (STONITH), spesso un dispositivo di quorum | Diversi componenti da configurare: Corosync, Pacemaker, DRBD, risorsa libvirt  
Proxmox VE HA + Ceph | Sì | 3 server | Storage distribuito (Ceph)  
Proxmox VE HA + replica ZFS | Sì | 3 server (o 2 + un QDevice esterno) | Replica asincrona, con un intervallo di almeno un minuto: i dati scritti dopo l’ultima replica possono andare persi  
SafeKit | Sì | 2 server | Replica sincrona dei file e failover delle VM in un unico prodotto; nessun dispositivo di quorum

{{%  insert-safekit-comparison-vm-ha-it  %}}

## Quando SafeKit non è la scelta giusta per KVM {#safekit-ha-limitations}

  * **Servono più di due host o la migrazione live tra molti host:** usare un cluster KVM con storage condiviso o distribuito, come Proxmox VE con Ceph.
  * **L’applicazione non può accettare un riavvio della VM:** un failover SafeKit riavvia la VM. Per un failover più breve, proteggere direttamente l’applicazione con un modulo a livello applicativo, ad esempio il modulo [PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/) o [MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **I dischi virtuali non sono file:** SafeKit replica cartelle di file. I dischi delle VM memorizzati su volumi logici LVM, Ceph RBD o LUN iSCSI devono prima essere convertiti in file immagine.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usare una replica asincrona.
  * **Le VM sono molto grandi:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s.

Tutti i limiti sono descritti nella [guida all’installazione rapida di KVM](/it/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## FAQ sull’alta disponibilità di KVM {#kvm-ha-faq}

### Servono uno storage condiviso, Ceph o DRBD? {#kvm-no-shared-storage}

No. SafeKit replica i file della VM tra i dischi locali dei due server. Non ci sono SAN, storage distribuito né un livello di replica separato da gestire.

### Entrambi i server possono eseguire VM contemporaneamente? {#kvm-active-active}

Sì. Distribuire un modulo kvm.safe per ogni VM e sceglierne il server primario. Ad esempio, la VM 1 viene eseguita sul server 1 e la VM 2 sul server 2. Ogni VM viene replicata sull’altro server e il suo failover avviene in modo indipendente.

### La VM mantiene il proprio indirizzo IP dopo un failover? {#kvm-ip-address}

Sì. La VM si riavvia sull’altro server con lo stesso indirizzo IP. I due server devono trovarsi sulla stessa LAN o VLAN.

### Quali sistemi operativi guest sono supportati? {#kvm-guest-os}

SafeKit non dipende dal sistema operativo guest. Replica i dischi virtuali e avvia la VM con libvirt, quindi le VM Linux e Windows sono protette allo stesso modo.

### È possibile proteggere l’applicazione all’interno della VM? {#kvm-application-protection}

Sì. Vedere [Proteggere le applicazioni eseguite nella VM](#kvm-applications-in-the-vm).

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: KVM (kvm.safe)](/it/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Alta disponibilità per Hyper-V](/it/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità a livello di VM o a livello di applicazione: quale scegliere?](/it/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilità per SQL Server](/it/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per Oracle](/it/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilità per PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}