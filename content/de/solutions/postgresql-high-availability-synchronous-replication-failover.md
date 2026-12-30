---
title: "PostgreSQL: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Hochverfügbarkeit für PostgreSQL mit SafeKit: Cluster mit zwei Knoten, synchroner Replikation und automatischem Failover unter Windows oder Linux, ohne SAN."
category: "solutions"
lang: "de"
topics: "SafeKit-Hochverfügbarkeit: die wichtigsten Vorteile, Wie funktioniert der SafeKit-Mirror-Cluster für PostgreSQL?, Einschränkungen der SafeKit-Hochverfügbarkeit, Vergleich: SafeKit vs. andere Clustering-Lösungen, Videoanleitung: einen SafeKit-Mirror-Cluster konfigurieren, Wie implementiert SafeKit einen Hochverfügbarkeitscluster für PostgreSQL ohne SAN?, Native Hochverfügbarkeit für PostgreSQL und SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL: Hochverfügbarkeit ohne Datenverlust {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit schützt PostgreSQL mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet PostgreSQL auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-de app="PostgreSQL" guide="/de/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/de/safekit-postgresql-1024.svg"  %}}

## Native Hochverfügbarkeit für PostgreSQL und SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
PostgreSQL streaming replication | Nein: manuell oder mit einem externen Tool | 2 Server | Nur die Datenbank  
Patroni | Ja | 2 Datenbankserver + etcd-Cluster mit 3 Knoten | Nur die Datenbank; mehrere Komponenten (Patroni, etcd, Proxy)  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}