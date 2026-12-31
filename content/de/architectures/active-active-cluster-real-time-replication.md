---
title: "Aktiv-Aktiv-Cluster mit Echtzeitreplikation"
canonical: "https://safekit.eviden.com/de/architectures/active-active-cluster-real-time-replication/"
description: "Aktiv-Aktiv-SafeKit-Cluster: Zwei Server sichern sich gegenseitig mit mehreren Mirror-Modulen, synchroner Replikation und gegenseitiger Ausfallsicherung."
category: "architectures"
lang: "de"
topics: "Wie funktioniert ein Aktiv-Aktiv-Cluster mit Echtzeit-Replikation?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 54 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Active-Active-Cluster mit SafeKit: Zwei Server führen jeweils eine eigene Anwendung aus, mit Echtzeitreplikation und gegenseitigem Failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Aktiv-Aktiv-Cluster mit Echtzeitreplikation {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

Aktiv-Aktiv-SafeKit-Cluster: Zwei Server sichern sich mit mehreren Mirror-Modulen gegenseitig ab, synchrone Replikation und gegenseitiges Failover unter Windows und Linux.

</div>

![Active-Active-Cluster mit SafeKit: Zwei Server führen jeweils eine eigene Anwendung aus, mit Echtzeitreplikation und gegenseitigem Failover](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## Wie funktioniert ein Aktiv-Aktiv-Cluster mit Echtzeit-Replikation? {#how-the-active-active-cluster-with-real-time-replication-works}

### Aktiv-Aktiv-Cluster mit Echtzeit-Replikation {#active--active-cluster-with-real-time-replication}

Zwei Server führen Anwendungen aus und sichern sich gegenseitig. Dies wird als gegenseitiges Failover bezeichnet: Jeder Server ist die Sicherung des anderen Servers. Jede Anwendung verwendet ihre eigenen replizierten Dateiverzeichnisse.


![SafeKit-Aktiv-Aktiv-Cluster mit Echtzeit-Replikation](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Wenn ein Server in einem Aktiv-Aktiv-Cluster ausfällt, werden alle Anwendungen auf dem verbleibenden Server ausgeführt. Wenn der ausgefallene Server neu gestartet wird, kehrt jede Anwendung zu ihrem primären Standardserver zurück.

### Wie funktioniert es? {#how-it-works}

Um einen Aktiv-Aktiv-Cluster mit SafeKit zu konfigurieren, stellen Sie einfach zwei Mirror-Module mit Echtzeit-Replikation bereit. Jedes Mirror-Modul hat seine eigene Konfiguration: eine virtuelle IP-Adresse, in Echtzeit replizierte Verzeichnisse und Neustart-Skripte.

Anmerkungen:

  * Für das Anwendungsfailover müssen beide Anwendungen (Appli1 und Appli2) auf jedem Server installiert sein.
  * Diese Architektur ist nicht auf zwei Anwendungen beschränkt. Sie können bis zu 25 Anwendungsmodule auf denselben beiden Servern bereitstellen.
  * Jedes Mirror-Modul verfügt über eine eigene virtuelle IP-Adresse, eigene replizierte Dateiverzeichnisse und eigene Wiederherstellungsskripte.


### Warum eignet sich ein Aktiv-Aktiv-Cluster besonders für virtuelle Maschinen und Container? {#why-active-active-suits-virtual-machines-and-containers}

Ein Aktiv-Aktiv-Cluster eignet sich besonders für Anwendungen, die in virtuellen Hyper-V- oder KVM-Maschinen oder in Docker- oder Podman-Containern laufen. Nach einem Failover laufen alle Anwendungen auf demselben Server. Da jede Anwendung in ihrer eigenen virtuellen Maschine oder ihrem eigenen Container isoliert ist, können sich die Anwendungen nicht gegenseitig stören: keine Konflikte bei Ports, Dateien, Bibliotheken, Versionen oder Systemeinstellungen.

SafeKit-Lösungen für diese Umgebungen:

  * [Hyper-V-Hochverfügbarkeit](</de/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [KVM-Hochverfügbarkeit](</de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Docker-Hochverfügbarkeit](</de/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Podman-Hochverfügbarkeit](</de/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Beispiel für einen Aktiv-Aktiv-Cluster {#example-of-an-active-active-cluster}

Die [Hyper-V](</de/solutions/hyper-v-replication-automatic-failover-load-balancing/>) oder [KVM](</de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)-Lösung ist ein Beispiel für einen Aktiv-Aktiv-Cluster. Diese Lösung bietet Replikation, automatisches Failover und Lastausgleich von virtuellen Maschinen. In diesem Cluster replizieren N Mirror-Module N virtuelle Maschinen zwischen zwei physischen Servern.

In dieser Konfiguration repliziert jedes Mirror-Modul eine vollständige virtuelle Maschine und startet sie bei einem Fehler neu.

Diese Art von Modul benötigt keine virtuelle IP-Adresse. Wenn die virtuelle Maschine auf dem anderen Server neu gestartet wird, wird ihre eigene IP-Adresse automatisch mitverschoben.

Bei dieser Architektur ist die kritische Anwendung in einer virtuellen Maschine installiert.


{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}