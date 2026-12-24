---
title: "Installa SafeKit per il bilanciamento del carico di NGINX (farm.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Guida passo passo: installa il modulo SafeKit farm.safe su Windows o Linux per il bilanciamento del carico di rete e il failover dei server NGINX."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per NGINX, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/NGINX, Installazione della soluzione SafeKit/NGINX su Windows e Linux (farm.safe), Configurazione passo-passo della soluzione SafeKit/NGINX, Dimostrazione della soluzione farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Farm di server web con SafeKit: traffico internet distribuito tra quattro server web che servono utenti su ogni dispositivo"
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

# Installa SafeKit per il bilanciamento del carico di NGINX (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit farm.safe su Windows o Linux per il bilanciamento del carico di rete e il failover dei server NGINX.

</div>

![Farm di server web con SafeKit: traffico internet distribuito tra quattro server web che servono utenti su ogni dispositivo](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Installa SafeKit per il bilanciamento del carico di NGINX (farm.safe)](/images/it/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-it app="NGINX" mod="farm"  %}}
 

## Panoramica della soluzione SafeKit/NGINX {#overview-of-the-safekit--nginx-solution}

La soluzione è descritta qui: **💡 [SafeKit: software tutto in uno per il bilanciamento del carico e l’alta disponibilità NGINX](</it/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Installazione della soluzione SafeKit/NGINX su Windows e Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Prerequisiti {#prerequisites}

  * È necessario che NGINX sia installato su 2 o più nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-windows-it app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-it app="NGINX" mod="farm"  %}}
 

Nota: il modulo generico **farm.safe** che si sta per configurare è fornito all’interno del pacchetto.

## Configurazione passo-passo della soluzione SafeKit/NGINX {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-it app="NGINX" mod="farm"  %}}
 

## Dimostrazione della soluzione <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}