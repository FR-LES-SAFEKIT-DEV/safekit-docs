---
title: "SQL Server: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "SQL Server-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover auf 2 Knoten für jede Edition, auch Express und Standard, ohne SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer SQL Server-Umgebung schützt, So funktioniert das Modul sqlserver.safe, Ablauf eines SQL Server-Failovers, Native Hochverfügbarkeit für SQL Server und SafeKit, Wann SafeKit für SQL Server nicht die richtige Wahl ist, FAQ zur SQL Server-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server: Hochverfügbarkeit ohne Datenverlust {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt Microsoft SQL Server mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet SQL Server auf dem anderen Server neu. Die Lösung unterstützt alle SQL Server-Editionen.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für Microsoft SQL Server: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-sql-server-6-1024.svg "w:512")

## Was SafeKit in einer SQL Server-Umgebung schützt {#what-safekit-protects-sqlserver}

SQL Server wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die SQL Server-Software. Es repliziert nur die Verzeichnisse, die sich während des Betriebs von SQL Server ändern:

  * die **Datendateien** (`.mdf`, `.ndf`) Ihrer Datenbanken,
  * die **Transaktionsprotokolldateien** (`.ldf`),
  * die **Systemdatenbanken** (`master`, `msdb`, `model`), damit Anmeldungen (Logins), SQL Server Agent-Aufträge und Einstellungen auch auf dem anderen Server vorhanden sind.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit SQL Server. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Schnellinstallationsanleitung: SQL Server (sqlserver.safe) ></a>

## So funktioniert das Modul sqlserver.safe {#sqlserver-safe-module}

Das Modul **sqlserver.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für Microsoft SQL Server unter Windows. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Wert in sqlserver.safe |
|---|---|
| Von SafeKit gestartete SQL Server-Dienste (Makro SERVICES) | Standardmäßig `MSSQLServer`, für die Standardinstanz. Für eine benannte Instanz geben Sie `MSSQL$<instance>` ein. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. |
| Prozess-Checker | Überwacht `sqlservr.exe`. Stoppt der Prozess, startet SafeKit SQL Server neu. |
| Virtuelle IP-Adresse | Clients und Anwendungen verbinden sich mit ihr, zum Beispiel über Port 1433 für die Standardinstanz. |
| Replizierte Verzeichnisse | Standardmäßig die Verzeichnisse `DATA` und `Log` einer Standardinstanz von SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` und `...\MSSQL\Log`). Passen Sie sie an Ihre Version, Ihre Instanz und Ihre Datenbankverzeichnisse an. |

Um weitere Dienste mit SQL Server neu zu starten, zum Beispiel SQL Server Agent (`SQLSERVERAGENT` oder `SQLAgent$<instance>` für eine benannte Instanz), fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer SQL Server-basierten Anwendung {#sqlserver-based-application}

Wenn Ihre Anwendung SQL Server verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den SQL Server-Diensten. SafeKit startet sie nach SQL Server, stoppt sie vor SQL Server und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der SQL Server-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker `sqlservr.exe` des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen SQL Server-Lösungen. Always On-Verfügbarkeitsgruppen und Failoverclusterinstanzen schützen nur SQL Server: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines SQL Server-Failovers {#sqlserver-failover-sequence}

  1. **Normalbetrieb:** SQL Server läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den replizierten Verzeichnissen in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein SQL Server-Prozess aus, startet SafeKit SQL Server zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die SQL Server-Dienste.
  4. **Wiederherstellung:** SQL Server startet und führt seine normale Crash-Recovery anhand der Transaktionsprotokolle durch. Da die Protokolle synchron repliziert wurden, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. SQL Server läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Wiederherstellung von SQL Server.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für SQL Server und SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
SQL Server Always On availability groups | Ja | 2 Server + Quorumzeuge | Enterprise Edition (Basis-Verfügbarkeitsgruppen in der Standard Edition: eine Datenbank pro Gruppe)  
SQL Server Always On failover cluster instances | Ja | 2 Server + Quorumzeuge | Gemeinsamer Speicher  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

Mehr dazu: [SafeKit, eine Alternative zu Always On für SQL Server Express und Standard](</de/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Wann SafeKit für SQL Server nicht die richtige Wahl ist {#sqlserver-safekit-limits}

  * **Sie benötigen ein lesbares sekundäres Replikat** für Berichte oder Backups: Verwenden Sie Always On-Verfügbarkeitsgruppen (Enterprise Edition).
  * **Sie benötigen mehr als zwei Knoten:** Verwenden Sie Always On-Verfügbarkeitsgruppen oder eine Failoverclusterinstanz.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Prüfen Sie die Lizenzbedingungen von Microsoft für den sekundären Server. Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/): SQL Server wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für SQL Server](/de/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## FAQ zur SQL Server-Hochverfügbarkeit {#sqlserver-ha-faq}

### Funktioniert SafeKit mit SQL Server Express und Standard? {#sqlserver-express-standard}

Ja. SafeKit repliziert die Dateien der Datenbanken und funktioniert daher mit jeder SQL Server-Edition, auch mit Express. Always On-Verfügbarkeitsgruppen mit mehreren Datenbanken und lesbaren sekundären Replikaten setzen die Enterprise Edition voraus. Siehe auch [SafeKit, eine Alternative zu Always On für SQL Server Express und Standard](/de/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Kann ich eine benannte Instanz oder mehrere Instanzen schützen? {#sqlserver-named-instances}

Ja. Tragen Sie den Dienst jeder Instanz (`MSSQL$<instance>`) in der Liste SERVICES ein und nehmen Sie die Verzeichnisse jeder Instanz in die replizierten Verzeichnisse auf.

### Werden SQL Server Agent-Aufträge und Anmeldungen mit umgeschaltet? {#sqlserver-agent-logins}

Ja, wenn die Systemdatenbanken in den replizierten Verzeichnissen liegen. Fügen Sie den Dienst SQL Server Agent zur Liste SERVICES hinzu, damit die Aufträge auf dem neuen primären Server ausgeführt werden.

### Benötige ich Active Directory oder einen Windows-Failovercluster? {#sqlserver-no-ad}

Nein. SafeKit verwendet nicht Windows Server Failover Clustering und benötigt weder eine Domäne noch einen Quorumzeugen noch gemeinsamen Speicher.

### Kann SafeKit SQL Server unter Linux schützen? {#sqlserver-linux}

Ja. Das Modul sqlserver.safe ist für Windows bestimmt. Unter Linux gehen Sie vom generischen Modul **mirror.safe** aus: Tragen Sie den Dienst `mssql-server` in der Liste SERVICES ein, fügen Sie einen Checker für den Prozess `sqlservr` hinzu und replizieren Sie das Verzeichnis `/var/opt/mssql`, das die Datenbanken und ihre Protokolle enthält.

### Kann SafeKit auch die Anwendung schützen, die SQL Server verwendet? {#sqlserver-application-protection}

Ja. Siehe [Schutz einer SQL Server-basierten Anwendung](#sqlserver-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: SQL Server (sqlserver.safe)](/de/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MariaDB](/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hochverfügbarkeit für Firebird](/de/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

Microsoft und SQL Server sind Marken der Microsoft-Unternehmensgruppe.

{{%  insert-safekit-4-buttons-de  %}}