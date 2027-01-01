---
title: "Hyper-V-Failover-Cluster ohne Shared Storage"
canonical: "https://safekit.eviden.com/de/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Hyper-V-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover virtueller Maschinen auf 2 Servern, ohne SAN, Zeugen oder Active Directory."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer Hyper-V-Umgebung schützt, So funktioniert das Modul hyperv.safe, Ablauf eines Hyper-V-Failovers, Native Hochverfügbarkeit für Hyper-V und SafeKit, VM-HA-Lösungen am Markt im Vergleich, Wann SafeKit für Hyper-V nicht die richtige Wahl ist, FAQ zur Hyper-V-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Hyper-V-Failover-Cluster ohne Shared Storage {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Hochverfügbarkeit für Hyper-V ohne SAN: SafeKit repliziert virtuelle Maschinen in Echtzeit zwischen zwei Servern und startet sie bei einem Ausfall automatisch neu.

</div>

![Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit-Hyper-V-Hochverfügbarkeitscluster: VM-Replikation in Echtzeit und automatisches Failover](/images/de/safekit-vm-repli-720-720.svg "w:512")

## Was SafeKit in einer Hyper-V-Umgebung schützt {#safekit-hyperv-ha-cluster}

Die Hyper-V-Rolle ist auf beiden Windows-Servern installiert. SafeKit repliziert das Verzeichnis jeder virtuellen Maschine (VM). Dieses Verzeichnis muss **alle Dateien der VM** enthalten:

  * die **VM-Konfiguration** (`.vmcx`, `.vmrs`),
  * die **virtuellen Festplatten** (`.vhdx`),
  * die **Produktionsprüfpunkte** der VM.

Die VM wird nur auf einem Server erstellt. Auf dem anderen Server legen Sie nur ihr leeres Verzeichnis an. Beim Failover registriert SafeKit die VM auf dem anderen Server in Hyper-V aus der replizierten Konfiguration und startet sie anschließend.

Die Replikation ist synchron und erfolgt auf Byte-Ebene, einschließlich der NTFS-Berechtigungen der Dateien. Ein Schreibvorgang in der virtuellen Festplatte wird erst bestätigt, wenn er auf beiden Servern vorliegt. Von der VM geschriebene Daten gehen daher nie verloren (RPO = 0).

Die VM behält ihre eigene IP-Adresse. Nach einem Failover startet sie auf dem anderen Server mit derselben IP-Adresse neu: Sie konfigurieren keine virtuelle IP-Adresse. Beide Server müssen sich im selben LAN oder VLAN befinden, mit denselben Namen der virtuellen Switches.

Jede VM läuft in einem eigenen SafeKit-Modul (bis zu 32 VMs). Sie wählen den primären Server jeder VM, sodass auf beiden Servern VMs laufen können (Aktiv-Aktiv).

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Schnellinstallationsanleitung: Hyper-V (hyperv.safe) ></a>

## So funktioniert das Modul hyperv.safe {#hyperv-safe-module}

Das Modul **hyperv.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für Hyper-V unter Windows. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Wert in hyperv.safe |
|---|---|
| `VM_PATH` | Das Stammverzeichnis der replizierten Verzeichnisse, zum Beispiel `D:\Repli-Hyper-V`. |
| `VM_NAME` | Der Hyper-V-Name der VM, zum Beispiel `VM1`. SafeKit repliziert das Verzeichnis `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` und `FORCE_STOP` | Standardmäßig `stop`: Das Gastbetriebssystem wird heruntergefahren. `save` speichert den Zustand der VM, und `off` schaltet sie aus. |
| Start | `start_prim` startet den Hyper-V-Verwaltungsdienst, registriert die VM, falls sie auf diesem Server noch nicht bekannt ist, und startet sie. Schlägt ein normaler Start fehl, löscht das Skript den gespeicherten Zustand und startet die VM erneut. |
| Start beim Booten | SafeKit setzt die **Automatic Start Action** der VM auf **Nothing**: SafeKit startet die VM, nicht der Hyper-V-Host. |
| VM-Checker | Ein benutzerdefinierter Checker (`vmcheck.ps1`) verwendet den **Hyper-V Heartbeat Service** der VM. Reagiert die VM nicht mehr (blockiert, abgestürzt oder gestoppt), startet SafeKit sie auf demselben Server neu. Nach 3 Neustarts innerhalb von 24 Stunden wird für die VM ein Failover auf den anderen Server durchgeführt. Mit der Aktion `stopstart` erfolgt das Failover sofort. Der Checker wartet 50 Sekunden auf den Start der VM (`-InitialGrace 10`, in Schritten von 5 Sekunden). |
| Vorhandene VM | Liegen die Dateien einer VM in mehreren Verzeichnissen, exportieren Sie die VM in ein einziges Verzeichnis und importieren Sie sie erneut. Das Skript `preparevm.ps1` des Moduls erledigt das für Sie. |

Das replizierte Verzeichnis muss auf einem **NTFS**-Volume liegen: ReFS wird nicht unterstützt. Verwenden Sie nur **Produktionsprüfpunkte**: Standardprüfpunkte werden nicht unterstützt.

Die Skripte des Moduls sind für jede Hyper-V-VM generisch. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Reihenfolge benötigen, können Sie die Skripte in der Webkonsole anpassen.

### Schutz der Anwendungen, die in der VM laufen {#hyperv-applications-in-the-vm}

Bei Hochverfügbarkeit auf VM-Ebene startet SafeKit die gesamte VM neu: das Betriebssystem, die Anwendungen und ihre Daten. Sie müssen die Anwendungen nicht kennen.

Der VM-Checker erkennt, dass die VM gestoppt, abgestürzt oder blockiert ist. Eine Anwendung, die in einer laufenden VM ausfällt, erkennt er nicht. Um sie zu erkennen:

  * **TCP-Checker:** Fügen Sie einen TCP-Checker für die IP-Adresse der VM und den Port der Anwendung hinzu.
  * **Benutzerdefinierter Checker:** Fügen Sie ein Skript hinzu, das die Anwendung testet, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage.

Erkennt ein Checker einen Fehler, startet SafeKit die VM auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

## Ablauf eines Hyper-V-Failovers {#safekit-hyperv-ha-how-it-works}

  1. **Normalbetrieb:** Die VM läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den VM-Dateien in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Reagiert die VM nicht mehr auf den Hyper-V-Heartbeat, startet SafeKit sie zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server registriert die VM bei Bedarf in Hyper-V und startet sie aus seiner aktuellen Kopie der VM-Dateien.
  4. **Wiederherstellung:** Das Gastbetriebssystem bootet wie nach einem Stromausfall. Die Dateisysteme und die Datenbanken in der VM führen ihre normale Crash-Recovery durch. Da jeder Schreibvorgang synchron repliziert wurde, gehen keine festgeschriebenen Daten verloren.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Die VM läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Bootzeit der VM.

Über die Webkonsole können Sie eine VM auch für eine geplante Wartung auf den anderen Server verschieben. SafeKit fährt die VM sauber herunter und startet sie auf dem anderen Server. Das ist keine Livemigration: Die VM startet neu.

## Native Hochverfügbarkeit für Hyper-V und SafeKit {#safekit-hyperv-ha-comparison}

Windows Server bietet native Optionen für Hochverfügbarkeit von Hyper-V. Sie sind die richtige Wahl für große Cluster mit vielen Hosts und Livemigration. **SafeKit** ist einfacher, wenn Sie einen Hyper-V-Cluster mit 2 Servern ohne gemeinsamen Speicher, ohne Quorumzeugen und ohne Active Directory möchten.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering auf einem SAN | Ja | 2 Server + gemeinsamer Speicher + Quorumzeuge | Active Directory in der Regel erforderlich (Arbeitsgruppencluster werden für Hyper-V seit Windows Server 2025 unterstützt)  
Hyper-V + Storage Spaces Direct | Ja | 2 Server + Quorumzeuge | Windows Server Datacenter Edition  
Hyper-V Replica | Nein: manuelles Failover | 2 Server | Asynchrone Replikation alle 30 Sekunden, 5 oder 15 Minuten: Aktuelle Daten können verloren gehen  
SafeKit | Ja | 2 Server | Synchrone Dateireplikation und VM-Failover in einem Produkt; kein Zeuge, kein Active Directory; Hyper-V unter Windows Server oder Windows 11

{{%  insert-safekit-comparison-vm-ha-de  %}}

## Wann SafeKit für Hyper-V nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen mehr als zwei Hosts oder Livemigration zwischen vielen Hosts:** Verwenden Sie Windows Server Failover Clustering mit gemeinsamem Speicher oder Storage Spaces Direct.
  * **Die Anwendung verträgt keinen Neustart der VM:** Ein SafeKit-Failover startet die VM neu. Für ein kürzeres Failover schützen Sie die Anwendung selbst mit einem Modul auf Anwendungsebene, zum Beispiel dem Modul für [SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **Die VM-Dateien liegen auf ReFS oder verwenden Standardprüfpunkte:** Verschieben Sie sie auf ein NTFS-Volume und verwenden Sie Produktionsprüfpunkte.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation, etwa Hyper-V Replica.
  * **Die VMs sind sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Hyper-V](/de/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## FAQ zur Hyper-V-Hochverfügbarkeit {#hyperv-ha-faq}

### Benötige ich Active Directory, ein SAN oder einen Quorumzeugen? {#hyperv-no-ad-san-witness}

Nein. SafeKit verwendet nicht Windows Server Failover Clustering. Die beiden Server können sich in einer Arbeitsgruppe befinden, nur mit lokalen Festplatten. Ein Split-Brain-Checker ersetzt den Quorumzeugen.

### Können auf beiden Servern gleichzeitig VMs laufen? {#hyperv-active-active}

Ja. Stellen Sie für jede VM ein Modul hyperv.safe bereit und wählen Sie ihren primären Server. Zum Beispiel läuft VM 1 auf Server 1 und VM 2 auf Server 2. Jede VM wird auf den anderen Server repliziert und unabhängig umgeschaltet.

### Behält die VM nach einem Failover ihre IP-Adresse? {#hyperv-ip-address}

Ja. Die VM startet auf dem anderen Server mit derselben IP-Adresse neu. Beide Server müssen sich im selben LAN oder VLAN befinden, und die von der VM verwendeten virtuellen Switches müssen auf beiden Servern dieselben Namen haben.

### Was überwacht der VM-Checker? {#hyperv-heartbeat-checker}

Er verwendet den Hyper-V Heartbeat Service, einen Integrationsdienst, der in der VM läuft. Antwortet die VM nicht auf den Heartbeat, startet SafeKit sie neu. Für Wartungsarbeiten setzen Sie den Checker aus, bevor Sie die VM stoppen oder einen Prüfpunkt wiederherstellen.

### Welche Gastbetriebssysteme werden unterstützt? {#hyperv-guest-os}

SafeKit ist vom Gastbetriebssystem unabhängig. Es repliziert die VM-Dateien und startet die VM mit Hyper-V, sodass Windows- und Linux-VMs auf dieselbe Weise geschützt sind. Der VM-Checker verwendet den Hyper-V Heartbeat Service: Lassen Sie die Hyper-V-Integrationsdienste in der VM aktiviert. Sie sind in Windows und in aktuelle Linux-Kernel integriert.

### Kann ich die Anwendung in der VM schützen? {#hyperv-application-protection}

Ja. Siehe [Schutz der Anwendungen, die in der VM laufen](#hyperv-applications-in-the-vm).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Hyper-V (hyperv.safe)](/de/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Hochverfügbarkeit für KVM](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit auf VM-Ebene oder auf Anwendungsebene: Was ist die richtige Wahl?](/de/best-practises/vm-ha-vs-application-ha/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

Microsoft, Windows Server und Hyper-V sind Marken der Microsoft-Unternehmensgruppe.

{{%  insert-safekit-4-buttons-de  %}}