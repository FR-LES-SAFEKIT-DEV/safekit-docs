---
title: "Alta disponibilità Podman senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Alta disponibilità di Podman con SafeKit: un’alternativa semplice a Kubernetes, con replica sincrona, failover e active-active su 2 server."
category: "solutions"
lang: "it"
topics: "Come funziona il cluster mirror SafeKit senza SAN con Podman, Come funziona il cluster mirror SafeKit per Podman?, Limiti dell’alta disponibilità di SafeKit, Confronto: SafeKit e gli orchestratori di container (Kubernetes/Docker Swarm/Nomad), Confronto: cluster SafeKit senza SAN e HA Podman tradizionale, Confronto: SafeKit e HA Linux open source (Pacemaker/Corosync/DRBD), Riepilogo dell’alta disponibilità Podman, FAQ: come implementa SafeKit l’alta disponibilità per Podman?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Alta disponibilità Podman senza perdita di dati {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilità di Podman con SafeKit: un’alternativa semplice a Kubernetes, con replica sincrona, failover e active-active su 2 server.

</div>

![Alta disponibilità dei container con SafeKit: container replicati in tempo reale tra due server con failover automatico](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Cluster Podman active-active SafeKit: il container 1 è primario sul server 1 e il container 2 sul server 2, ciascuno replicato in tempo reale sull’altro server](/images/it/safekit-podman-active-active-720-720.svg "w:512")

**Alta disponibilità per i container Podman con l’architettura senza SAN di SafeKit.**

Puoi eseguire più container nello stesso cluster a 2 nodi. Distribuisci il modulo **mirror.safe** più volte con nomi diversi, un modulo per ogni container o gruppo di container. Ogni modulo ha il proprio indirizzo IP virtuale, le proprie directory replicate e i propri script di riavvio.

Ogni modulo replica i dati del proprio container in tempo reale ed esegue il failover in modo indipendente. Il container 1 può essere eseguito sul server 1 mentre il container 2 è eseguito sul server 2: entrambi i server sono attivi e si dividono il carico. Si tratta di un **cluster active-active**. Se un server si guasta, l’altro server esegue tutti i container.

Con la console web di SafeKit puoi spostare ogni modulo da un server all’altro per bilanciare il carico. Dimensiona ogni server in modo che possa eseguire da solo tutti i container dopo un failover. Un cluster può eseguire fino a 32 moduli mirror.

