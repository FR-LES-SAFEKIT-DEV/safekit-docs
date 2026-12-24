---
title: "Installa SafeKit per il bilanciamento del carico di AWS (farm.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-in-aws-with-network-load-balancing-and-failover/"
description: "Guida passo passo: installa il modulo SafeKit farm.safe in AWS, dove verifica lo stato dell’applicazione per il bilanciatore del carico AWS e gestisce il failover."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per AWS, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/AWS, Installazione della soluzione SafeKit/AWS su Windows e Linux (farm.safe), Configurazione passo-passo della soluzione SafeKit/AWS, Dimostrazione della soluzione farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--aws-solution, installation-of-the-safekit--aws-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--aws-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Alta disponibilità cloud con SafeKit: due server in due zone di disponibilità cloud con replica in tempo reale e failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Installa SafeKit per il bilanciamento del carico di AWS (farm.safe) {#install-safekit-for-aws-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit farm.safe in AWS, dove verifica lo stato dell’applicazione per il bilanciatore del carico AWS e gestisce il failover.

Segui i passaggi seguenti per configurare SafeKit nel tuo ambiente cloud.

</div>

![Alta disponibilità cloud con SafeKit: due server in due zone di disponibilità cloud con replica in tempo reale e failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Installa SafeKit per il bilanciamento del carico di AWS (farm.safe)](/images/it/safekit-farm-aws-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-it app="AWS" mod="farm"  %}}
 

## Panoramica della soluzione SafeKit/AWS {#overview-of-the-safekit--aws-solution}

La soluzione è descritta qui: **💡 [SafeKit: cluster <span class="notranslate farm-term" translate="no">farm</span> bilanciamento del carico e di alta disponibilità delle applicazioni Amazon AWS](</it/solutions/aws-load-balancing-cluster-failover/>)**.

## Installazione della soluzione SafeKit/AWS su Windows e Linux (farm.safe) {#installation-of-the-safekit--aws-solution-on-windows-and-linux-farmsafe}

### Configurazione del bilanciatore del carico Amazon AWS {#configuration-of-the-amazon-aws-load-balancer}

Il bilanciatore del carico deve essere configurato con un indirizzo IP virtuale.  
Inoltre, il bilanciatore del carico deve essere configurato per inviare periodicamente pacchetti di stato ai nodi.  
A tale scopo, SafeKit fornisce un controllo dello stato di salute che viene eseguito all’interno dei nodi e che

  * restituisce OK quando lo stato del modulo <span class="notranslate farm-term" translate="no">farm</span> è UP (verde)
  * restituisce NOT FOUND in tutti gli altri stati


È necessario configurare il bilanciatore del carico Amazon AWS con:

  * Protocollo HTTP
  * porta 9010, la porta del server web SafeKit
  * URL /var/modules/farm/ready.txt (se <span class="notranslate farm-term" translate="no">farm</span> è il nome del modulo che verrà distribuito in seguito)


Per maggiori informazioni, consultare [la configurazione del bilanciatore del carico Amazon AWS](<https://aws.amazon.com/elasticloadbalancing/>).


⚠️ Non configurare un indirizzo IP virtuale e le regole di bilanciamento del carico al passaggio 4 nella configurazione dettagliata riportata di seguito. L’indirizzo IP virtuale e le regole di bilanciamento del carico sono già impostati nel bilanciatore del carico Amazon AWS. L’impostazione di un IP virtuale e delle regole di bilanciamento del carico al passaggio 4 è utile solo per la configurazione on-premise.

### Configurazione della sicurezza di rete Amazon AWS {#configuration-of-the-amazon-aws-network-security}

La sicurezza della rete deve essere configurata per abilitare le comunicazioni per i seguenti protocolli e porte:

  * UDP - 4800 per il servizio safeadmin (tra i nodi SafeKit)
  * UDP - 4803 per l’ heartbeat all’interno del modulo <span class="notranslate farm-term" translate="no">farm</span> (tra i nodi SafeKit)
  * TCP – 9010 per il controllo dello stato del load-balancer e per la console web SafeKit in esecuzione in modalità http
  * TCP – 9001 per configurare la modalità https per la console
  * TCP – 9453 per la console web SafeKit in esecuzione in modalità https



{{%  insert-safekit-installation-package-windows-it app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-it app="" mod="mirror"  %}}
 

Nota: il modulo generico **farm.safe** che si sta per configurare è fornito all’interno del pacchetto.

## Configurazione passo-passo della soluzione SafeKit/AWS {#step-by-step-configuration-of-the-safekit--aws-solution}


{{%  insert-safekit-82-farm-configuration-it app="" mod="farm"  %}}
 

## Dimostrazione della soluzione <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}