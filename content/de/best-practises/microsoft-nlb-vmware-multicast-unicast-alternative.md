---
title: "Microsoft-NLB-Lastenausgleich und die SafeKit-Alternative"
canonical: "https://safekit.eviden.com/de/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB ist veraltet: SafeKit im Vergleich mit SLB, HAProxy, NGINX, Keepalived und Hardware-Load-Balancern, ohne Switch-Einstellungen."
category: "best-practises"
lang: "de"
topics: "Microsoft NLB im Multicast-Modus, Microsoft NLB im Multicast-Modus mit IGMP, Microsoft NLB im Unicast-Modus, Alternative mit SafeKit, Lastverteilungslösungen im Vergleich, Wie funktioniert der SafeKit-Farm-Cluster für Windows?, FAQ: Alternativen zu Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB benötigt einen Netzwerkadministrator zur Konfiguration des Routers, während der SafeKit-Farm-Cluster den Datenverkehr ohne Netzwerkkonfiguration auf drei Server verteilt"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Microsoft NLB ist veraltet: Welche Alternativen gibt es?", "answer": "**Microsoft empfiehlt Software Load Balancer (SLB), der eine Software-Defined-Networking-Infrastruktur (SDN) erfordert.** NLB ist in Windows Server veraltet: Es wird weiterhin ausgeliefert und unterstützt, aber nicht mehr weiterentwickelt und kann in einer zukünftigen Version entfernt werden. Andere Alternativen stellen eine eigene Lastverteilungsschicht vor die Server: Reverse Proxies wie HAProxy oder NGINX oder Linux Virtual Server, mit Keepalived für die virtuelle IP-Adresse, Hardware-Load-Balancer oder Cloud-Load-Balancer. SafeKit behält die Architektur von NLB bei: Netzwerkfilter auf den Anwendungsservern teilen sich den Datenverkehr einer virtuellen IP-Adresse, ohne zusätzlichen Load-Balancer-Server und ohne spezielle Switch- oder Router-Konfiguration im selben Layer-2-Netzwerk und IP-Subnetz. SafeKit läuft unter Windows und Linux und startet die Anwendung außerdem neu, wenn es einen Fehler erkennt."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# Microsoft-NLB-Lastenausgleich und die SafeKit-Alternative {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft-NLB-Lastenausgleich kann spezielle Switch- oder Router-Einstellungen erfordern. SafeKit benötigt diese im selben Layer-2-Netzwerk und IP-Subnetz nicht. Bei SafeKit teilen sich, wie bei Microsoft NLB, die Anwendungsserver selbst den Datenverkehr der virtuellen IP-Adresse: Es wird kein zusätzlicher Load-Balancer-Server benötigt.

</div>

![Microsoft NLB benötigt einen Netzwerkadministrator zur Konfiguration des Routers, während der SafeKit-Farm-Cluster den Datenverkehr ohne Netzwerkkonfiguration auf drei Server verteilt](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Netzwerkanforderungen von Microsoft NLB im Vergleich zum SafeKit-Lastenausgleich im selben Layer-2-Netzwerk](/images/de/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) verteilt eingehenden Datenverkehr über eine gemeinsame virtuelle IP-Adresse auf Windows-Server. Es unterstützt drei Betriebsmodi: **Unicast**, **Multicast** und **Multicast mit IGMP**. Jeder Modus stellt unterschiedliche Netzwerkanforderungen, unabhängig davon, ob die Server physisch oder virtuell sind. Je nach Modus und Netzwerkinfrastruktur erfordert NLB eine spezielle Konfiguration der Switches oder Router. SafeKit benötigt dagegen keine spezielle Switch- oder Router-Konfiguration, sofern sich alle Cluster-Server im selben Layer-2-Netzwerk und IP-Subnetz befinden.

Microsoft entwickelt NLB nicht mehr weiter: Die Funktion ist in [Entfernte oder nicht mehr entwickelte Features in Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>) als veraltet aufgeführt, mit Software Load Balancer (SLB) für Software Defined Networking (SDN) als empfohlener Alternative. Eine veraltete Funktion wird weiterhin mit Windows Server ausgeliefert und unterstützt, kann aber in einer zukünftigen Version entfernt werden.

## Microsoft NLB im Multicast-Modus {#microsoft-nlb-multicast-mode}

