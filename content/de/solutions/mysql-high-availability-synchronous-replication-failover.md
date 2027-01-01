---
title: "MySQL: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "MySQL-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover auf 2 Knoten für Community oder Enterprise, ohne InnoDB Cluster oder SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer MySQL-Umgebung schützt, So funktioniert das Modul mysql.safe, Ablauf eines MySQL-Failovers, Native Hochverfügbarkeit für MySQL und SafeKit, Wann SafeKit für MySQL nicht die richtige Wahl ist, FAQ zur MySQL-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# MySQL: Hochverfügbarkeit ohne Datenverlust {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt MySQL mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet MySQL auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für MySQL: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-mysql-1024.svg "w:512")

## Was SafeKit in einer MySQL-Umgebung schützt {#what-safekit-protects-mysql}

MySQL wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die MySQL-Software. Es repliziert das **MySQL-Datenverzeichnis**, das Folgendes enthält:

  * die **Datenbanken** und die InnoDB-Tablespaces,
  * die **InnoDB-Redo-Logs** und die **Binärlogs** (Binary Logs),
  * unter Windows die Konfigurationsdatei `my.ini`, die standardmäßig im selben Verzeichnis liegt.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit MySQL. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Schnellinstallationsanleitung: MySQL (mysql.safe) ></a>

## So funktioniert das Modul mysql.safe {#mysql-safe-module}

Das Modul **mysql.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für MySQL. Es gibt sie für Windows und für Linux. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Windows | Linux |
|---|---|---|
| Von SafeKit gestartete MySQL-Dienste (Makro SERVICES) | Standardmäßig `mysql`. Geben Sie den Namen Ihres Dienstes ein, zum Beispiel `MySQL80`. | Standardmäßig `mysqld` (Red-Hat-Familie). Unter Debian und Ubuntu heißt der Dienst `mysql`. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. | SafeKit **deaktiviert** den Start dieser Dienste beim Booten. |
| Prozess-Checker | Überwacht `mysqld.exe`. | Überwacht `mysqld`. |
| Virtuelle IP-Adresse | Clients und Anwendungen verbinden sich mit ihr, standardmäßig über Port 3306. | Wie unter Windows. |
| Replizierte Verzeichnisse | Standardmäßig `C:\ProgramData\MySQL\MySQL Server 5.7`. Passen Sie es an Ihre Version an, zum Beispiel `MySQL Server 8.0`. | Standardmäßig `/var/lib/mysql`. |

Um weitere Dienste mit MySQL neu zu starten, fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer MySQL-basierten Anwendung {#mysql-based-application}

Wenn Ihre Anwendung MySQL verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den MySQL-Diensten. SafeKit startet sie nach MySQL, stoppt sie vor MySQL und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der MySQL-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker `mysqld` des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen MySQL-Lösungen. Die MySQL-Replikation und InnoDB Cluster schützen nur MySQL: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines MySQL-Failovers {#mysql-failover-sequence}

  1. **Normalbetrieb:** MySQL läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den replizierten Verzeichnissen in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein MySQL-Prozess aus, startet SafeKit MySQL zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die MySQL-Dienste.
  4. **Wiederherstellung:** MySQL startet und InnoDB führt seine normale Crash-Recovery anhand der Redo-Logs durch. Da die Redo-Logs synchron repliziert wurden, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. MySQL läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Wiederherstellung von MySQL.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für MySQL und SafeKit {#native-mysql-high-availability-vs-safekit}

MySQL bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
MySQL replication | Nein: manuell oder mit einem externen Tool | 2 Server | Nur die Datenbank  
MySQL InnoDB Cluster | Ja | 3 Server | Nur die Datenbank  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

## Wann SafeKit für MySQL nicht die richtige Wahl ist {#mysql-safekit-limits}

  * **Sie benötigen Lesereplikate**, um die Leselast zu verteilen: Verwenden Sie die MySQL-Replikation. Mit SafeKit ist der sekundäre Server eine Standby-Kopie, die MySQL nicht öffnet.
  * **Sie benötigen mehr als zwei Knoten oder Multi-Primary-Schreibzugriffe:** Verwenden Sie MySQL InnoDB Cluster.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Wenn Sie MySQL Enterprise Edition verwenden, prüfen Sie die Lizenzbedingungen von Oracle für den sekundären Server. Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) oder [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MySQL wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Sie müssen die Dienste, Checker und Verzeichnisse von MySQL nicht konfigurieren: Der gesamte Server wird unverändert geschützt. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für MySQL](/de/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## FAQ zur MySQL-Hochverfügbarkeit {#mysql-ha-faq}

### Funktioniert SafeKit mit MySQL Community Edition? {#mysql-community}

Ja. SafeKit repliziert die Dateien der Datenbanken und funktioniert daher mit MySQL Community Edition und MySQL Enterprise Edition.

### Benötige ich einen dritten Server? {#mysql-no-third-server}

Nein. InnoDB Cluster benötigt mindestens drei Server. SafeKit benötigt zwei Server, ohne Quorumzeugen.

### Funktioniert SafeKit auch mit MariaDB? {#mysql-mariadb}

Ja. Dasselbe Modul mysql.safe schützt MariaDB. Siehe [Hochverfügbarkeit für MariaDB](/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### Kann SafeKit auch die Anwendung schützen, die MySQL verwendet? {#mysql-application-protection}

Ja. Siehe [Schutz einer MySQL-basierten Anwendung](#mysql-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: MySQL (mysql.safe)](/de/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MariaDB](/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hochverfügbarkeit für Firebird](/de/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

Oracle und MySQL sind eingetragene Marken von Oracle und/oder seinen verbundenen Unternehmen.

{{%  insert-safekit-4-buttons-de  %}}