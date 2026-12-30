---
title: "Bilanciamento del carico Microsoft NLB e alternativa SafeKit"
canonical: "https://safekit.eviden.com/it/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB è deprecato: SafeKit a confronto con SLB, HAProxy, NGINX, Keepalived e bilanciatori di carico hardware, senza impostazioni sugli switch."
category: "best-practises"
lang: "it"
topics: "Modalità multicast di Microsoft NLB, Multicast di Microsoft NLB con IGMP, Modalità unicast di Microsoft NLB, Alternativa con SafeKit, Confronto delle soluzioni di bilanciamento del carico, Come funziona il cluster farm SafeKit per Windows?, FAQ: alternative a Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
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
schemaFaq: [{"question": "Microsoft NLB è deprecato: quali sono le alternative?", "answer": "**Microsoft suggerisce Software Load Balancer (SLB), che richiede un’infrastruttura Software Defined Networking (SDN).** NLB è deprecato in Windows Server: è ancora incluso e supportato, ma non viene più sviluppato e potrebbe essere rimosso in una versione futura. Altre alternative collocano un livello di bilanciamento del carico dedicato davanti ai server: reverse proxy HAProxy o NGINX o Linux Virtual Server, con Keepalived per l’indirizzo IP virtuale, bilanciatori di carico hardware o bilanciatori di carico cloud. SafeKit mantiene l’architettura di NLB: filtri di rete sui server applicativi condividono il traffico di un indirizzo IP virtuale, senza server di bilanciamento del carico aggiuntivi e senza configurazioni particolari di switch o router sulla stessa rete di livello 2 e subnet IP. SafeKit funziona su Windows e Linux e riavvia anche l’applicazione quando rileva un guasto."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Bilanciamento del carico Microsoft NLB e alternativa SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Il bilanciamento Microsoft NLB può richiedere impostazioni speciali di switch o router. SafeKit non ne richiede sulla stessa rete di livello 2 e sottorete IP. Con SafeKit, come con Microsoft NLB, sono i server applicativi stessi a condividere il traffico dell’indirizzo IP virtuale: non è necessario alcun server di bilanciamento del carico aggiuntivo.

</div>

![Microsoft NLB richiede un amministratore di rete per configurare il router, mentre il cluster farm SafeKit distribuisce il traffico su tre server senza configurazione di rete](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Requisiti di configurazione di rete di Microsoft NLB a confronto con il bilanciamento del carico SafeKit sulla stessa rete di livello 2](/images/it/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) distribuisce il traffico in ingresso tra server Windows tramite un indirizzo IP virtuale condiviso. Supporta tre modalità operative: **unicast**, **multicast** e **multicast con IGMP**. Ogni modalità ha requisiti di rete diversi, sia per i server fisici sia per quelli virtuali. A seconda della modalità e dell’infrastruttura di rete, NLB richiede una configurazione speciale di switch o router. SafeKit, invece, non richiede alcuna configurazione speciale di switch o router, purché tutti i server del cluster condividano la stessa rete di livello 2 e sottorete IP.

Microsoft non sviluppa più NLB: la funzionalità è elencata come deprecata in [Funzionalità rimosse o non più sviluppate in Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>), con Software Load Balancer (SLB) per il Software Defined Networking (SDN) come alternativa suggerita. Una funzionalità deprecata è ancora inclusa in Windows Server ed è ancora supportata, ma potrebbe essere rimossa in una versione futura.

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

## Confronto delle soluzioni di bilanciamento del carico {#load-balancing-solutions-compared}

Microsoft NLB e SafeKit bilanciano il carico sui server applicativi stessi. Le altre soluzioni utilizzano un livello di bilanciamento del carico dedicato davanti ai server applicativi:

| Soluzione | Architettura | Requisiti principali |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Filtro di rete su ogni server applicativo, solo Windows | Impostazioni di switch o router a seconda della modalità: voci ARP e di inoltro MAC statiche, IGMP snooping o flooding unicast. Deprecato in Windows Server |
| Cluster farm SafeKit | Filtro di rete su ogni server applicativo, Windows e Linux | Server sulla stessa rete di livello 2 e subnet IP, senza configurazioni particolari di switch o router |
| Microsoft Software Load Balancer (SLB) | Macchine virtuali multiplexer (MUX) ricevono il traffico dell’indirizzo IP virtuale | Infrastruttura SDN con Network Controller e router che apprendono gli indirizzi IP virtuali dai MUX tramite BGP |
| HAProxy o NGINX con Keepalived | Server reverse proxy davanti ai server applicativi | In genere due server di bilanciamento del carico aggiuntivi. Keepalived (VRRP) sposta l’indirizzo IP virtuale tra di essi |
| Linux Virtual Server (LVS/IPVS) con Keepalived | Bilanciamento del carico di livello 4 nel kernel Linux di server director | In genere due server director, con Keepalived (VRRP) per l’indirizzo IP virtuale |
| Bilanciatori di carico hardware come F5 BIG-IP, NetScaler ADC o Kemp LoadMaster | Appliance dedicate, in genere distribuite in coppie ridondanti | Vedere [Clustering software vs. clustering hardware](</it/best-practises/clustering-software-vs-hardware-clustering/>) |
| Bilanciatori di carico cloud come Azure Load Balancer o AWS Network Load Balancer | Servizio gestito del provider cloud | Disponibili solo sulla piattaforma cloud corrispondente |


{{%  insert-safekit-farm-it app="Windows"  %}}

## FAQ: alternative a Microsoft NLB {#faq-microsoft-nlb-alternatives}

### Microsoft NLB è deprecato: quali sono le alternative? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft suggerisce Software Load Balancer (SLB), che richiede un’infrastruttura Software Defined Networking (SDN).** NLB è deprecato in Windows Server: è ancora incluso e supportato, ma non viene più sviluppato e potrebbe essere rimosso in una versione futura. Altre alternative collocano un livello di bilanciamento del carico dedicato davanti ai server: reverse proxy HAProxy o NGINX o Linux Virtual Server, con Keepalived per l’indirizzo IP virtuale, bilanciatori di carico hardware o bilanciatori di carico cloud. SafeKit mantiene l’architettura di NLB: filtri di rete sui server applicativi condividono il traffico di un indirizzo IP virtuale, senza server di bilanciamento del carico aggiuntivi e senza configurazioni particolari di switch o router sulla stessa rete di livello 2 e subnet IP. SafeKit funziona su Windows e Linux e riavvia anche l’applicazione quando rileva un guasto.

Microsoft, Windows Server e Azure sono marchi di Microsoft Corporation. HAProxy è un marchio di HAProxy Technologies, LLC. F5, BIG-IP e NGINX sono marchi di F5, Inc. NetScaler è un marchio di Cloud Software Group, Inc. Progress, Kemp e LoadMaster sono marchi di Progress Software Corporation. AWS è un marchio di Amazon.com, Inc. o delle sue affiliate.

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}