Im Multicast-Modus ordnet NLB die virtuelle IP-Adresse des Clusters einer Multicast-MAC-Adresse zu. Jeder Server behält die MAC-Adresse seines eigenen Netzwerkadapters.

Die Netzwerkinfrastruktur muss so konfiguriert werden, dass der Datenverkehr jeden Cluster-Knoten erreicht:

  * **Statischer ARP-Eintrag:** Auf dem Router oder Layer-3-Switch, der Datenverkehr zur virtuellen IP-Adresse weiterleitet, muss diese IP-Adresse der NLB-Multicast-MAC-Adresse zugeordnet werden.
  * **Statische MAC-Weiterleitungseinträge:** Auf den Switches muss die Multicast-MAC-Adresse den Ports zugeordnet werden, die zu den Cluster-Knoten führen. Bei virtuellen Servern sind die betreffenden Hypervisor-Uplinks einzubeziehen.

ARP-Einträge ordnen IP-Adressen MAC-Adressen zu; MAC-Weiterleitungseinträge ordnen MAC-Adressen Switch-Ports zu. Es handelt sich um unterschiedliche Einstellungen. Ohne geeignete Konfiguration können Switches den Datenverkehr an unnötige Ports fluten oder Pakete verwerfen.

## Microsoft NLB im Multicast-Modus mit IGMP {#microsoft-nlb-igmp-multicast-mode}

Im IGMP-Multicast-Modus melden NLB-Knoten ihre Mitgliedschaft in einer Multicast-Gruppe. Switches mit **IGMP-Snooping** können anhand dieser Meldungen die Ports ermitteln, die Cluster-Datenverkehr benötigen, anstatt sich auf manuell konfigurierte statische MAC-Weiterleitungseinträge zu stützen.

Dieser Modus erfordert kompatible Netzwerkgeräte und eine korrekt konfigurierte IGMP-Umgebung. Er beseitigt nicht automatisch alle ARP- oder Routing-Anforderungen: Beachten Sie die Hinweise des Switch- und Router-Herstellers.

## Microsoft NLB im Unicast-Modus {#microsoft-nlb-unicast-mode}

Im Unicast-Modus ersetzt NLB die MAC-Adresse jedes clusterseitigen Netzwerkadapters durch eine gemeinsame Cluster-MAC-Adresse.

Dieser Modus ist einfach zu konfigurieren, aber Switches können nicht auf übliche Weise einen einzelnen Zielport für den Cluster-Datenverkehr erlernen. Daher leiten sie diesen Datenverkehr möglicherweise an mehrere Ports weiter. Dieses **Unicast-Flooding** kann Bandbreite außerhalb des Clusters beanspruchen. Ein dediziertes VLAN kann die Auswirkungen begrenzen.

In virtuellen Umgebungen muss der virtuelle Switch auch das von NLB benötigte MAC-Adressverhalten unterstützen. Zusätzliche Einstellungen hängen vom Hypervisor ab; beispielsweise erfordert Hyper-V für diese Konfiguration MAC-Adress-Spoofing.

