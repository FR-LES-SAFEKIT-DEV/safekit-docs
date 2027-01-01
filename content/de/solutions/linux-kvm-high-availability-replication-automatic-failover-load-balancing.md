---
title: "Linux-KVM-Failover-Cluster ohne Shared Storage"
canonical: "https://safekit.eviden.com/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "KVM-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover virtueller Linux-KVM-Maschinen auf 2 Servern, ohne SAN, Ceph oder DRBD."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer KVM-Umgebung schützt, So funktioniert das Modul kvm.safe, Ablauf eines KVM-Failovers, Native Hochverfügbarkeit für KVM und SafeKit, VM-HA-Lösungen am Markt im Vergleich, Wann SafeKit für KVM nicht die richtige Wahl ist, FAQ zur KVM-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Linux-KVM-Failover-Cluster ohne Shared Storage {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Hochverfügbarkeit für KVM ohne SAN: SafeKit repliziert virtuelle Linux-Maschinen in Echtzeit zwischen zwei Servern und startet sie bei einem Ausfall automatisch neu.

</div>

![Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit-KVM-Hochverfügbarkeitscluster: VM-Replikation in Echtzeit und automatisches Failover](/images/de/safekit-kvm-repli-720-720.svg "w:512")

## Was SafeKit in einer KVM-Umgebung schützt {#safekit-kvm-ha-cluster}

KVM und libvirt sind auf beiden Linux-Servern installiert. SafeKit repliziert das Verzeichnis jeder virtuellen Maschine (VM). Es enthält:

  * die **virtuellen Festplatten** der VM (Image-Dateien im Format `.qcow2` oder raw),
  * optional die libvirt-**Snapshot-Metadaten** der VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

Die VM-Definition (die libvirt-XML-Datei) wird nicht repliziert. Sie definieren die VM auf beiden Servern mit `virsh define`, aus derselben XML-Datei. Wenn Sie die VM-Konfiguration auf einem Server ändern, übernehmen Sie die Änderung auch auf dem anderen Server.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang in der virtuellen Festplatte wird erst bestätigt, wenn er auf beiden Servern vorliegt. Von der VM geschriebene Daten gehen daher nie verloren (RPO = 0).

Die VM behält ihre eigene IP-Adresse. Nach einem Failover startet sie auf dem anderen Server mit derselben IP-Adresse neu: Sie konfigurieren keine virtuelle IP-Adresse. Beide Server müssen sich im selben LAN oder VLAN befinden.

Jede VM läuft in einem eigenen SafeKit-Modul (bis zu 32 VMs). Sie wählen den primären Server jeder VM, sodass auf beiden Servern VMs laufen können (Aktiv-Aktiv).

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Schnellinstallationsanleitung: KVM (kvm.safe) ></a>

## So funktioniert das Modul kvm.safe {#kvm-safe-module}

Das Modul **kvm.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für KVM unter Linux. Sie legen in der SafeKit-Webkonsole zwei Werte fest, `VM_PATH` und `VM_NAME`:

