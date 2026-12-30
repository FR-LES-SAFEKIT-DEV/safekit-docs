---
title: "Microsoft NLB-loadbalancing en het SafeKit-alternatief"
canonical: "https://safekit.eviden.com/nl/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB is afgeschaft: SafeKit vergeleken met SLB, HAProxy, NGINX, Keepalived en hardwareloadbalancers, zonder switchinstellingen."
category: "best-practises"
lang: "nl"
topics: "Microsoft NLB-multicastmodus, Microsoft NLB-multicast met IGMP, Microsoft NLB-unicastmodus, Alternatief met SafeKit, Loadbalancingoplossingen vergeleken, Hoe werkt het SafeKit-Farm-cluster voor Windows?, FAQ: alternatieven voor Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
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
schemaFaq: [{"question": "Microsoft NLB is afgeschaft: wat zijn de alternatieven?", "answer": "**Microsoft stelt Software Load Balancer (SLB) voor, waarvoor een Software Defined Networking-infrastructuur (SDN) nodig is.** NLB is afgeschaft in Windows Server: het wordt nog meegeleverd en ondersteund, maar niet meer ontwikkeld en kan in een toekomstige release worden verwijderd. Andere alternatieven plaatsen een aparte loadbalancinglaag vóór de servers: HAProxy- of NGINX-reverse proxy's of Linux Virtual Server, met Keepalived voor het virtuele IP-adres, hardwareloadbalancers of cloudloadbalancers. SafeKit behoudt de architectuur van NLB: netwerkfilters op de applicatieservers verdelen het verkeer van een virtueel IP-adres, zonder extra loadbalancerserver en zonder speciale switch- of routerconfiguratie op hetzelfde laag 2-netwerk en IP-subnet. SafeKit werkt op Windows en Linux en herstart de applicatie ook wanneer het een storing detecteert."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Microsoft NLB-loadbalancing en het SafeKit-alternatief {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB-loadbalancing kan speciale switch- of routerinstellingen vereisen. SafeKit heeft die niet nodig binnen hetzelfde laag 2-netwerk en IP-subnet. Met SafeKit verdelen, net als met Microsoft NLB, de applicatieservers zelf het verkeer van het virtuele IP-adres: er is geen extra loadbalancerserver nodig.

</div>

![Microsoft NLB vereist een netwerkbeheerder om de router te configureren, terwijl het SafeKit-farmcluster verkeer over drie servers verdeelt zonder netwerkconfiguratie](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Netwerkconfiguratievereisten van Microsoft NLB vergeleken met SafeKit-loadbalancing binnen hetzelfde laag 2-netwerk](/images/nl/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) verdeelt inkomend verkeer over Windows-servers via een gedeeld virtueel IP-adres. Het ondersteunt drie bedrijfsmodi: **unicast**, **multicast** en **multicast met IGMP**. Elke modus stelt andere netwerkeisen, ongeacht of de servers fysiek of virtueel zijn. Afhankelijk van de modus en de netwerkinfrastructuur vereist NLB een speciale configuratie van switches of routers. SafeKit vereist daarentegen geen speciale switch- of routerconfiguratie, mits alle clusterservers hetzelfde laag 2-netwerk en IP-subnet delen.

Microsoft ontwikkelt NLB niet meer: de functie staat als afgeschaft vermeld in [Functies die zijn verwijderd of niet meer worden ontwikkeld in Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>), met Software Load Balancer (SLB) voor Software Defined Networking (SDN) als voorgesteld alternatief. Een afgeschafte functie wordt nog steeds met Windows Server meegeleverd en ondersteund, maar kan in een toekomstige release worden verwijderd.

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

## Loadbalancingoplossingen vergeleken {#load-balancing-solutions-compared}

Microsoft NLB en SafeKit verdelen de belasting over de applicatieservers zelf. De andere oplossingen gebruiken een aparte loadbalancinglaag vóór de applicatieservers:

| Oplossing | Architectuur | Belangrijkste vereisten |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Netwerkfilter op elke applicatieserver, alleen Windows | Switch- of routerinstellingen afhankelijk van de modus: statische ARP- en MAC-doorstuurvermeldingen, IGMP-snooping of unicast flooding. Afgeschaft in Windows Server |
| SafeKit farm-cluster | Netwerkfilter op elke applicatieserver, Windows en Linux | Servers op hetzelfde laag 2-netwerk en IP-subnet, zonder speciale switch- of routerconfiguratie |
| Microsoft Software Load Balancer (SLB) | Virtuele multiplexermachines (MUX) ontvangen het verkeer van het virtuele IP-adres | SDN-infrastructuur met Network Controller, en routers die de virtuele IP-adressen via BGP van de MUX'en leren |
| HAProxy of NGINX met Keepalived | Reverse-proxyservers vóór de applicatieservers | Meestal twee extra loadbalancerservers. Keepalived (VRRP) verplaatst het virtuele IP-adres tussen deze servers |
| Linux Virtual Server (LVS/IPVS) met Keepalived | Loadbalancing op laag 4 in de Linux-kernel van directorservers | Meestal twee directorservers, met Keepalived (VRRP) voor het virtuele IP-adres |
| Hardwareloadbalancers zoals F5 BIG-IP, NetScaler ADC of Kemp LoadMaster | Speciale appliances, meestal in redundante paren geïmplementeerd | Zie [Softwareclustering versus hardwareclustering](</nl/best-practises/clustering-software-vs-hardware-clustering/>) |
| Cloudloadbalancers zoals Azure Load Balancer of AWS Network Load Balancer | Beheerde dienst van de cloudprovider | Alleen beschikbaar op het betreffende cloudplatform |


{{%  insert-safekit-farm-nl app="Windows"  %}}

## FAQ: alternatieven voor Microsoft NLB {#faq-microsoft-nlb-alternatives}

### Microsoft NLB is afgeschaft: wat zijn de alternatieven? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft stelt Software Load Balancer (SLB) voor, waarvoor een Software Defined Networking-infrastructuur (SDN) nodig is.** NLB is afgeschaft in Windows Server: het wordt nog meegeleverd en ondersteund, maar niet meer ontwikkeld en kan in een toekomstige release worden verwijderd. Andere alternatieven plaatsen een aparte loadbalancinglaag vóór de servers: HAProxy- of NGINX-reverse proxy's of Linux Virtual Server, met Keepalived voor het virtuele IP-adres, hardwareloadbalancers of cloudloadbalancers. SafeKit behoudt de architectuur van NLB: netwerkfilters op de applicatieservers verdelen het verkeer van een virtueel IP-adres, zonder extra loadbalancerserver en zonder speciale switch- of routerconfiguratie op hetzelfde laag 2-netwerk en IP-subnet. SafeKit werkt op Windows en Linux en herstart de applicatie ook wanneer het een storing detecteert.

Microsoft, Windows Server en Azure zijn handelsmerken van Microsoft Corporation. HAProxy is een handelsmerk van HAProxy Technologies, LLC. F5, BIG-IP en NGINX zijn handelsmerken van F5, Inc. NetScaler is een handelsmerk van Cloud Software Group, Inc. Progress, Kemp en LoadMaster zijn handelsmerken van Progress Software Corporation. AWS is een handelsmerk van Amazon.com, Inc. of haar dochterondernemingen.

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}