Die Anforderungen aller drei Modi finden Sie bei Microsoft unter [Konfigurieren der Netzwerkinfrastruktur zur Unterstützung des NLB-Betriebsmodus](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## Alternative mit SafeKit {#alternative-with-safekit}

SafeKit bietet softwarebasierten Netzwerklastenausgleich und automatisches Failover über eine [virtuelle IP-Adresse](</de/best-practises/how-a-virtual-ip-address-works/>). Die Anwendung läuft auf mehreren Servern, deren Netzwerkfilter die eingehenden Verbindungen verteilen.

Im Gegensatz zum Multicast-Modus von Microsoft NLB benötigt SafeKit weder eine Multicast-Konfiguration noch statische ARP-Einträge für den Cluster. Dies vereinfacht die Bereitstellung auf unterstützten physischen und virtuellen Infrastrukturen.

SafeKit erfordert, dass sich alle Cluster-Server im selben Layer-2-Netzwerk und IP-Subnetz befinden: in einem LAN oder einem zwischen entfernten Standorten erweiterten VLAN. Eine spezielle Switch- oder Router-Konfiguration ist nicht erforderlich.

Unter [Testen der virtuellen IP-Adresse eines SafeKit-Farm-Clusters](</de/best-practises/test-load-balancing-vip-farm/>) erfahren Sie, wie Sie die Verbindungsverteilung und die Umleitung der virtuellen IP-Adresse beim Wechsel des Verteilungsservers prüfen.

## Lastverteilungslösungen im Vergleich {#load-balancing-solutions-compared}

Microsoft NLB und SafeKit verteilen die Last auf den Anwendungsservern selbst. Die anderen Lösungen verwenden eine eigene Lastverteilungsschicht vor den Anwendungsservern:

| Lösung | Architektur | Wichtigste Voraussetzungen |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | Netzwerkfilter auf jedem Anwendungsserver, nur Windows | Switch- oder Router-Einstellungen je nach Modus: statische ARP- und MAC-Weiterleitungseinträge, IGMP-Snooping oder Unicast-Flooding. In Windows Server veraltet |
| SafeKit-Farm-Cluster | Netzwerkfilter auf jedem Anwendungsserver, Windows und Linux | Server im selben Layer-2-Netzwerk und IP-Subnetz, ohne spezielle Switch- oder Router-Konfiguration |
| Microsoft Software Load Balancer (SLB) | Virtuelle Multiplexer-Maschinen (MUX) empfangen den Datenverkehr der virtuellen IP-Adresse | SDN-Infrastruktur mit Network Controller sowie Router, die die virtuellen IP-Adressen per BGP von den MUX lernen |
| HAProxy oder NGINX mit Keepalived | Reverse-Proxy-Server vor den Anwendungsservern | In der Regel zwei zusätzliche Load-Balancer-Server. Keepalived (VRRP) verschiebt die virtuelle IP-Adresse zwischen ihnen |
| Linux Virtual Server (LVS/IPVS) mit Keepalived | Lastverteilung auf Schicht 4 im Linux-Kernel von Director-Servern | In der Regel zwei Director-Server, mit Keepalived (VRRP) für die virtuelle IP-Adresse |
| Hardware-Load-Balancer wie F5 BIG-IP, NetScaler ADC oder Kemp LoadMaster | Dedizierte Appliances, meist in redundanten Paaren bereitgestellt | Siehe [Software-Clustering vs. Hardware-Clustering](</de/best-practises/clustering-software-vs-hardware-clustering/>) |
| Cloud-Load-Balancer wie Azure Load Balancer oder AWS Network Load Balancer | Verwalteter Dienst des Cloud-Anbieters | Nur auf der jeweiligen Cloud-Plattform verfügbar |


{{%  insert-safekit-farm-de app="Windows"  %}}

## FAQ: Alternativen zu Microsoft NLB {#faq-microsoft-nlb-alternatives}

### Microsoft NLB ist veraltet: Welche Alternativen gibt es? {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**Microsoft empfiehlt Software Load Balancer (SLB), der eine Software-Defined-Networking-Infrastruktur (SDN) erfordert.** NLB ist in Windows Server veraltet: Es wird weiterhin ausgeliefert und unterstützt, aber nicht mehr weiterentwickelt und kann in einer zukünftigen Version entfernt werden. Andere Alternativen stellen eine eigene Lastverteilungsschicht vor die Server: Reverse Proxies wie HAProxy oder NGINX oder Linux Virtual Server, mit Keepalived für die virtuelle IP-Adresse, Hardware-Load-Balancer oder Cloud-Load-Balancer. SafeKit behält die Architektur von NLB bei: Netzwerkfilter auf den Anwendungsservern teilen sich den Datenverkehr einer virtuellen IP-Adresse, ohne zusätzlichen Load-Balancer-Server und ohne spezielle Switch- oder Router-Konfiguration im selben Layer-2-Netzwerk und IP-Subnetz. SafeKit läuft unter Windows und Linux und startet die Anwendung außerdem neu, wenn es einen Fehler erkennt.

Microsoft, Windows Server und Azure sind Marken der Microsoft Corporation. HAProxy ist eine Marke von HAProxy Technologies, LLC. F5, BIG-IP und NGINX sind Marken von F5, Inc. NetScaler ist eine Marke der Cloud Software Group, Inc. Progress, Kemp und LoadMaster sind Marken der Progress Software Corporation. AWS ist eine Marke von Amazon.com, Inc. oder seinen verbundenen Unternehmen.

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}