| Einstellung | Wert in kvm.safe |
|---|---|
| `VM_PATH` | Standardmäßig `/var/lib/libvirt/images`: das Stammverzeichnis der replizierten Verzeichnisse. |
| `VM_NAME` | Standardmäßig `vm1`: der libvirt-Name der VM. SafeKit repliziert das Verzeichnis `VM_PATH/VM_NAME`. |
| Start | `start_prim` führt `virsh start` aus und prüft, ob die VM den Zustand `running` erreicht. Ist das nicht der Fall, protokolliert SafeKit den Fehler und stoppt das Modul. |
| Stopp | `stop_prim` führt `virsh shutdown` aus: Das Gastbetriebssystem wird sauber heruntergefahren. Ein erzwungener Stopp führt `virsh destroy --graceful` aus. |
| VM-Checker | Ein benutzerdefinierter Checker (`vmcheck`) liest alle 5 Sekunden den Zustand der VM mit `virsh domstate`. Läuft die VM nicht, startet SafeKit sie auf demselben Server neu. Nach 3 Neustarts innerhalb von 24 Stunden wird für die VM ein Failover auf den anderen Server durchgeführt. Mit der Aktion `stopstart` erfolgt das Failover sofort. |
| Start beim Booten | Deaktivieren Sie den libvirt-Autostart der VM auf beiden Servern (`virsh autostart <VM> --disable`): SafeKit startet die VM. |
| Snapshots | Um die libvirt-Snapshots der VM zu replizieren, aktivieren Sie das zweite replizierte Verzeichnis des Moduls (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Bevor Sie das Modul konfigurieren, legen Sie jede VM in einem eigenen Verzeichnis ab: Verschieben Sie zum Beispiel `vm1.qcow2` nach `/var/lib/libvirt/images/vm1/` und ändern Sie den Festplattenpfad mit `virsh edit`. Setzen Sie den Festplatten-Cache auf `none` (`cache='none'`), um die Datenintegrität nach einem Absturz zu gewährleisten.

Die Skripte `start_prim` und `stop_prim` sind für jede KVM-VM generisch. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Reihenfolge benötigen, können Sie die Skripte in der Webkonsole anpassen.

### Schutz der Anwendungen, die in der VM laufen {#kvm-applications-in-the-vm}

Bei Hochverfügbarkeit auf VM-Ebene startet SafeKit die gesamte VM neu: das Betriebssystem, die Anwendungen und ihre Daten. Sie müssen die Anwendungen nicht kennen.

Der VM-Checker erkennt, dass die VM gestoppt oder abgestürzt ist. Eine Anwendung, die in einer laufenden VM ausfällt, erkennt er nicht. Um sie zu erkennen:

  * **TCP-Checker:** Fügen Sie einen TCP-Checker für die IP-Adresse der VM und den Port der Anwendung hinzu.
  * **Benutzerdefinierter Checker:** Fügen Sie ein Skript hinzu, das die Anwendung testet, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage.

Erkennt ein Checker einen Fehler, startet SafeKit die VM auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

## Ablauf eines KVM-Failovers {#safekit-kvm-ha-how-it-works}

  1. **Normalbetrieb:** Die VM läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in ihren virtuellen Festplatten in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Stoppt die VM oder stürzt sie ab, startet SafeKit sie zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server startet die VM mit `virsh start`, aus seiner aktuellen Kopie der virtuellen Festplatten.
  4. **Wiederherstellung:** Das Gastbetriebssystem bootet wie nach einem Stromausfall. Die Dateisysteme und die Datenbanken in der VM führen ihre normale Crash-Recovery durch. Da jeder Schreibvorgang synchron repliziert wurde, gehen keine festgeschriebenen Daten verloren.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Die VM läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Bootzeit der VM.

Über die Webkonsole können Sie eine VM auch für eine geplante Wartung auf den anderen Server verschieben. SafeKit fährt die VM sauber herunter und startet sie auf dem anderen Server. Das ist keine Livemigration: Die VM startet neu.

## Native Hochverfügbarkeit für KVM und SafeKit {#safekit-kvm-ha-comparison}

Unter Linux gibt es mehrere Hochverfügbarkeits-Stacks für KVM. Sie sind die richtige Wahl für große Cluster mit vielen Hosts und Livemigration. **SafeKit** ist einfacher, wenn Sie einen KVM-Cluster mit 2 Servern ohne gemeinsamen Speicher, ohne verteilten Speicher und ohne Quorum-Gerät möchten.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Pacemaker + DRBD | Ja | 2 Server + Fencing (STONITH), oft ein Quorum-Gerät | Mehrere zu konfigurierende Komponenten: Corosync, Pacemaker, DRBD, libvirt-Ressource  
Proxmox VE HA + Ceph | Ja | 3 Server | Verteilter Speicher (Ceph)  
Proxmox VE HA + ZFS-Replikation | Ja | 3 Server (oder 2 + ein externes QDevice) | Asynchrone Replikation im Abstand von mindestens einer Minute: Seit der letzten Replikation geschriebene Daten können verloren gehen  
SafeKit | Ja | 2 Server | Synchrone Dateireplikation und VM-Failover in einem Produkt; kein Quorum-Gerät

{{%  insert-safekit-comparison-vm-ha-de  %}}

## Wann SafeKit für KVM nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen mehr als zwei Hosts oder Livemigration zwischen vielen Hosts:** Verwenden Sie einen KVM-Cluster mit gemeinsamem oder verteiltem Speicher, etwa Proxmox VE mit Ceph.
  * **Die Anwendung verträgt keinen Neustart der VM:** Ein SafeKit-Failover startet die VM neu. Für ein kürzeres Failover schützen Sie die Anwendung selbst mit einem Modul auf Anwendungsebene, zum Beispiel dem Modul für [PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/) oder [MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **Die virtuellen Festplatten sind keine Dateien:** SafeKit repliziert Verzeichnisse mit Dateien. VM-Festplatten auf logischen LVM-Volumes, Ceph RBD oder iSCSI-LUNs müssen zuerst in Image-Dateien konvertiert werden.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die VMs sind sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für KVM](/de/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## FAQ zur KVM-Hochverfügbarkeit {#kvm-ha-faq}

### Benötige ich gemeinsamen Speicher, Ceph oder DRBD? {#kvm-no-shared-storage}

Nein. SafeKit repliziert die VM-Dateien zwischen den lokalen Festplatten der beiden Server. Es gibt kein SAN, keinen verteilten Speicher und keine separate Replikationsschicht zu verwalten.

### Können auf beiden Servern gleichzeitig VMs laufen? {#kvm-active-active}

Ja. Stellen Sie für jede VM ein Modul kvm.safe bereit und wählen Sie ihren primären Server. Zum Beispiel läuft VM 1 auf Server 1 und VM 2 auf Server 2. Jede VM wird auf den anderen Server repliziert und unabhängig umgeschaltet.

### Behält die VM nach einem Failover ihre IP-Adresse? {#kvm-ip-address}

Ja. Die VM startet auf dem anderen Server mit derselben IP-Adresse neu. Beide Server müssen sich im selben LAN oder VLAN befinden.

### Welche Gastbetriebssysteme werden unterstützt? {#kvm-guest-os}

SafeKit ist vom Gastbetriebssystem unabhängig. Es repliziert die virtuellen Festplatten und startet die VM mit libvirt, sodass Linux- und Windows-VMs auf dieselbe Weise geschützt sind.

### Kann ich die Anwendung in der VM schützen? {#kvm-application-protection}

Ja. Siehe [Schutz der Anwendungen, die in der VM laufen](#kvm-applications-in-the-vm).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: KVM (kvm.safe)](/de/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hochverfügbarkeit für Hyper-V](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit auf VM-Ebene oder auf Anwendungsebene: Was ist die richtige Wahl?](/de/best-practises/vm-ha-vs-application-ha/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}