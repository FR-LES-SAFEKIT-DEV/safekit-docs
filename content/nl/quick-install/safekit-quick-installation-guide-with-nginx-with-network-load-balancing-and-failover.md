---
title: "NGINX: SafeKit installeren voor load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Windows of Linux voor netwerkloadbalancing en failover van NGINX-servers."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor NGINX, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/NGINX oplossing, Installatie van de SafeKit/NGINX-oplossing op Windows en Linux (farm.safe), Stapsgewijze configuratie van de SafeKit/NGINX oplossing, Demonstratie van de SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Webserverfarm met SafeKit: internetverkeer verdeeld over vier webservers die gebruikers op al hun apparaten bedienen"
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

# NGINX: SafeKit installeren voor load balancing (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module farm.safe op Windows of Linux voor netwerkloadbalancing en failover van NGINX-servers.

</div>

![Webserverfarm met SafeKit: internetverkeer verdeeld over vier webservers die gebruikers op al hun apparaten bedienen](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![NGINX: SafeKit installeren voor load balancing (farm.safe)](/images/nl/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-nl app="NGINX" mod="farm"  %}}
 

## Overzicht van de SafeKit/NGINX oplossing {#overview-of-the-safekit--nginx-solution}

De oplossing wordt hier beschreven: **💡 [SafeKit: alles-in-één software NGINX taakverdeling en hoge beschikbaarheid](</nl/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## Installatie van de SafeKit/NGINX-oplossing op Windows en Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### Vereisten {#prerequisites}

  * U moet NGINX op twee of meer knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-nl app="NGINX" mod="farm"  %}}
 

Opmerking: de generieke **farm.safe** module die u gaat configureren, wordt meegeleverd in het pakket.

## Stapsgewijze configuratie van de SafeKit/NGINX oplossing {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-nl app="NGINX" mod="farm"  %}}
 

## Demonstratie van de SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}