---
title: "PostgreSQL: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Hochverfügbarkeit für PostgreSQL mit SafeKit: Cluster mit zwei Knoten, synchroner Replikation und automatischem Failover unter Windows oder Linux, ohne SAN."
category: "solutions"
lang: "de"
topics: "SafeKit-Hochverfügbarkeit: die wichtigsten Vorteile, Wie funktioniert der SafeKit-Mirror-Cluster für PostgreSQL?, Einschränkungen SafeKit Hochverfügbarkeit, Vergleich: SafeKit vs. andere Clustering-Lösungen, Videoanleitung: einen SafeKit-Mirror-Cluster konfigurieren, Wie implementiert SafeKit einen Hochverfügbarkeitscluster für PostgreSQL ohne SAN?"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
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
schemaApplications: ["PostgreSQL"]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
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

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}