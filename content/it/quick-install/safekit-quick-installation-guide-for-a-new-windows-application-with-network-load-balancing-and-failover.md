---
title: "Installa SafeKit per il bilanciamento del carico di Windows (farm.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Guida passo passo: installa il modulo SafeKit farm.safe su Windows per il bilanciamento del carico di rete e il failover della tua applicazione su un IP virtuale."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Windows, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Windows, Installazione della soluzione SafeKit/Windows (farm.safe), Configurazione passo-passo della soluzione SafeKit/Windows, Dimostrazione della soluzione farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Alta disponibilità Windows con SafeKit: due server eseguono applicazioni desktop con replica in tempo reale e utenti connessi tramite un IP virtuale"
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

# Installa SafeKit per il bilanciamento del carico di Windows (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit farm.safe su Windows per il bilanciamento del carico di rete e il failover della tua applicazione su un IP virtuale.

</div>

![Alta disponibilità Windows con SafeKit: due server eseguono applicazioni desktop con replica in tempo reale e utenti connessi tramite un IP virtuale](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Installa SafeKit per il bilanciamento del carico di Windows (farm.safe)](/images/it/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-it app="Windows" mod="farm"  %}}
 

## Panoramica della soluzione SafeKit/Windows {#overview-of-the-safekit--windows-solution}

La soluzione è descritta qui: **💡 [SafeKit: software tutto in uno per il bilanciamento del carico e l’alta disponibilità Windows](</it/solutions/windows-load-balancing-failover/>)**.

## Installazione della soluzione SafeKit/Windows (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Prerequisiti {#prerequisites}

  * L’applicazione che si desidera inserire in una <span class="notranslate farm-term" translate="no">farm</span> deve essere installata su almeno 2 nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-windows-it app="" mod="farm"  %}}
 

Nota: il modulo generico **farm.safe** che si sta per configurare è fornito all’interno del pacchetto.

## Configurazione passo-passo della soluzione SafeKit/Windows {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-it app="Windows" mod="farm"  %}}
 

## Dimostrazione della soluzione <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}