---
title: "Datenreplikationstechniken für Hochverfügbarkeit"
canonical: "https://safekit.eviden.com/de/best-practises/data-replication-techniques/"
description: "Datenbank-, Festplatten- und Dateireplikation im Vergleich: SQL Server Always On, Oracle Data Guard, PostgreSQL und MySQL vs. SafeKit Replikation."
category: "best-practises"
lang: "de"
topics: "Datenreplikationstechniken auf Datenbankebene Festplattenebene oder Dateiebene?, Vergleichstabellen zwischen Datenreplikationstechniken, FAQ: Datenbankreplikation oder Dateireplikation"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 54 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "Datenreplikationstechniken für Hochverfügbarkeit auf Datenbank-, Datei- und Datenträgerebene"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Wie schneidet SafeKit im Vergleich zu SQL Server Always On, Oracle Data Guard oder der PostgreSQL- bzw. MySQL-Replikation ab?", "answer": "**SafeKit repliziert die gesamte Anwendung, nicht nur die Datenbank, auf zwei Servern und mit Standard-Editionen der Datenbanken.** SQL Server Always On-Verfügbarkeitsgruppen, Oracle Data Guard, die PostgreSQL Streaming-Replikation und MySQL InnoDB Cluster replizieren das Transaktionsprotokoll einer einzigen Datenbank-Engine. Ihr automatisches Failover erfordert in der Regel zusätzliche Komponenten: Windows Server Failover Clustering für SQL Server, die Enterprise Edition und einen Observer auf einem dritten Computer für Oracle Data Guard, ein externes Tool wie Patroni für PostgreSQL und mindestens drei Instanzen für MySQL InnoDB Cluster. SafeKit repliziert die Datenbankdateien zusammen mit den Konfigurationsdateien und anderen Anwendungsdaten synchron und in Echtzeit. Es startet die Datenbank und die Anwendungsdienste auf dem anderen Server neu und resynchronisiert den ausgefallenen Server automatisch, wenn er zurückkehrt. Die native Datenbankreplikation bleibt die bessere Wahl, wenn lesbare Replikate oder mehr als zwei Kopien der Datenbank benötigt werden."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Datenreplikationstechniken für Hochverfügbarkeit {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

Datenreplikationstechniken auf Datenbank-, Festplatten- und Dateiebene im Vergleich, und wie SafeKit synchrone Replikation und Failover ohne gemeinsamen Speicher bietet.

</div>

![Datenreplikationstechniken für Hochverfügbarkeit auf Datenbank-, Datei- und Datenträgerebene](/images/en/safekit-data-replication-techniques.webp)

</div>

![Datenreplikation auf Datenbank-, Festplatten- und Dateiebene mit SafeKit](/images/de/data-replication-techniques.svg "w:728")

## Datenreplikationstechniken auf Datenbankebene, Festplattenebene oder Dateiebene? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### Übersicht {#overview}

Dieser Artikel vergleicht die Vor- und Nachteile von Datenreplikationstechniken auf Datenbank-, Festplatten- und Dateiebene in Hochverfügbarkeitsclustern. Dabei werden drei Kriterien betrachtet: Failover, Failback und Einfachheit der Implementierung.


Die folgenden Vergleichstabellen erläutern detailliert die von SafeKit, einem Softwareprodukt für Hochverfügbarkeit, implementierten Datenreplikationstechniken.

### Was ist die Datenreplikationstechnik auf Datenbankebene? {#what-is-the-data-replication-technique-at-database-level}

Das Datenbankmanagementsystem repliziert seine Protokolldateien zwischen zwei Servern. Ein Beispiel hierfür ist das [SQL Server Transaktionsprotokoll](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>).

Die am häufigsten eingesetzten Datenbank-Replikationsfunktionen sind Microsoft SQL Server Always On-Verfügbarkeitsgruppen, Oracle Data Guard, die PostgreSQL Streaming-Replikation und MySQL InnoDB Cluster. Sie replizieren das Transaktionsprotokoll auf einen oder mehrere Standby-Server, und ihr automatisches Failover erfordert in der Regel zusätzliche Komponenten:

| Datenbankreplikation | Synchroner Modus | Automatisches Failover | Wichtigste Voraussetzungen |
|---|---|---|---|
| SQL Server Always On-Verfügbarkeitsgruppen | Ja (synchroner Commit) | Ja | Windows Server Failover Clustering (Pacemaker unter Linux). In der Standard Edition sind Basis-Verfügbarkeitsgruppen auf 2 Replikate und 1 Datenbank pro Gruppe begrenzt |
| Oracle Data Guard | Ja (Maximum Availability oder Maximum Protection) | Ja, mit Fast-Start Failover | Enterprise Edition. Observer auf einem dritten Computer. Flashback Database, um die frühere Primärdatenbank automatisch wieder einzugliedern |
| PostgreSQL Streaming-Replikation | Ja, wenn synchrone Standby-Server konfiguriert sind | Nicht integriert | Externes Tool wie Patroni (mit einem etcd-Cluster), repmgr oder pg_auto_failover |
| MySQL InnoDB Cluster (Group Replication) | Ja (Konsens zwischen den Mitgliedern) | Ja | Mindestens 3 MySQL-Instanzen, um einen Ausfall zu tolerieren. MySQL Router zur Umleitung der Clients |

