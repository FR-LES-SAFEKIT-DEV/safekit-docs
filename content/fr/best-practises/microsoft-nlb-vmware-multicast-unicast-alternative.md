---
title: "Équilibrage de charge Microsoft NLB et alternative SafeKit"
canonical: "https://safekit.eviden.com/fr/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "L’équilibrage de charge Microsoft NLB peut nécessiter des réglages spéciaux des switchs ou routeurs. SafeKit n’en nécessite pas sur un même réseau niveau 2 et sous-réseau IP."
category: "best-practises"
lang: "fr"
topics: "Mode multicast de Microsoft NLB, Multicast Microsoft NLB avec IGMP, Mode unicast de Microsoft NLB, Alternative avec SafeKit, Comment fonctionne le cluster farm SafeKit pour Windows ?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB nécessite un administrateur réseau pour configurer le routeur, tandis que le cluster farm SafeKit répartit le trafic sur trois serveurs sans configuration réseau"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Équilibrage de charge Microsoft NLB et alternative SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

L’équilibrage de charge Microsoft NLB peut nécessiter des réglages spéciaux des switchs ou routeurs. SafeKit n’en nécessite pas sur un même réseau niveau 2 et sous-réseau IP.

</div>

![Microsoft NLB nécessite un administrateur réseau pour configurer le routeur, tandis que le cluster farm SafeKit répartit le trafic sur trois serveurs sans configuration réseau](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Configuration réseau requise par Microsoft NLB comparée à l’équilibrage de charge SafeKit sur un même réseau de niveau 2](/images/fr/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) répartit le trafic entrant entre des serveurs Windows au moyen d’une adresse IP virtuelle partagée. Il propose trois modes de fonctionnement : **unicast**, **multicast** et **multicast avec IGMP**. Chaque mode présente des exigences réseau différentes, que les serveurs soient physiques ou virtuels. Selon le mode et l’infrastructure réseau, NLB nécessite une configuration spéciale des switchs ou routeurs. À l’inverse, SafeKit ne nécessite aucune configuration spéciale des switchs ou routeurs, à condition que tous les serveurs du cluster partagent le même réseau de niveau 2 et le même sous-réseau IP.

## Mode multicast de Microsoft NLB {#microsoft-nlb-multicast-mode}

En mode multicast, NLB associe l’adresse IP virtuelle du cluster à une adresse MAC multicast. Chaque serveur conserve l’adresse MAC de sa propre carte réseau.

L’infrastructure réseau doit être configurée pour acheminer le trafic vers chaque nœud du cluster :

  * **Entrée ARP statique :** sur le routeur ou le switch de niveau 3 qui achemine le trafic vers l’adresse IP virtuelle, associer cette adresse IP à l’adresse MAC multicast de NLB.
  * **Entrées statiques de transfert MAC :** sur les switchs, associer l’adresse MAC multicast aux ports menant aux nœuds du cluster. Pour les serveurs virtuels, inclure les liaisons montantes des hyperviseurs concernés.

Les entrées ARP associent les adresses IP aux adresses MAC ; les entrées de transfert MAC associent les adresses MAC aux ports des switchs. Il s’agit de réglages différents. Sans configuration appropriée, les switchs peuvent diffuser le trafic vers des ports inutiles ou supprimer des paquets.

## Multicast Microsoft NLB avec IGMP {#microsoft-nlb-igmp-multicast-mode}

En mode multicast avec IGMP, les nœuds NLB annoncent leur appartenance à un groupe multicast. Les switchs dotés de la fonction **IGMP snooping** peuvent utiliser ces annonces pour identifier les ports qui doivent recevoir le trafic du cluster, au lieu de s’appuyer sur des entrées statiques de transfert MAC configurées manuellement.

Ce mode nécessite des équipements réseau compatibles et un environnement IGMP correctement configuré. Il ne supprime pas automatiquement toutes les exigences ARP ou de routage : consulter les recommandations du fabricant des switchs et routeurs.

## Mode unicast de Microsoft NLB {#microsoft-nlb-unicast-mode}

En mode unicast, NLB remplace l’adresse MAC de chaque carte réseau côté cluster par une adresse MAC commune au cluster.

Ce mode est simple à configurer, mais les switchs ne peuvent pas apprendre un port de destination unique pour le trafic du cluster de la manière habituelle. Ils peuvent donc transférer ce trafic vers plusieurs ports. Cette **diffusion unicast (unicast flooding)** peut consommer de la bande passante en dehors du cluster. Un VLAN dédié peut en limiter l’impact.

Dans les environnements virtuels, le switch virtuel doit également prendre en charge le comportement des adresses MAC requis par NLB. Les réglages supplémentaires dépendent de l’hyperviseur ; par exemple, Hyper-V nécessite l’usurpation d’adresse MAC pour cette configuration.

Pour connaître les exigences des trois modes, consulter la documentation Microsoft [Configurer l’infrastructure réseau pour prendre en charge le mode de fonctionnement NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternative avec SafeKit {#alternative-with-safekit}

SafeKit fournit un équilibrage de charge réseau logiciel et un basculement automatique au moyen d’une [adresse IP virtuelle](</fr/best-practises/how-a-virtual-ip-address-works/>). L’application s’exécute sur plusieurs serveurs, et les filtres réseau de ces serveurs répartissent les connexions entrantes.

Contrairement au mode multicast de Microsoft NLB, SafeKit ne nécessite ni configuration multicast ni entrées ARP statiques pour le cluster. Cela simplifie le déploiement sur les infrastructures physiques et virtuelles prises en charge.

SafeKit nécessite que tous les serveurs du cluster se trouvent sur le même réseau de niveau 2 et le même sous-réseau IP : un LAN, ou un VLAN étendu entre des sites distants. Il ne nécessite aucune configuration spéciale des switchs ou routeurs.

Consulter [Tester l’adresse IP virtuelle d’un cluster farm SafeKit](</fr/best-practises/test-load-balancing-vip-farm/>) pour vérifier la répartition des connexions et le reroutage de l’IP virtuelle lors d’un changement de serveur de répartition.

{{%  insert-safekit-farm-fr app="Windows"  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}