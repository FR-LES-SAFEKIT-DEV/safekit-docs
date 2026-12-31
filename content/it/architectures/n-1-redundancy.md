---
title: "Ridondanza N-1: un backup per N server"
canonical: "https://safekit.eviden.com/it/architectures/n-1-redundancy/"
description: "Ridondanza N-1 con SafeKit: N applicazioni su N+1 server condividono un unico server di backup, con replica in tempo reale e failover automatico, senza SAN."
category: "architectures"
lang: "it"
topics: "Alta disponibilità con replica dei dati e failover delle applicazioni da N server a 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 41 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "Ridondanza N-1 con SafeKit: tre server primari replicano le proprie applicazioni su un unico server di backup"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Ridondanza N-1: un backup per N server {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

Ridondanza N-1 con SafeKit: N applicazioni su N+1 server condividono un unico server di backup, con replica in tempo reale e failover automatico, senza SAN.

</div>

![Ridondanza N-1 con SafeKit: tre server primari replicano le proprie applicazioni su un unico server di backup](/images/en/safekit-n-1-redundancy.webp)

</div>

## Alta disponibilità con replica dei dati e failover delle applicazioni da N server a 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### Ridondanza N-1 {#n-1-redundancy}


![Cluster di ridondanza N-1 con SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### Come funziona la ridondanza N-1? {#how-the-n-1-redundancy-works}

SafeKit fornisce un semplice cluster di ridondanza N-1: N applicazioni vengono eseguite su N server primari e un singolo server di backup subentra in caso di guasto. In un cluster di ridondanza N-1 SafeKit, ogni applicazione funziona sulle proprie directory replicate.

A differenza di un [cluster attivo-attivo](</it/architectures/active-active-cluster-real-time-replication/>), quando un server primario si guasta, il server di backup non deve gestire un carico di lavoro doppio.

Questo presuppone che solo un server primario si guasti alla volta nel cluster di ridondanza N-1. La soluzione può anche gestire più guasti del server primario contemporaneamente. In questo caso, il singolo server di backup esegue il carico di lavoro combinato di tutti i server guasti.

### Come implementare la ridondanza N-1? {#how-to-implement-n-1-redundancy}

Per configurare un cluster di ridondanza N-1 SafeKit, è sufficiente distribuire N moduli mirror su N+1 server.

Note:

  * Tutte le applicazioni (Appli1, Appli2, Appli3) devono essere installate sul server di backup per il failover dell’applicazione.
  * Ogni modulo mirror ha il proprio indirizzo IP virtuale, le proprie directory di file replicate e i propri script di ripristino.



### Perché la ridondanza N-1 è particolarmente adatta a macchine virtuali e container? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

La ridondanza N-1 è particolarmente adatta alle applicazioni eseguite in macchine virtuali Hyper-V o KVM, o in container Docker o Podman. Dopo un failover, applicazioni provenienti da server primari diversi vengono eseguite sullo stesso server di backup. Isolata nella propria macchina virtuale o nel proprio container, ogni applicazione non può interferire con le altre: nessun conflitto di porte, file, librerie, versioni o impostazioni di sistema.

Soluzioni SafeKit per questi ambienti:

  * [Alta disponibilità Hyper-V](</it/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilità KVM](</it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilità Docker](</it/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilità Podman](</it/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}