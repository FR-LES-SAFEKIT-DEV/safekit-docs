---
title: "Microsoft-NLB-Lastenausgleich und die SafeKit-Alternative"
canonical: "https://safekit.eviden.com/de/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft-NLB-Lastenausgleich kann spezielle Switch- oder Router-Einstellungen erfordern. SafeKit benötigt diese im selben Layer-2-Netzwerk und IP-Subnetz nicht."
category: "best-practises"
lang: "de"
topics: "Microsoft NLB im Multicast-Modus, Microsoft NLB im Multicast-Modus mit IGMP, Microsoft NLB im Unicast-Modus, Alternative mit SafeKit, Wie funktioniert der SafeKit-Farm-Cluster für Windows?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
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
---

# Microsoft-NLB-Lastenausgleich und die SafeKit-Alternative {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft-NLB-Lastenausgleich kann spezielle Switch- oder Router-Einstellungen erfordern. SafeKit benötigt diese im selben Layer-2-Netzwerk und IP-Subnetz nicht.

</div>

![Microsoft NLB benötigt einen Netzwerkadministrator zur Konfiguration des Routers, während der SafeKit-Farm-Cluster den Datenverkehr ohne Netzwerkkonfiguration auf drei Server verteilt](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Netzwerkanforderungen von Microsoft NLB im Vergleich zum SafeKit-Lastenausgleich im selben Layer-2-Netzwerk](/images/de/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing (NLB) verteilt eingehenden Datenverkehr über eine gemeinsame virtuelle IP-Adresse auf Windows-Server. Es unterstützt drei Betriebsmodi: **Unicast**, **Multicast** und **Multicast mit IGMP**. Jeder Modus stellt unterschiedliche Netzwerkanforderungen, unabhängig davon, ob die Server physisch oder virtuell sind. Je nach Modus und Netzwerkinfrastruktur erfordert NLB eine spezielle Konfiguration der Switches oder Router. SafeKit benötigt dagegen keine spezielle Switch- oder Router-Konfiguration, sofern sich alle Cluster-Server im selben Layer-2-Netzwerk und IP-Subnetz befinden.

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

{{%  insert-safekit-farm-de app="Windows"  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}