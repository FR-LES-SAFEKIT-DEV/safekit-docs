---
title: "Alta disponibilità per Kubernetes K3s con solo due nodi"
canonical: "https://safekit.eviden.com/it/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Alta disponibilità K3s su 2 nodi con SafeKit: datastore MariaDB e volumi NFS replicati, IP virtuale e failover automatico, senza quorum etcd né Longhorn."
category: "solutions"
lang: "it"
topics: "Alta disponibilità K3s semplice: perché scegliere SafeKit invece di MetalLB e Longhorn?, Come funziona il cluster mirror SafeKit con Kubernetes K3s?, Come funziona il modulo k3s.safe, Confronto: SafeKit e lo stack K3s standard (MetalLB e Longhorn), Quando SafeKit non è la scelta giusta per K3s, FAQ: come implementa SafeKit un cluster ad alta disponibilità Kubernetes K3s?, Pagine correlate"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilità per Kubernetes K3s con solo due nodi {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Alta disponibilità per Kubernetes K3s su due nodi con SafeKit: replica sincrona e failover automatico, senza storage esterno né quorum etcd.

</div>

![Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Architettura SafeKit per l’alta disponibilità di K3s a 2 nodi: IP virtuale, replica in tempo reale e failover automatico](/images/it/safekit-mirror-k3s-1024.svg "w:512")

**Alta disponibilità (HA) shared-nothing per cluster K3s a 2 nodi**

## Alta disponibilità K3s semplice: perché scegliere SafeKit invece di MetalLB e Longhorn? {#safekit-k3s-ha-introduction}

I componenti aggiuntivi open source abituali per l’alta disponibilità di K3s (MetalLB o kube-vip per l’IP virtuale, Longhorn per lo storage replicato) funzionano bene nei grandi data center, ma sono complessi per i siti on-premises a 2 nodi. **SafeKit** sostituisce questi strumenti separati di rete e di storage con un unico motore di alta disponibilità.

### Perché usare SafeKit per l’alta disponibilità (HA) di K3s a 2 nodi? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Vera alta disponibilità a 2 nodi:** SafeKit offre una ridondanza completa con solo **2 nodi**. Non serve un terzo nodo per il quorum _etcd_.
  * **Nessuna perdita di dati (RPO=0):** la **replica sincrona a livello di byte** sostituisce un pesante storage a blocchi, con le prestazioni degli SSD locali.
  * **Replica a livello di file:** la replica è trasparente per l’applicazione. SafeKit protegge i database e tutte le cartelle e i dati collegati. Si replicano le cartelle esistenti dove sono installate, anche sul **disco di sistema**.
  * **IP virtuale (VIP) integrato:** SafeKit gestisce l’indirizzo IP del cluster a livello del kernel. Non serve configurare **MetalLB**.
  * **Failover e failback automatici:** se un nodo si guasta, l’altro nodo subentra immediatamente. Quando il nodo guasto viene riparato, SafeKit **risincronizza automaticamente i dati**, senza alcun intervento manuale.
  * **Overhead molto basso:** SafeKit non ha bisogno di pod di storage (CSI/Longhorn) né di pod di rete (CNI/MetalLB). Resta più RAM e CPU disponibile per le vostre applicazioni.
  * **Per i sistemisti generalisti:** una **semplice console web** e script di distribuzione automatica sostituiscono il complesso **YAML di infrastruttura** per la rete e lo storage. Vi concentrate sulle vostre applicazioni.


<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Guida di installazione rapida per un cluster Kubernetes HA ></a>

## Come funziona il cluster mirror SafeKit con Kubernetes K3s? {#safekit-mirror-cluster}

### Come fornisce SafeKit l’alta disponibilità di K3s? {#safekit-k3s-architecture-table}

**Architettura e ridondanza di un cluster K3s a 2 nodi con SafeKit**

Cluster K3s a 2 nodi | SafeKit PRIM (nodo primario) | SafeKit SECOND (nodo secondario)  
---|---|---  
Carico di lavoro | I servizi master e agent di K3s sono attivi: gestiscono il cluster ed eseguono i pod. | Anche i servizi master e agent di K3s sono attivi: condividono il carico e garantiscono l’alta disponibilità.  
Storage NFS e PV |  • Ospita l’IP virtuale e la porta NFS<br>• Gestisce gli export NFS attivi<br>• Memorizza i volumi persistenti (PV) di K3s  | Mirroring sincrono: SafeKit replica tutti i volumi persistenti in tempo reale, senza perdita di dati.  
Database di configurazione |  • Ospita l’IP virtuale e la porta MariaDB<br>• Gestisce il database di configurazione K3s attivo  | Replica del database: il database MariaDB è replicato in modo sincrono, così lo stato del cluster è conservato per un failover.  
  
**Failover automatico:** se il nodo primario si guasta, SafeKit sposta automaticamente gli IP virtuali e i servizi di storage sul nodo secondario. Il cluster K3s continua a funzionare.

### Passo 1: replica dei file a livello di byte in un cluster mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Questo passo mostra l’architettura di alta disponibilità tra il **server 1 (PRIM)** e il **server 2 (SECOND)**. Entrambi i server eseguono i componenti master e agent di K3s, come indicato nella [tabella dell’architettura](#safekit-k3s-architecture-table).


![Replica dei file a livello di byte in un cluster mirror Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


L’**IP virtuale (VIP)**, lo **storage persistente NFS** e **MariaDB** sono attivi solo sul server 1 (PRIM). I master K3s di entrambi i nodi leggono lo stato del cluster tramite l’IP virtuale e la porta MariaDB. SafeKit fornisce la [replica sincrona](</it/best-practises/synchronous-replication-vs-asynchronous-replication/>) di MariaDB e dei file NFS persistenti: **nessun dato va perso (RPO=0)** dopo un guasto.

I master K3s distribuiscono il carico di lavoro su entrambi i nodi (o più) dialogando direttamente con gli agent K3s. I client esterni si connettono all’[indirizzo IP virtuale del cluster](</it/best-practises/how-a-virtual-ip-address-works/>) sul nodo PRIM. Con i meccanismi standard di Kubernetes, il master K3s invia il traffico ai pod sui diversi nodi. I pod accedono anche ai loro **volumi persistenti (PV)** sul server PRIM tramite l’IP virtuale e la porta NFS.

### Passo 2: failover automatico e continuità del servizio {#step-2-automatic-failover-and-service-continuity}

Quando il **server 1 (PRIM)** si guasta, il **server 2 (SECOND)** subentra automaticamente nella gestione del cluster.


![Failover in un cluster mirror Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit rileva il guasto e sposta immediatamente l’**indirizzo IP virtuale** del cluster sul server 2. Poi avvia i **servizi MariaDB** e **NFS** locali. Grazie alla replica sincrona del passo 1, tutti i database MariaDB e i file dei volumi persistenti (PV) NFS sono già aggiornati sul server 2: nessun dato va perso.

Lo stato del cluster è conservato, quindi il **master K3s** sul server 2 continua a funzionare. Rileva la perdita dell’agent del server 1 e ripianifica automaticamente i pod interessati sugli agent K3s rimanenti. Il tempo totale di failover (RTO) è pari al tempo di rilevamento del guasto (30 secondi per impostazione predefinita) più il tempo di avvio di K3s sul nodo secondario.

Mentre il server 1 è fermo, MariaDB e NFS continuano a funzionare sul server 2 e scrivono le modifiche solo in locale.

### Passo 3: failback e reintegrazione automatica {#step-3-failback-and-automatic-reintegration}

Il **failback** avviene quando il server 1 si riavvia dopo la risoluzione del problema. SafeKit risincronizza automaticamente i file MariaDB e NFS, e copia solo i dati modificati sul server 2 durante l’interruzione. La reintegrazione **non interrompe il servizio**: il master e l’agent K3s continuano a funzionare sul server 2.


![Risincronizzazione automatica e failback in un cluster mirror K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit adatta il tempo di ripristino al modo in cui il server è stato arrestato:

  * **Arresto pulito:** se SafeKit è stato arrestato normalmente sul server 1, vengono risincronizzate solo le zone modificate all’interno dei file, grazie alle **bitmap di tracciamento delle modifiche**. La reintegrazione è molto rapida.
  * **Crash del sistema (ad esempio un’interruzione di corrente):** se il server 1 si è arrestato in modo anomalo, per sicurezza le bitmap non vengono usate. SafeKit risincronizza tutti i file modificati dopo l’ultimo punto di sincronizzazione, il che garantisce la **piena integrità dei dati**.


### Passo 4: alta disponibilità e distribuzione del carico ripristinate {#step-4-restoring-high-availability-and-load-distribution}

Dopo la reintegrazione, il cluster è di nuovo in **modalità mirror completa**, come al passo 1. L’alta disponibilità è ripristinata: **MariaDB** e **NFS** restano attivi sul server 2, e SafeKit replica in tempo reale tutte le modifiche dei file sul server 1.


![Ritorno al funzionamento normale in un cluster mirror Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


Il **master K3s** e l’**agent K3s** si riavviano automaticamente sul server 1. Lo scheduler di Kubernetes vede di nuovo il server 1 come un nodo sano e può spostarvi dei pod per distribuire il carico su entrambi i server.

Se l’amministratore vuole che MariaDB e NFS tornino sul server 1 (il suo ruolo PRIM originale), può avviare manualmente uno **switchover** dalla console web al momento opportuno, oppure automatizzarlo nella configurazione.

## Come funziona il modulo k3s.safe {#k3s-safe-module}

Il modulo **k3s.safe** è una configurazione SafeKit pronta all’uso per un cluster K3s a 2 nodi su Linux. Lo script `k3sconfig.sh`, fornito con il modulo, installa MariaDB, il server NFS, SafeKit e K3s su due nodi Ubuntu 24.04 e configura il modulo.

| Impostazione | Valore in k3s.safe |
|---|---|
| `VIRTUALIP` | L’indirizzo IP virtuale del cluster. MariaDB e il server NFS sono in ascolto su questo indirizzo, e i client raggiungono i servizi K3s tramite questo indirizzo. |
| Datastore K3s | K3s memorizza lo stato del cluster in **MariaDB** (datastore esterno) invece che in etcd. SafeKit replica `/var/lib/mysql` e monitora il processo `mariadbd` (macro `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` per impostazione predefinita. Contiene un unico file, `replicatedVolume`, formattato come file system XFS. SafeKit replica questa cartella. |
| `NFSPROVDIR` | `/var/SKexported-storage` per impostazione predefinita. Il nodo primario monta il file del volume replicato su questa cartella e lo esporta via NFS. |
| Volumi persistenti | Il chart Helm `nfs-subdir-external-provisioner` crea i volumi persistenti (PV) dei pod su questa condivisione NFS, con la storage class `nfs-client`. |

Cosa fanno gli script del modulo:

  * **Sul nodo primario (`start_prim`):** avvia MariaDB sull’IP virtuale, monta il volume replicato, avvia il server NFS ed esporta la condivisione, poi avvia K3s e rende il nodo di nuovo disponibile per i pod (`kubectl uncordon`).
  * **Sul nodo secondario (`start_second`):** avvia K3s e rende il nodo disponibile per i pod. Entrambi i nodi eseguono pod.
  * **All’arresto (`stop_prim`):** svuota il nodo (`kubectl drain`), arresta K3s, arresta il server NFS e smonta il volume, poi arresta MariaDB.

Gli script sono modificabili dalla console web se la vostra installazione richiede altre azioni.

### Proteggere le applicazioni eseguite in K3s {#k3s-application-checkers}

Distribuite le vostre applicazioni con i consueti strumenti Kubernetes (Helm, YAML). Usate la storage class `nfs-client` per i loro volumi persistenti: i loro dati sono così replicati da SafeKit. Il bilanciatore di carico dei servizi di K3s (Klipper) è in ascolto sull’indirizzo IP virtuale, quindi dopo un failover gli utenti raggiungono le applicazioni su `http://<virtual-ip>:<port>`.

  * **Probe di Kubernetes:** K3s riavvia un pod guasto grazie alle sue liveness probe, su uno qualsiasi dei due nodi.
  * **Checker SafeKit:** aggiungete un checker TCP sull’indirizzo IP virtuale e sulla porta di un servizio critico, oppure un checker personalizzato: uno script che testa l’applicazione, ad esempio con una richiesta HTTP. Quando un checker rileva un guasto, SafeKit riavvia il modulo sullo stesso nodo o ne esegue il failover sull’altro nodo.

## Confronto: SafeKit e lo stack K3s standard (MetalLB e Longhorn) {#safekit-k3s-ha-comparison}

**Confronto: SafeKit e lo stack open source standard (MetalLB + Longhorn)**

Caratteristica | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes standard)  
---|---|---  
Architettura | Tutto in uno: rete, replica e failover in un unico pacchetto. | Stack da costruire da soli: diversi pacchetti separati (CNI, CSI, bilanciatore di carico).  
Hardware | Vera HA a 2 nodi: ridondanza completa senza un terzo nodo witness. | 3 nodi server con etcd integrato, oppure 2 nodi server con un datastore esterno che deve essere a sua volta ad alta disponibilità. Longhorn mantiene 3 repliche per impostazione predefinita.  
Rete (VIP) | Nativa: l’IP virtuale è gestito dal sistema operativo, in modo trasparente per K3s. | Complessa: MetalLB va installato con una configurazione L2 o BGP, con pod speaker che usano CPU e RAM su ogni nodo.  
Storage | Replica sincrona a livello di byte: replica in tempo reale delle cartelle esistenti, su dischi di sistema standard, con basso overhead di CPU e di rete. | Livello di blocco: storage a blocchi distribuito (Longhorn) con pod di storage, che usano più risorse.  
Failover | Indipendente: SafeKit funziona fuori dal runtime dei container. Monitora direttamente il sistema operativo e l’hardware, quindi il failover funziona anche se il control plane di Kubernetes o il motore dei container si blocca. | Dipende dal rilevamento dei nodi da parte di Kubernetes: un nodo guasto diventa NotReady dopo circa 1 minuto e i pod con un volume Longhorn si riavviano su un altro nodo dopo circa 5-7 minuti, con l’impostazione Longhorn "Pod Deletion Policy When Node is Down" o con un’eliminazione forzata manuale.  
Amministrazione | Semplice: un’unica console web, nessun esperto Kubernetes necessario. | Specialistica: richiede una buona conoscenza di YAML, Helm e dei controller Kubernetes.  
  
**In sintesi**, uno stack standard (MetalLB + Longhorn) è modulare e adatto agli esperti di Kubernetes, ma il failover di rete e storage dipende dal rilevamento dei nodi da parte di Kubernetes. **SafeKit** funziona come un livello indipendente, al di fuori di Kubernetes: rileva un nodo guasto con i propri heartbeat e sposta l’IP virtuale, MariaDB e lo storage NFS sull’altro nodo. Il ripristino è automatico e i dati restano coerenti, senza quorum a 3 nodi e senza configurazioni complesse.

Anche SafeKit ha dei limiti: il cluster ha solo 2 nodi e i volumi persistenti sono serviti via NFS dal nodo primario, quindi i pod del nodo secondario vi accedono attraverso la rete.

Kubernetes è un marchio registrato di The Linux Foundation.

## Quando SafeKit non è la scelta giusta per K3s {#safekit-ha-limitations}

  * **Vi servono più di due nodi o un cluster di grandi dimensioni:** usate K3s con etcd integrato su tre nodi server, oppure con un datastore esterno ad alta disponibilità, e uno storage distribuito come Longhorn.
  * **I pod richiedono uno storage molto veloce:** i volumi persistenti sono serviti via NFS dal nodo primario. I pod del nodo secondario vi accedono attraverso la rete. Per i database con un uso intensivo di I/O, valutate un modulo a livello applicativo, ad esempio il modulo [PostgreSQL](/it/solutions/postgresql-high-availability-synchronous-replication-failover/) o [MySQL](/it/solutions/mysql-high-availability-synchronous-replication-failover/) al di fuori di Kubernetes.
  * **I due siti sono molto distanti:** la replica sincrona richiede una bassa latenza, in genere un tempo di andata e ritorno inferiore a 5 ms. Con una latenza elevata, usate una replica asincrona.
  * **I volumi sono molto grandi:** dopo un guasto, la risincronizzazione richiede circa 3 ore per TB su una rete a 1 Gb/s e circa 1 ora per TB a 10 Gb/s. Poiché i volumi persistenti si trovano in un unico file di volume, il numero di file nei pod non ha alcun impatto.
  * **La vostra distribuzione Linux non è Ubuntu 24.04:** `k3sconfig.sh` è scritto per Ubuntu 24.04. Su un’altra distribuzione, adattate i nomi dei pacchetti e i percorsi nello script.

Tutti i limiti sono descritti nella [guida all’installazione rapida di Kubernetes K3s](/it/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

## FAQ: come implementa SafeKit un cluster ad alta disponibilità Kubernetes K3s? {#safekit-mirror-k3s-cluster}

### Come implementare l’alta disponibilità per un cluster Kubernetes K3s a 2 nodi? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Usate il **modulo mirror SafeKit k3s.safe**. Distribuite un ambiente ridondante senza storage NFS esterno, senza database di configurazione esterno e senza competenze Kubernetes.

### Perché usare K3s per l’edge computing e l’IoT? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) è il motore Kubernetes preferito per l’**IoT e l’edge computing**. È una distribuzione leggera e certificata, pensata per ambienti con risorse limitate. È più semplice da gestire rispetto a Kubernetes standard e resta pienamente compatibile.

### Quali sono le principali funzionalità del modulo mirror k3s.safe? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

Il modulo k3s.safe fornisce uno stack HA completo per K3s:

  * **Due nodi attivi:** 2 master/agent K3s funzionano contemporaneamente e ospitano i pod.
  * **Replica del database:** replica in tempo reale del database di configurazione MariaDB tra i nodi.
  * **Storage persistente:** replica dei volumi persistenti tramite un provisioner dinamico NFS integrato (nfs-client).
  * **Continuità di rete:** un indirizzo IP virtuale offre ai client un accesso trasparente.
  * **Ripristino automatico:** failover e failback automatici.

### Serve un terzo nodo per il quorum? {#k3s-no-third-node}

No. K3s usa MariaDB come datastore invece di etcd integrato, quindi non ha bisogno di un quorum etcd a 3 nodi. SafeKit replica MariaDB tra i due nodi e risolve l’isolamento di rete con il suo checker split-brain. Potete aggiungere un checker split-brain che esegue il ping di un elemento affidabile della rete, come un router.

### Cosa succede ai pod del nodo guasto? {#k3s-pods-after-failover}

Il server K3s sul nodo rimanente continua a funzionare, perché dopo il failover il suo datastore e i volumi persistenti si trovano già su questo nodo. Ripianifica i pod del nodo guasto. Quando diventa primario, il modulo rimuove l’altro nodo dal cluster, così Kubernetes non attende il timeout del nodo.

### Quale storage class devono usare le mie applicazioni? {#k3s-storage-class}

La storage class `nfs-client`, creata dal chart nfs-subdir-external-provisioner. I volumi creati con un’altra storage class, ad esempio con il provisioner local-path di K3s, si trovano sul disco locale di un solo nodo e non sono replicati.

### Esiste una soluzione più semplice senza Kubernetes? {#k3s-simpler-without-kubernetes}

Sì. Se non vi servono l’API Kubernetes, i chart Helm o la pianificazione automatica, eseguite i vostri container direttamente con [Docker](/it/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) o [Podman](/it/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) e il modulo generico mirror.safe. Distribuite un modulo per ogni container o gruppo di container, con il proprio indirizzo IP virtuale e i propri volumi replicati. Alcuni container sono eseguiti sul server 1 e altri sul server 2, quindi entrambi i server sono attivi (active-active). Ogni modulo esegue il failover sull’altro server in modo indipendente. Non c’è nessun control plane Kubernetes, nessun datastore e nessun livello NFS da gestire. In cambio, scegliete voi quale server esegue ogni container: non c’è pianificazione né scalabilità automatica.

## Pagine correlate {#related-pages}

  * [Guida all’installazione rapida: Kubernetes K3s (k3s.safe)](/it/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Alta disponibilità per Docker](/it/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Alta disponibilità per Podman](/it/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Architettura del cluster mirror: replica in tempo reale e failover](/it/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilità per KVM](/it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Tutte le soluzioni di alta disponibilità SafeKit](/it/solutions/)

{{%  insert-safekit-4-buttons-it  %}}
