---
title: "Alta disponibilità per PostgreSQL senza perdita di dati"
canonical: "https://safekit.eviden.com/it/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilità PostgreSQL con SafeKit: cluster a due nodi con replica sincrona e failover automatico su Windows o Linux, senza SAN."
category: "solutions"
lang: "it"
topics: "Alta disponibilità SafeKit: i principali vantaggi, Come funziona il cluster mirror SafeKit per PostgreSQL?, Limiti dell’alta disponibilità di SafeKit, Confronto: SafeKit vs. altre soluzioni di clustering, Guida video: configurare un cluster mirror SafeKit, Come implementa SafeKit un cluster di alta disponibilità per PostgreSQL senza SAN?, Alta disponibilità nativa di PostgreSQL e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}]
schemaApplications: ["PostgreSQL"]
---

# Alta disponibilità per PostgreSQL senza perdita di dati {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit protegge PostgreSQL con un cluster Mirror a due server che utilizza replica sincrona e failover automatico, senza storage condiviso.

Se un server si guasta, SafeKit trasferisce l’indirizzo IP virtuale e riavvia PostgreSQL sull’altro server. La soluzione funziona su Windows e Linux.

</div>

![Alta disponibilità dei database con SafeKit: due server di database con replica sincrona e failover automatico, applicazioni connesse in basso](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-it app="PostgreSQL" guide="/it/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/it/safekit-postgresql-1024.svg"  %}}

## Alta disponibilità nativa di PostgreSQL e SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL offre opzioni native di alta disponibilità. Sono la scelta giusta in alcuni casi, ad esempio per avere repliche leggibili, più di due nodi o un failover molto rapido del database. **SafeKit** è più semplice quando si vuole un’unica soluzione a 2 nodi che protegga il database o l’applicazione insieme ai suoi file, con qualsiasi edizione e senza storage condiviso.

Soluzione | Failover automatico | Infrastruttura minima | Note  
---|---|---|---  
PostgreSQL streaming replication | No: manuale o con uno strumento esterno | 2 server | Solo il database  
Patroni | Sì | 2 server di database + cluster etcd a 3 nodi | Solo il database; diversi componenti (Patroni, etcd, proxy)  
SafeKit | Sì | 2 server | Esegue il failover dell’intera applicazione: il database, altri servizi applicativi e le relative cartelle di dati; tutte le edizioni  

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}