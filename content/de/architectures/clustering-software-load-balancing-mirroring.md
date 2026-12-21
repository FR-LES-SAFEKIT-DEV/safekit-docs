---
title: "Cluster mit Lastverteilung und Spiegelung"
canonical: "https://safekit.eviden.com/de/architectures/clustering-software-load-balancing-mirroring/"
description: "Kombinieren Sie SafeKit-Farm- und Mirror-Module: Lastverteilung skaliert das Front-End, synchrone Replikation schützt die Back-End-Daten, unter Windows und Linux."
category: "architectures"
lang: "de"
topics: "Hochverfügbarkeit und Skalierbarkeit kritischer Web- und Datenbankanwendungen mit der Clustering-Software SafeKit"
hashpart: "high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software"
translation: "translate_md 2026-11-21.2 | glossaire 2026-11-21.11 | Translation LLM | 54 expressions"
image: "/images/en/safekit-clustering-software-load-balancing-mirroring.jpg"
display_image: "/images/en/safekit-clustering-software-load-balancing-mirroring.webp"
image_alt: "Mehrschichtige SafeKit-Architektur: Web-Farm-Cluster mit Software-Lastverteilung auf den Servern, verbunden mit einem Datenbank-Mirror-Cluster, der lokale Datenträger in Echtzeit repliziert"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Cluster mit Lastverteilung und Spiegelung {#cluster-with-load-balancing-and-mirroring}

<div class="hero">

<div class="hero-copy">

Kombinieren Sie SafeKit-Farm- und Mirror-Module: Lastverteilung skaliert das Front-End, synchrone Replikation schützt die Back-End-Daten, unter Windows und Linux.

</div>

![Mehrschichtige SafeKit-Architektur: Web-Farm-Cluster mit Software-Lastverteilung auf den Servern, verbunden mit einem Datenbank-Mirror-Cluster, der lokale Datenträger in Echtzeit repliziert](/images/en/safekit-clustering-software-load-balancing-mirroring.webp)

</div>

## Hochverfügbarkeit und Skalierbarkeit kritischer Web- und Datenbankanwendungen mit der Clustering-Software SafeKit {#high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software}

### Lastverteilung, Spiegelung und Failover {#load-balancing-mirroring-and-failover}


![SafeKit-Clustering mit Lastverteilung und Spiegelung](/images/en/safekit-farm-mirror-300-4.png "w:300")


### Beispiel mit der Clustering-Software SafeKit {#example-with-the-safekit-clustering-software}

Mit der Clustering-Software SafeKit können Sie beispielsweise Lastausgleich für IIS und Spiegelung für Microsoft SQL Server implementieren.

Stellen Sie dazu ein <span class="notranslate farm-term" translate="no">Farm</span>-Modul für IIS und ein Mirror-Modul für Microsoft SQL Server bereit. Jedes Modul wird mit einer eigenen virtuellen IP-Adresse und eigenen Neustartskripten konfiguriert.

Die beiden Module können auf einem einzigen Cluster von zwei Servern bereitgestellt werden, auf denen sowohl IIS als auch Microsoft SQL Server ausgeführt werden. Alternativ können die beiden Module auf zwei separaten Clustern mit unterschiedlichen Servern bereitgestellt werden.

Mit der SafeKit-Clustering-Software funktioniert die Bereitstellung auf denselben Servern oder auf verschiedenen Servern auf exakt dieselbe Weise.

### Lösung für Hochverfügbarkeit und Skalierbarkeit {#high-availability-and-scalability-solution}

Die Clustering-Software SafeKit bietet eine einfache Lösung für Hochverfügbarkeit und Skalierbarkeit für geschäftskritische Web- und Datenbankanwendungen.

Netzwerklastenausgleich, Echtzeit-Datenmirroring und Anwendungs-Failover werden konsistent in einem einzigen Produkt verwaltet.

Im Gegensatz zum Hardware-Clustering benötigt die SafeKit-Clustering-Software keine gemeinsam genutzten Festplatten, replizierten SANs, Hardware-Load-Balancer oder Enterprise-Editionen von Betriebssystemen oder Datenbanken.


{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}