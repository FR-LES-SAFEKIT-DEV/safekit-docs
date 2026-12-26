---
title: "SafeKit: Installation und Einrichtung"
canonical: "https://safekit.eviden.com/de/training/safekit-installation-and-setup/"
description: "Die Installation von SafeKit: Paketinstallation, Konfiguration der Knoten im Cluster und Upgrade-Verfahren."
category: "training"
lang: "de"
topics: "Video ansehen, Überblick, Was Sie lernen werden, Videokapitel, Material herunterladen, Verwandte Seiten"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKit: Installation und Einrichtung"
schemaType: "TechArticle"
trainingui:
  duration: "Dauer"
  language: "Sprache"
  subtitles: "Untertitel"
  video_language: "Englisch"
  part_of: "Dieses Video ist Teil der kostenlosen SafeKit-Online-Schulung und -Zertifizierung"
  part_of_link: "Dieses Video ist Teil der kostenlosen SafeKit-Online-Schulung und -Zertifizierung"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKit-Installation"
    description: "Die Installation von SafeKit: Paketinstallation, Konfiguration der Knoten im Cluster und Upgrade-Verfahren."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Überblick"
        start: 0
      - name: "Voraussetzungen"
        start: 47
      - name: "SafeKit-Paket installieren"
        start: 223
      - name: "SafeKit-Knoten konfigurieren"
        start: 363
      - name: "Upgrade"
        start: 647
---

# SafeKit: Installation und Einrichtung {#safekit-installation-and-setup}

Die Installation von SafeKit: Paketinstallation, Konfiguration der Knoten im Cluster und Upgrade-Verfahren.

## Video ansehen {#watch-the-video}

{{< safekit-video >}}

## Überblick {#overview}

SafeKit wird auf zwei Knoten installiert, bei denen es sich um virtuelle Maschinen oder physische Server unter Windows oder Linux handeln kann. Dieses Video deckt das gesamte Verfahren ab, von den Voraussetzungen bis zum Upgrade eines bestehenden Clusters.

**Unter Windows** führen Sie das Installationsprogramm aus, wählen **Set console credentials and firewall rules now** und legen dann ein Passwort für den Benutzer **admin** der SafeKit-Konsole fest. Verwenden Sie auf allen Knoten dasselbe Passwort. Das Standard-Installationsverzeichnis lautet `C:/safekit/`: Schließen Sie es zusammen mit allen replizierten Ordnern von Virenscans aus.

**Unter Linux** laden Sie das Paket `safekit_xx.bin` herunter und führen es aus, um das rpm und das Skript `safekitinstall` zu extrahieren. Führen Sie anschließend `safekitinstall` aus. Beantworten Sie die automatische Firewall-Konfiguration mit **yes** und legen Sie das Passwort für die Webkonsole und den Standardbenutzer **admin** fest, ebenfalls auf allen Knoten identisch.

Installationspakete sind verfügbar für Windows Intel 64-Bit (EXE und MSI), Linux Intel 64-Bit und Linux ARM 64-Bit. Die kostenlose Version enthält alle SafeKit-Funktionen, und permanente Lizenzschlüssel können am Ende der Testphase aktiviert werden, ohne das Paket zu deinstallieren.

- Unterstützte Betriebssystemversionen: [Noch zu ergänzen]
- Netzwerkports, die zwischen den Knoten geöffnet werden müssen: [Noch zu ergänzen]
- Für die Installation erforderliche Administratorrechte: [Noch zu ergänzen]

Am Ende des Videos sind die Knoten im SafeKit-Cluster konfiguriert, und Sie wissen, wie Sie SafeKit aktualisieren. Für die Installation einer bestimmten Anwendung folgen Sie den [Schnellinstallationsanleitungen](/de/quick-install/).

## Was Sie lernen werden {#what-you-will-learn}

- Die Voraussetzungen, die vor der Installation zu prüfen sind
- Wie Sie das SafeKit-Paket installieren
- Wie Sie die SafeKit-Knoten konfigurieren
- Wie Sie SafeKit aktualisieren

## Videokapitel {#chapters}

Klicken Sie auf ein Kapitel, um das Video an dieser Stelle auf YouTube zu öffnen.

{{< safekit-video-chapters >}}

## Material herunterladen {#download}

- [PowerPoint-Folien (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [SafeKit-Schulungsplattform mit Quizfragen und kostenloser Zertifizierung](<https://training.my.evidian.com/>)

## Verwandte Seiten {#related}

- [SafeKit-Kurzanleitungen zur Installation](/de/quick-install/)
- [SafeKit installieren: Hochverfügbarkeit für Windows (mirror.safe)](/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [SafeKit installieren: Hochverfügbarkeit für Linux (mirror.safe)](/de/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [SafeKit 8.2 Benutzerhandbuch](/de/resources/safekit-user-guide-82/)
- [Kostenlose SafeKit-Testversion](/de/resources/safekit-free-trial/)
- [Alle SafeKit-Schulungsvideos](/de/training/)

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}
