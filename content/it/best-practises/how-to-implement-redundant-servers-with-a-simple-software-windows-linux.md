---
title: "Come creare server ridondanti solo via software"
canonical: "https://safekit.eviden.com/it/best-practises/how-to-implement-redundant-servers-with-a-simple-software-windows-linux/"
description: "Come realizzare server ridondanti solo via software: SafeKit offre replica in tempo reale e failover automatico su Windows e Linux, senza disco condiviso."
category: "best-practises"
lang: "it"
topics: "Come implementare server ridondanti attivi/passivi con replica in tempo reale e failover?, Come implementare server ridondanti attivi/attivi con bilanciamento del carico di rete e failover?"
hashpart: "how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover, how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover"
translation: "translate_md 2026-11-19.2 | glossaire 2026-11-19.30 | Translation LLM | 41 expressions"
image: "/images/en/safekit-how-to-implement-redundant-servers.jpg"
display_image: "/images/en/safekit-how-to-implement-redundant-servers.webp"
image_alt: "Due server ridondanti protetti dal software SafeKit con replica in tempo reale e failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Come creare server ridondanti solo via software {#how-to-set-up-redundant-servers-with-software-only}

<div class="hero">

<div class="hero-copy">

Come realizzare server ridondanti solo via software: SafeKit offre replica in tempo reale e failover automatico su Windows e Linux, senza disco condiviso.

</div>

![Due server ridondanti protetti dal software SafeKit con replica in tempo reale e failover](/images/en/safekit-how-to-implement-redundant-servers.webp)

</div>

![Server ridondanti con SafeKit su Windows e Linux: replica e failover attivo/passivo oppure bilanciamento delle sessioni TCP attivo/attivo](/images/it/redundant-servers-with-software-only.svg "w:728")

## Come implementare server ridondanti attivi/passivi con replica in tempo reale e failover? {#how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover}

### Il cluster mirror SafeKit {#the-safekit-mirror-cluster}

In un cluster mirror, il software SafeKit è installato su due server. I server possono essere fisici o virtuali. Eseguono Windows o Linux, on-premise o nel cloud. Il server primario è il server attivo. Esegue l’applicazione critica. Il server secondario è un server ridondante passivo. Riceve in tempo reale tutte le modifiche apportate dall’applicazione ai suoi file. I client si connettono a un [indirizzo IP virtuale](</it/best-practises/how-a-virtual-ip-address-works/#virtual-ip-same-subnet-failover>). Se il server primario si guasta, SafeKit riavvia automaticamente l’applicazione critica sul server secondario. Questo server diventa primario e assume l’indirizzo IP virtuale. Quando il server guasto si riavvia, SafeKit risincronizza automaticamente i suoi dati. Questo server diventa quindi il server ridondante passivo, nello stato secondario.

## Come implementare server ridondanti attivi/attivi con bilanciamento del carico di rete e failover? {#how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover}

### Il cluster <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#the-safekit-farm-cluster}

In un cluster <span class="notranslate farm-term" translate="no">farm</span>, il software SafeKit viene installato su più server ridondanti. I server eseguono Windows o Linux, in locale o nel cloud. Tutti i server ridondanti sono attivi. Eseguono la stessa applicazione front-end critica. I client si connettono a un [indirizzo IP virtuale](</it/best-practises/how-a-virtual-ip-address-works/#vip-load-balancing-same-subnet>). Le sessioni TCP sono bilanciate tra tutti i server ridondanti. Se un server si guasta, SafeKit riconfigura automaticamente il bilanciamento del carico delle sessioni TCP tra i server attivi rimanenti. Quando il server guasto si riavvia, SafeKit lo reintegra automaticamente come server ridondante attivo. Questo server riceve quindi nuove sessioni TCP.


{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}