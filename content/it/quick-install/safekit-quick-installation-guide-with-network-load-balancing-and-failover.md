---
title: "Installa SafeKit per il bilanciamento del carico di Apache (apachefarm.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Guida passo passo: installa il modulo SafeKit apache_farm.safe su Windows o Linux per il bilanciamento del carico di rete e il failover dei server web Apache."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Apache, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Apache, Installazione della soluzione SafeKit/Apache su Windows e Linux (apachefarm.safe), Configurazione passo-passo della soluzione SafeKit/Apache, Dimostrazione della soluzione farm SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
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

# Installa SafeKit per il bilanciamento del carico di Apache (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit apache_farm.safe su Windows o Linux per il bilanciamento del carico di rete e il failover dei server web Apache.

</div>

![Farm di server web con SafeKit: traffico internet distribuito tra quattro server web che servono utenti su ogni dispositivo](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Installa SafeKit per il bilanciamento del carico di Apache (apachefarm.safe)](/images/it/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-it app="Apache" mod="apache_farm"  %}}
 

## Panoramica della soluzione SafeKit/Apache {#overview-of-the-safekit--apache-solution}

La soluzione è descritta qui: **💡 [SafeKit: software tutto in uno per il bilanciamento del carico e l’alta disponibilità Apache](</it/solutions/apache-load-balancing-failover-2/>)**.

## Installazione della soluzione SafeKit/Apache su Windows e Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Prerequisiti {#prerequisites}

  * È necessario che Apache sia installato su 2 o più nodi (macchine virtuali o server fisici).



{{%  insert-safekit-installation-package-windows-it app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-it app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-it app="Apache" mod="apache_farm"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/Apache {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-it app="Apache" mod="apache_farm"  %}}
 

## Dimostrazione della soluzione <span class="notranslate farm-term" translate="no">farm</span> SafeKit {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-it  %}}

{{%  insert-safekit-hub-it app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-it  %}}