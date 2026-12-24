---
title: "Windows: SafeKit installeren voor load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-network-load-balancing-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Windows voor netwerkloadbalancing en failover van uw applicatie op een virtueel IP-adres."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Windows, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Windows oplossing, Installatie van de SafeKit/Windows-oplossing (farm.safe), Stapsgewijze configuratie van de SafeKit/Windows-oplossing, Demonstratie van de SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-of-the-safekit--windows-solution-farmsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Windows-hoge beschikbaarheid met SafeKit: twee servers met desktopapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres"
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

# Windows: SafeKit installeren voor load balancing (farm.safe) {#install-safekit-for-windows-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Windows voor netwerkloadbalancing en failover van uw applicatie op een virtueel IP-adres.

</div>

![Windows-hoge beschikbaarheid met SafeKit: twee servers met desktopapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Windows: SafeKit installeren voor load balancing (farm.safe)](/images/nl/safekit-farm-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-nl app="Windows" mod="farm"  %}}
 

## Overzicht van de SafeKit/Windows oplossing {#overview-of-the-safekit--windows-solution}

De oplossing wordt hier beschreven: **💡 [SafeKit: alles-in-één software voor taakverdeling en hoge beschikbaarheid Windows](</nl/solutions/windows-load-balancing-failover/>)**.

## Installatie van de SafeKit/Windows-oplossing (farm.safe) {#installation-of-the-safekit--windows-solution-farmsafe}

### Vereisten {#prerequisites}

  * De applicatie die u in een <span class="notranslate farm-term" translate="no">farm</span> wilt plaatsen, moet op twee of meer nodes (virtuele machines of fysieke servers) zijn geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="" mod="farm"  %}}
 

Opmerking: de generieke **farm.safe** module die u gaat configureren, wordt meegeleverd in het pakket.

## Stapsgewijze configuratie van de SafeKit/Windows-oplossing {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-farm-configuration-nl app="Windows" mod="farm"  %}}
 

## Demonstratie van de SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}