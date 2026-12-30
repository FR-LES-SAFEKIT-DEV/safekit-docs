---
title: "MariaDB: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Hochverfügbarkeit für MariaDB mit SafeKit: Cluster mit zwei Knoten, synchroner Replikation und automatischem Failover unter Windows oder Linux, ohne SAN."
category: "solutions"
lang: "de"
topics: "SafeKit-Hochverfügbarkeit: die wichtigsten Vorteile, Wie funktioniert der SafeKit-Mirror-Cluster für MariaDB?, Einschränkungen der SafeKit-Hochverfügbarkeit, Vergleich: SafeKit vs. andere Clustering-Lösungen, Videoanleitung: einen SafeKit-Mirror-Cluster konfigurieren, Wie implementiert SafeKit einen Hochverfügbarkeitscluster für MariaDB ohne SAN?, Native Hochverfügbarkeit für MariaDB und SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-mariadb-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB: Hochverfügbarkeit ohne Datenverlust {#mariadb-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit schützt MariaDB mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet MariaDB auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-de app="MariaDB" guide="/de/quick-install/safekit-quick-installation-guide-with-mariadb/" img="/images/de/safekit-mariadb-1024.svg"  %}}

## Native Hochverfügbarkeit für MariaDB und SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
MariaDB replication + MaxScale | Ja, mit MariaDB MaxScale | 2 Server + MaxScale | Nur die Datenbank  
MariaDB Galera Cluster | Ja | 3 Server | Nur die Datenbank; Multi-Primary  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}