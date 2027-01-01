---
title: "Firebird: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Firebird-Hochverfügbarkeit mit SafeKit: synchrone Replikation auf 2 Knoten und automatisches Failover von Server und Datenbanken unter Windows oder Linux, ohne SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer Firebird-Umgebung schützt, So funktioniert das Modul firebird.safe, Ablauf eines Firebird-Failovers, Native Hochverfügbarkeit für Firebird und SafeKit, Wann SafeKit für Firebird nicht die richtige Wahl ist, FAQ zur Firebird-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird: Hochverfügbarkeit ohne Datenverlust {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt Firebird mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet Firebird auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für Firebird: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-firebird-1024.svg "w:512")

## Was SafeKit in einer Firebird-Umgebung schützt {#what-safekit-protects-firebird}

Firebird wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die Firebird-Software. Es repliziert die Verzeichnisse, die Folgendes enthalten:

  * Ihre **Datenbankdateien** (`.fdb`),
  * die Konfigurationsdateien, die Sie ändern, zum Beispiel `databases.conf`, wenn Sie deren Verzeichnis hinzufügen.

Eine Firebird-Datenbank ist eine einzelne Datei, die sich bei jedem Schreibvorgang ändert. SafeKit repliziert jeden Schreibvorgang synchron, auf Byte-Ebene.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit Firebird. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Schnellinstallationsanleitung: Firebird (firebird.safe) ></a>

## So funktioniert das Modul firebird.safe {#firebird-safe-module}

Das Modul **firebird.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für Firebird. Es gibt sie für Windows und für Linux. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Windows | Linux |
|---|---|---|
| Von SafeKit gestartete Firebird-Dienste (Makro SERVICES) | Standardmäßig `Firebird Server - DefaultInstance`. | Standardmäßig `firebird`. Geben Sie den Namen Ihres systemd-Dienstes ein, falls er abweicht. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. | SafeKit **deaktiviert** den Start dieser Dienste beim Booten. |
| Prozess-Checker | Überwacht `firebird.exe`. | Überwacht `firebird`. |
| Virtuelle IP-Adresse | Clients und Anwendungen verbinden sich mit ihr, standardmäßig über Port 3050. | Wie unter Windows. |
| Replizierte Verzeichnisse | Standardmäßig das Verzeichnis der Beispieldatenbank von Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Ersetzen Sie es durch die Verzeichnisse Ihrer Datenbanken. | Standardmäßig `/opt/firebird/examples/empbuild`. Ersetzen Sie es durch die Verzeichnisse Ihrer Datenbanken. |

Um weitere Dienste mit Firebird neu zu starten, fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer Firebird-basierten Anwendung {#firebird-based-application}

Wenn Ihre Anwendung Firebird verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den Firebird-Diensten. SafeKit startet sie nach Firebird, stoppt sie vor Firebird und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der Firebird-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker `firebird` des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen Firebird-Lösungen. Die Firebird-Replikation schützt nur die Datenbank und bietet kein automatisches Failover: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines Firebird-Failovers {#firebird-failover-sequence}

  1. **Normalbetrieb:** Firebird läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den replizierten Verzeichnissen in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein Firebird-Prozess aus, startet SafeKit Firebird zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die Firebird-Dienste.
  4. **Wiederherstellung:** Firebird startet und öffnet die Datenbanken. Da jeder Schreibvorgang synchron repliziert wurde, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Firebird läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Wiederherstellung von Firebird.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für Firebird und SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Firebird replication | Nein: manuell oder mit einem externen Tool | 2 Server | Nur die Datenbank; synchron oder asynchron (ab Firebird 4)  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

## Wann SafeKit für Firebird nicht die richtige Wahl ist {#firebird-safekit-limits}

  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) oder [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): Firebird wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Sie müssen die Dienste, Checker und Verzeichnisse von Firebird nicht konfigurieren: Der gesamte Server wird unverändert geschützt. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Firebird](/de/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## FAQ zur Firebird-Hochverfügbarkeit {#firebird-ha-faq}

### Welche Firebird-Versionen unterstützt SafeKit? {#firebird-versions}

SafeKit hängt nicht von der Firebird-Version ab. Es startet den Firebird-Dienst und repliziert die Datenbankdateien. Die Standardwerte des Moduls gelten für Firebird 3.0: Passen Sie den Dienstnamen und die Verzeichnisse an Ihre Version an.

### Bietet die Firebird-Replikation ein automatisches Failover? {#firebird-native-failover}

Nein. Ab Firebird 4 wird die Datenbank repliziert, aber die Umschaltung auf das Replikat erfolgt manuell oder erfordert ein externes Tool. SafeKit ergänzt das automatische Failover, die virtuelle IP-Adresse und die Replikation der Anwendung.

### Kann SafeKit auch die Anwendung schützen, die Firebird verwendet? {#firebird-application-protection}

Ja. Siehe [Schutz einer Firebird-basierten Anwendung](#firebird-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Firebird (firebird.safe)](/de/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MariaDB](/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}