Ein automatisches Failover erfordert eine synchrone Replikation. Andernfalls gehen die Daten der zuletzt bestätigten Transaktionen auf dem sekundären Server nach einem Failover verloren.

Diese Technik repliziert eine Datenbank, aber nicht die anderen Daten einer Anwendung. Das Failover vieler Anwendungen erfordert jedoch auch die Replikation anderer Daten, wie z. B. Konfigurationsdateien.

Wenn ein Server abstürzt und einige Datenbankdateien verliert, ist das Failback nicht automatisch. Ein erfahrener DBA muss die Datenbank auf dem ausgefallenen Server wiederherstellen. Wenn die Datenbankdateien intakt sind, können einige Produkte die frühere Primärdatenbank automatisch wieder eingliedern, zum Beispiel Oracle Data Guard mit Flashback Database.

### Was ist die Datenreplikationstechnik auf Festplattenebene? {#what-is-the-data-replication-technique-at-disk-level}

Die Änderungen innerhalb einer Festplatte werden zwischen zwei Servern repliziert. Ein Beispiel hierfür ist die [Open-Source-Software DRBD](<https://linbit.com/drbd/>).

Um Datenverluste bei einem automatischen Failover zu vermeiden, muss die Replikation zwischen den Datenträgern synchron erfolgen.

Diese Technik kann Datenbanken sowie andere Dateien replizieren. Sie hat jedoch einen starken Einfluss auf die Organisation von Anwendungsdaten. Alle Daten müssen auf der replizierten Festplatte gespeichert werden. Dies kann unmöglich sein, wenn sich einige zu replizierende Daten auf der Systemfestplatte befinden, da jeder Server seine eigene Systemfestplatte behalten muss.

Für die Konfiguration eines replizierten Datenträgers mit einem Dateisystem sind spezielle Kenntnisse erforderlich. Kenntnisse sind auch erforderlich, um die Anwendungsdaten auf den replizierten Datenträger zu verschieben.

### Was ist die Datenreplikationstechnik auf Dateiebene? {#what-is-the-data-replication-technique-at-file-level}

Die Änderungen in den Dateien werden zwischen zwei Servern repliziert. Ein Beispiel hierfür ist die [Hochverfügbarkeitssoftware SafeKit](</de/>).

Um Datenverluste bei automatischem Failover zu vermeiden, ist [eine synchrone Echtzeitreplikation](</de/best-practises/synchronous-replication-vs-asynchronous-replication/>) erforderlich.

Diese Technik kann Datenbanken sowie andere Dateien replizieren. Sie hat keine Auswirkungen auf die Datenorganisation einer Anwendung. Beispielsweise funktioniert die Echtzeit-Dateireplikation auch dann, wenn sich die Anwendungsdaten auf der Systemfestplatte befinden.

Die Lösung ist sehr einfach zu konfigurieren. Sie müssen lediglich die Pfade der zu replizierenden Verzeichnisse konfigurieren.

## Vergleichstabellen zwischen Datenreplikationstechniken {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-de  %}}

## FAQ: Datenbankreplikation oder Dateireplikation {#faq-database-replication-vs-file-replication}

### Wie schneidet SafeKit im Vergleich zu SQL Server Always On, Oracle Data Guard oder der PostgreSQL- bzw. MySQL-Replikation ab? {#how-does-safekit-compare-with-database-replication}

**SafeKit repliziert die gesamte Anwendung, nicht nur die Datenbank, auf zwei Servern und mit Standard-Editionen der Datenbanken.** SQL Server Always On-Verfügbarkeitsgruppen, Oracle Data Guard, die PostgreSQL Streaming-Replikation und MySQL InnoDB Cluster replizieren das Transaktionsprotokoll einer einzigen Datenbank-Engine. Ihr automatisches Failover erfordert in der Regel zusätzliche Komponenten: Windows Server Failover Clustering für SQL Server, die Enterprise Edition und einen Observer auf einem dritten Computer für Oracle Data Guard, ein externes Tool wie Patroni für PostgreSQL und mindestens drei Instanzen für MySQL InnoDB Cluster. SafeKit repliziert die Datenbankdateien zusammen mit den Konfigurationsdateien und anderen Anwendungsdaten synchron und in Echtzeit. Es startet die Datenbank und die Anwendungsdienste auf dem anderen Server neu und resynchronisiert den ausgefallenen Server automatisch, wenn er zurückkehrt. Die native Datenbankreplikation bleibt die bessere Wahl, wenn lesbare Replikate oder mehr als zwei Kopien der Datenbank benötigt werden.

Microsoft, SQL Server und Windows Server sind Marken der Microsoft Corporation. Oracle und MySQL sind eingetragene Marken von Oracle und/oder seinen verbundenen Unternehmen. PostgreSQL ist eine eingetragene Marke der PostgreSQL Community Association of Canada. DRBD ist eine eingetragene Marke von LINBIT.

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}