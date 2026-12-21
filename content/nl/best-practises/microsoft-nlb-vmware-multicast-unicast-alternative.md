---
title: "Microsoft NLB-loadbalancing en het SafeKit-alternatief"
canonical: "https://safekit.eviden.com/nl/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB-loadbalancing kan speciale switch- of routerinstellingen vereisen. SafeKit heeft die niet nodig binnen hetzelfde laag 2-netwerk en IP-subnet."
category: "best-practises"
lang: "nl"
topics: "Microsoft NLB-multicastmodus, Microsoft NLB-multicast met IGMP, Microsoft NLB-unicastmodus, Alternatief met SafeKit, Hoe werkt het SafeKit-farmcluster voor Windows?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB vereist een netwerkbeheerder om de router te configureren, terwijl het SafeKit-farmcluster verkeer over drie servers verdeelt zonder netwerkconfiguratie"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Microsoft NLB-loadbalancing en het SafeKit-alternatief {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB-loadbalancing kan speciale switch- of routerinstellingen vereisen. SafeKit heeft die niet nodig binnen hetzelfde laag 2-netwerk en IP-subnet.

</div>

![Microsoft NLB vereist een netwerkbeheerder om de router te configureren, terwijl het SafeKit-farmcluster verkeer over drie servers verdeelt zonder netwerkconfiguratie](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Netwerkconfiguratievereisten van Microsoft NLB vergeleken met SafeKit-loadbalancing binnen hetzelfde laag 2-netwerk](/images/nl/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) verdeelt inkomend verkeer over Windows-servers via een gedeeld virtueel IP-adres. Het ondersteunt drie bedrijfsmodi: **unicast**, **multicast** en **multicast met IGMP**. Elke modus stelt andere netwerkeisen, ongeacht of de servers fysiek of virtueel zijn. Afhankelijk van de modus en de netwerkinfrastructuur vereist NLB een speciale configuratie van switches of routers. SafeKit vereist daarentegen geen speciale switch- of routerconfiguratie, mits alle clusterservers hetzelfde laag 2-netwerk en IP-subnet delen.

## Microsoft NLB-multicastmodus {#microsoft-nlb-multicast-mode}

In de multicastmodus koppelt NLB het virtuele IP-adres van het cluster aan een multicast-MAC-adres. Elke server behoudt het MAC-adres van zijn eigen netwerkadapter.

De netwerkinfrastructuur moet zo worden geconfigureerd dat het verkeer elk clusterknooppunt bereikt:

  * **Statische ARP-vermelding:** koppel op de router of laag 3-switch die verkeer naar het virtuele IP-adres routeert dit IP-adres aan het multicast-MAC-adres van NLB.
  * **Statische MAC-doorstuurvermeldingen:** koppel op de switches het multicast-MAC-adres aan de poorten die naar de clusterknooppunten leiden. Neem bij virtuele servers de uplinks van de betreffende hypervisors mee.

ARP-vermeldingen koppelen IP-adressen aan MAC-adressen; MAC-doorstuurvermeldingen koppelen MAC-adressen aan switchpoorten. Dit zijn verschillende instellingen. Zonder de juiste configuratie kunnen switches onnodige poorten overspoelen met verkeer of pakketten laten vallen.

## Microsoft NLB-multicast met IGMP {#microsoft-nlb-igmp-multicast-mode}

In de IGMP-multicastmodus melden NLB-knooppunten hun lidmaatschap van een multicastgroep. Switches met **IGMP-snooping** kunnen deze meldingen gebruiken om de poorten te identificeren die clusterverkeer nodig hebben, in plaats van handmatig geconfigureerde statische MAC-doorstuurvermeldingen te gebruiken.

Deze modus vereist compatibele netwerkapparatuur en een correct geconfigureerde IGMP-omgeving. Hij neemt niet automatisch alle ARP- of routeringsvereisten weg: raadpleeg de richtlijnen van de switch- en routerfabrikant.

## Microsoft NLB-unicastmodus {#microsoft-nlb-unicast-mode}

In de unicastmodus vervangt NLB het MAC-adres van elke clustergerichte netwerkadapter door een gemeenschappelijk cluster-MAC-adres.

Deze modus is eenvoudig te configureren, maar switches kunnen niet op de gebruikelijke manier één bestemmingspoort voor het clusterverkeer leren. Daarom kunnen ze dat verkeer naar meerdere poorten doorsturen. Deze **unicast flooding** kan bandbreedte buiten het cluster verbruiken. Een afzonderlijk VLAN kan de gevolgen beperken.

In virtuele omgevingen moet de virtuele switch ook het door NLB vereiste MAC-adresgedrag ondersteunen. Aanvullende instellingen zijn afhankelijk van de hypervisor; Hyper-V vereist bijvoorbeeld MAC-adresspoofing voor deze configuratie.

Zie de Microsoft-documentatie [De netwerkinfrastructuur configureren ter ondersteuning van de NLB-bedrijfsmodus](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>) voor de vereisten van alle drie de modi.

## Alternatief met SafeKit {#alternative-with-safekit}

SafeKit biedt softwarematige netwerkloadbalancing en automatische failover via een [virtueel IP-adres](</nl/best-practises/how-a-virtual-ip-address-works/>). De toepassing draait op meerdere servers en de netwerkfilters op die servers verdelen de inkomende verbindingen.

In tegenstelling tot de multicastmodus van Microsoft NLB vereist SafeKit geen multicastconfiguratie of statische ARP-vermeldingen voor het cluster. Dit vereenvoudigt de implementatie op ondersteunde fysieke en virtuele infrastructuren.

SafeKit vereist dat alle clusterservers zich in hetzelfde laag 2-netwerk en IP-subnet bevinden: een LAN of een VLAN dat tussen externe locaties is uitgebreid. Er is geen speciale switch- of routerconfiguratie nodig.

Zie [Het virtuele IP-adres van een SafeKit-farmcluster testen](</nl/best-practises/test-load-balancing-vip-farm/>) om de verbindingsverdeling en de omleiding van het virtuele IP-adres bij een wisseling van de verdeelserver te controleren.

{{%  insert-safekit-farm-nl app="Windows"  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}