È un’alternativa semplice a **Kubernetes** per i siti con due server. Ha limiti chiari: la ripartizione del carico è statica (decidi tu quale server esegue ogni container), il cluster ha solo 2 nodi e non c’è pianificazione né scalabilità automatica dei container. In cambio, è molto più semplice da distribuire e da gestire: nessun control plane, nessun quorum etcd a 3 nodi e nessun Ingress o livello di storage distribuito da gestire. Se ti serve Kubernetes su due server, consulta [alta disponibilità di Kubernetes K3s con soli due nodi](</it/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Come funziona il cluster mirror SafeKit senza SAN con Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit è una soluzione di alta disponibilità semplice per i container. È pensata per le organizzazioni che trovano **Kubernetes** troppo pesante o troppo complesso per carichi di lavoro locali o edge.

**SafeKit** fornisce un **cluster di alta disponibilità a 2 nodi per Podman** su Linux, in un unico software. Sostituisce il complesso stack HA Linux che dovete costruire da soli: **Corosync** per l’appartenenza dei nodi, **Pacemaker** per la gestione delle risorse e **DRBD** per la replica a livello di blocco.

SafeKit utilizza la replica sincrona in tempo reale e un **indirizzo IP virtuale commutato automaticamente**. Il risultato è un **cluster senza SAN**: non serve alcuno storage condiviso costoso. I client si riconnettono in modo trasparente, il failover è rapido e automatico e **non c’è perdita di dati (RPO=0)**.

  * ✅ **Alternativa a Kubernetes:** alta disponibilità per i container senza la rete (Ingress, bilanciatori di carico) e l’orchestrazione di Kubernetes.
  * ✅ **Architettura semplice:** un unico software sostituisce Corosync, Pacemaker e DRBD.
  * ✅ **Nessuno storage condiviso:** architettura senza SAN con dischi locali e replica a livello di byte.
  * ✅ **Failover automatico dell’IP virtuale (VIP):** i client si riconnettono in modo trasparente dopo un failover.
  * ✅ **Replica sincrona:** nessuna perdita di dati (RPO=0) tra i due nodi.
  * ✅ **Failover e failback automatici:** l’applicazione si riavvia rapidamente sull’altro nodo, senza script manuali.



<a class="btn-quick-install" href="/it/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Guida di installazione rapida HA per Podman ></a>

{{%  insert-safekit-mirror-it app="Podman"  %}}

{{%  insert-safekit-usage-it  %}}
 

## Confronto: SafeKit e gli orchestratori di container (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterio | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Numero minimo di nodi per l’HA | 2 | 3 nodi del control plane (quorum etcd) | 3 manager (quorum Raft) | 3 server (quorum Raft)  
Replica dei dati persistenti | Integrata: replica sincrona | Livello di storage separato: SAN/NAS o storage distribuito (CSI) | Storage esterno (plugin di volume o CSI) | Storage esterno (plugin CSI)  
Ripartizione del carico | Statica: scegli tu il server di ogni container | Pianificazione e scalabilità automatiche | Pianificazione automatica dei servizi replicati | Pianificazione automatica  
Distribuzione e gestione | Semplice: un solo prodotto e una console web | Complessa: control plane, rete e storage da gestire | Più semplice di Kubernetes | Più semplice di Kubernetes  

Kubernetes è un marchio registrato di The Linux Foundation. Docker e Docker Swarm sono marchi di Docker, Inc. HashiCorp e Nomad sono marchi di HashiCorp, Inc. DRBD è un marchio registrato di LINBIT.

## Confronto: cluster SafeKit senza SAN e HA Podman tradizionale {#safekit-podman-comparison}

Caratteristica | HA tradizionale (Kubernetes / storage condiviso) | SafeKit (mirror senza SAN)  
---|---|---  
Architettura di storage | Richiede un costoso **SAN o NAS** (disco condiviso) | Shared-nothing: solo dischi locali  
Tipo di replica | Spesso a livello di blocco (complessa da configurare) | Replica dei file a livello di byte (trasparente)  
Coerenza dei dati | Dipende dall’affidabilità dello storage esterno | Replica sincrona (RPO=0)  
Configurazione di rete | Complessa (bilanciatori di carico, Ingress, ecc.) | Failover automatico dell’IP virtuale (VIP)  
Competenze richieste | Esperto (specialisti Kubernetes e clustering) | Semplice: nessuna competenza particolare  
Failback | Risincronizzazione manuale o complessa | Risincronizzazione automatica dei dati modificati  
  
## Confronto: SafeKit e HA Linux open source (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Caratteristica | Stack HA Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror senza SAN)  
---|---|---  
Architettura | Modulare: 3 o più strumenti distinti e moduli del kernel da gestire. | Tutto in uno: un unico software per replica e failover.  
Livello di replica | Livello di blocco (DRBD): replica l’intera partizione o l’intero volume del disco. | Livello di byte (SafeKit): replica solo i dati modificati all’interno dei file.  
Configurazione | Complessa: servono competenze sulla riga di comando per programmare i vincoli di ordine (IP virtuale, mount), gli script di ripristino e le regole di quorum/fencing. | Semplice: console web e moduli applicativi pronti all’uso.  
Fencing (STONITH) | Obbligatorio per evitare la corruzione dei dati: STONITH (Shoot The Other Node In The Head) spegne o riavvia il server guasto tramite un dispositivo di fencing, ad esempio la scheda di gestione del server (IPMI/iDRAC/iLO), un watchdog con SBD o un’API cloud. | Software: [risoluzione dello split brain senza hardware aggiuntivo.](</it/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manuale e tecnico: rischio di divergenza dei dati o di split brain durante la risincronizzazione. | Automatico e trasparente: risincronizzazione in background e failback sicuro.  
Manutenzione | Servono competenze specialistiche per aggiornare e diagnosticare ogni componente. | Facile da mantenere per gli amministratori di sistema con la console web.  
  
## Riepilogo dell’alta disponibilità Podman {#podman-ha-summary-quick-installation-guide}

**SafeKit** fornisce un semplice **cluster HA a 2 nodi per Podman**. È un’**alternativa leggera a Kubernetes** per i carichi di lavoro critici. Sostituisce il complesso stack **Corosync, Pacemaker e DRBD** e non richiede un costoso storage condiviso **SAN/NAS**.

Con la **replica sincrona in tempo reale** e il **failover automatico dell’IP virtuale (VIP)**, SafeKit garantisce **nessuna perdita di dati (RPO=0)** e un ripristino trasparente dell’applicazione. È la soluzione giusta per le organizzazioni che hanno bisogno di **alta disponibilità senza SAN** con poca configurazione e amministrazione.

## FAQ: come implementa SafeKit l’alta disponibilità per Podman? {#how-safekit-implements-podman-ha}

### Come ottenere l’alta disponibilità per Podman su due server? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** fornisce alta disponibilità tra due server ridondanti, senza disco condiviso. Configurate la **replica in tempo reale** delle directory che contengono i dati persistenti dei container. Se un server si guasta, SafeKit esegue automaticamente il failover e riavvia i container sull’altro server in pochi secondi.

### Come funziona il failover di rete automatico per i container Podman? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit utilizza un **indirizzo IP virtuale (VIP) commutato automaticamente**. I client si connettono a questo unico indirizzo. Se il server primario si guasta, SafeKit sposta l’IP virtuale sull’altro server con un **ARP gratuito**. I client si riconnettono quindi in modo trasparente allo stesso indirizzo IP, sul server dove l’applicazione è stata riavviata.

### Che cos’è un cluster «senza SAN» per Podman? {#what-is-a-sanless-cluster-for-podman}

Un **cluster senza SAN** fornisce alta disponibilità senza una costosa storage area network (SAN) o un network attached storage (NAS). **SafeKit** utilizza la **replica sincrona** per copiare i dati tra i dischi locali dei due server. Lo storage condiviso non è più un single point of failure e il **recovery point objective (RPO) è zero**: nessun dato va perso durante un failover.

### È possibile configurare un cluster Podman senza competenze Kubernetes? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Sì. Questo articolo spiega come [configurare rapidamente un cluster Podman](</it/quick-install/safekit-quick-installation-guide-with-podman/>) senza competenze di clustering e senza Kubernetes. Gli **script di riavvio** di SafeKit avviano e arrestano automaticamente i container. Questa soluzione è molto più semplice da implementare e mantenere rispetto a Kubernetes.

### In cosa differisce la replica SafeKit dalle soluzioni a livello di blocco come DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

La maggior parte delle soluzioni senza SAN, come DRBD, utilizza la **replica a livello di blocco**. **SafeKit** utilizza la **replica a livello di file**. Questo è trasparente per l’applicazione: non è necessario spostare i dati su un nuovo volume di disco replicato. Basta configurare le cartelle esistenti dell’applicazione da replicare, anche sul **disco di sistema**. L’alta disponibilità viene implementata dove l’applicazione è già installata, senza riconfigurare i dischi e senza modificare l’applicazione.

### SafeKit può fornire alta disponibilità per altre applicazioni? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Sì. **SafeKit** è un software di alta disponibilità generico per **Windows e Linux**. Fornisce **replica in tempo reale e failover automatico** per qualsiasi directory, servizio o database. Supporta molte tecnologie: **macchine virtuali Hyper-V e KVM**, **Podman**, **K3s** e **applicazioni cloud**. SafeKit protegge i carichi di lavoro critici in qualsiasi ambiente IT, senza hardware speciale.

### Posso eseguire più container Podman in un cluster active-active? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Sì. Distribuisci un modulo **mirror.safe** per ogni container, con un nome diverso. Ogni modulo replica e riavvia il proprio container in modo indipendente, con il proprio indirizzo IP virtuale. Alcuni container sono eseguiti sul server 1 e altri sul server 2, quindi entrambi i server sono attivi. Con la console SafeKit puoi spostare ogni container da un server all’altro per bilanciare il carico.


{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}
