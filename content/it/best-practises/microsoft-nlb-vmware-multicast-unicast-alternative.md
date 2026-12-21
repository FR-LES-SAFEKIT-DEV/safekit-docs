---
title: "Bilanciamento del carico Microsoft NLB e alternativa SafeKit"
canonical: "https://safekit.eviden.com/it/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Il bilanciamento Microsoft NLB può richiedere impostazioni speciali di switch o router. SafeKit non ne richiede sulla stessa rete di livello 2 e sottorete IP."
category: "best-practises"
lang: "it"
topics: "Modalità multicast di Microsoft NLB, Multicast di Microsoft NLB con IGMP, Modalità unicast di Microsoft NLB, Alternativa con SafeKit, Come funziona il cluster farm SafeKit per Windows?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB richiede un amministratore di rete per configurare il router, mentre il cluster farm SafeKit distribuisce il traffico su tre server senza configurazione di rete"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Bilanciamento del carico Microsoft NLB e alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Il bilanciamento Microsoft NLB può richiedere impostazioni speciali di switch o router. SafeKit non ne richiede sulla stessa rete di livello 2 e sottorete IP.

</div>

![Microsoft NLB richiede un amministratore di rete per configurare il router, mentre il cluster farm SafeKit distribuisce il traffico su tre server senza configurazione di rete](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisiti di configurazione di rete di Microsoft NLB a confronto con il bilanciamento del carico SafeKit sulla stessa rete di livello 2](/images/it/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) distribuisce il traffico in ingresso tra server Windows tramite un indirizzo IP virtuale condiviso. Supporta tre modalità operative: **unicast**, **multicast** e **multicast con IGMP**. Ogni modalità ha requisiti di rete diversi, sia per i server fisici sia per quelli virtuali. A seconda della modalità e dell’infrastruttura di rete, NLB richiede una configurazione speciale di switch o router. SafeKit, invece, non richiede alcuna configurazione speciale di switch o router, purché tutti i server del cluster condividano la stessa rete di livello 2 e sottorete IP.

## Modalità multicast di Microsoft NLB {#microsoft-nlb-multicast-mode}

In modalità multicast, NLB associa l’indirizzo IP virtuale del cluster a un indirizzo MAC multicast. Ogni server conserva l’indirizzo MAC della propria scheda di rete.

L’infrastruttura di rete deve essere configurata per recapitare il traffico a ogni nodo del cluster:

  * **Voce ARP statica:** sul router o sullo switch di livello 3 che instrada il traffico verso l’indirizzo IP virtuale, associare tale indirizzo IP all’indirizzo MAC multicast di NLB.
  * **Voci statiche di inoltro MAC:** sugli switch, associare l’indirizzo MAC multicast alle porte che conducono ai nodi del cluster. Per i server virtuali, includere gli uplink degli hypervisor interessati.

Le voci ARP associano indirizzi IP a indirizzi MAC; le voci di inoltro MAC associano indirizzi MAC alle porte degli switch. Sono impostazioni diverse. Senza una configurazione adeguata, gli switch possono diffondere il traffico su porte non necessarie o scartare pacchetti.

## Multicast di Microsoft NLB con IGMP {#microsoft-nlb-igmp-multicast-mode}

In modalità multicast con IGMP, i nodi NLB annunciano l’appartenenza a un gruppo multicast. Gli switch con **IGMP snooping** possono utilizzare questi annunci per identificare le porte che necessitano del traffico del cluster, anziché basarsi su voci statiche di inoltro MAC configurate manualmente.

Questa modalità richiede apparecchiature di rete compatibili e un ambiente IGMP configurato correttamente. Non elimina automaticamente tutti i requisiti ARP o di routing: consultare le indicazioni del produttore di switch e router.

## Modalità unicast di Microsoft NLB {#microsoft-nlb-unicast-mode}

In modalità unicast, NLB sostituisce l’indirizzo MAC di ogni scheda di rete rivolta al cluster con un indirizzo MAC comune al cluster.

Questa modalità è semplice da configurare, ma gli switch non possono apprendere nel modo consueto un’unica porta di destinazione per il traffico del cluster. Possono quindi inoltrare tale traffico a più porte. Questo **unicast flooding** può consumare larghezza di banda al di fuori del cluster. Una VLAN dedicata può limitarne l’impatto.

Negli ambienti virtuali, anche lo switch virtuale deve supportare il comportamento degli indirizzi MAC richiesto da NLB. Le impostazioni aggiuntive dipendono dall’hypervisor; ad esempio, Hyper-V richiede lo spoofing degli indirizzi MAC per questa configurazione.

Per i requisiti delle tre modalità, consultare la documentazione Microsoft [Configurare l’infrastruttura di rete per supportare la modalità operativa NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternativa con SafeKit {#alternative-with-safekit}

SafeKit offre bilanciamento del carico di rete software e failover automatico tramite un [indirizzo IP virtuale](</it/best-practises/how-a-virtual-ip-address-works/>). L’applicazione viene eseguita su più server e i relativi filtri di rete distribuiscono le connessioni in ingresso.

A differenza della modalità multicast di Microsoft NLB, SafeKit non richiede configurazioni multicast né voci ARP statiche per il cluster. Ciò semplifica la distribuzione sulle infrastrutture fisiche e virtuali supportate.

SafeKit richiede che tutti i server del cluster si trovino sulla stessa rete di livello 2 e sottorete IP: una LAN o una VLAN estesa tra siti remoti. Non richiede alcuna configurazione speciale di switch o router.

Consultare [Testare l’indirizzo IP virtuale di un cluster farm SafeKit](</it/best-practises/test-load-balancing-vip-farm/>) per verificare la distribuzione delle connessioni e il reinstradamento dell’IP virtuale quando cambia il server di distribuzione.

{{%  insert-safekit-farm-it app="Windows"  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}