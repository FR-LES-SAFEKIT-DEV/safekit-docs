---
title: "Linux: SafeKit installeren voor load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-network-load-balancing-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Linux voor netwerkloadbalancing en failover van uw applicatie op een virtueel IP-adres."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Linux, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Linux oplossing, Installatie van de SafeKit/Linux oplossing (farm.safe), Stapsgewijze configuratie van de SafeKit/Linux oplossing, Demonstratie van de SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-farmsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux-hoge beschikbaarheid met SafeKit: twee servers met opdrachtregelapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres"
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

# Linux: SafeKit installeren voor load balancing (farm.safe) {#install-safekit-for-linux-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Linux voor netwerkloadbalancing en failover van uw applicatie op een virtueel IP-adres.

</div>

![Linux-hoge beschikbaarheid met SafeKit: twee servers met opdrachtregelapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![Linux: SafeKit installeren voor load balancing (farm.safe)](/images/nl/safekit-farm-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-nl app="Linux" mod="farm"  %}}
 

## Overzicht van de SafeKit/Linux oplossing {#overview-of-the-safekit--linux-solution}

De oplossing wordt hier beschreven: **💡 [SafeKit: alles-in-één software Linux taakverdeling en hoge beschikbaarheid](</nl/solutions/linux-load-balancing-failover/>)**.

## Installatie van de SafeKit/Linux oplossing (farm.safe) {#installation-of-the-safekit--linux-solution-farmsafe}

### Vereisten {#prerequisites}

  * De applicatie die u in een <span class="notranslate farm-term" translate="no">farm</span> wilt plaatsen, moet op twee of meer nodes (virtuele machines of fysieke servers) zijn geïnstalleerd.



{{%  insert-safekit-installation-package-linux-nl app="" mod="farm"  %}}
 

Opmerking: de generieke **farm.safe** module die u gaat configureren, wordt meegeleverd in het pakket.

## Stapsgewijze configuratie van de SafeKit/Linux oplossing {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-farm-configuration-nl app="Linux" mod="farm"  %}}
 

## Demonstratie van de SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-nl  %}}

{{%  insert-safekit-hub-nl app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-nl  %}}