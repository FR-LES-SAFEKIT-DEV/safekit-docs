---
title: "SafeKit-Farm-Cluster: Demo der Netzwerk-Lastverteilung"
canonical: "https://safekit.eviden.com/de/training/farm-cluster-network-load-balancing-demo/"
description: "Wie SafeKit einen Farm-Cluster mit Netzwerk-Lastverteilung und automatischem Failover umsetzt."
category: "training"
lang: "de"
topics: "Video ansehen, Überblick, Was Sie lernen werden, Videokapitel, Material herunterladen, Verwandte Seiten"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "SafeKit-Farm-Cluster: Demo der Netzwerk-Lastverteilung"
schemaType: "TechArticle"
trainingui:
  duration: "Dauer"
  language: "Sprache"
  subtitles: "Untertitel"
  video_language: "Englisch"
  part_of: "Dieses Video ist Teil der kostenlosen SafeKit-Online-Schulung und -Zertifizierung"
  part_of_link: "Dieses Video ist Teil der kostenlosen SafeKit-Online-Schulung und -Zertifizierung"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Hochverfügbare Farm-Cluster bereitstellen"
    description: "Wie SafeKit einen Farm-Cluster mit Netzwerk-Lastverteilung und automatischem Failover umsetzt."
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "2 Knoten mit Apache"
        start: 0
      - name: "Cluster und farm.safe-Modul konfigurieren"
        start: 12
      - name: "Netzwerk-Lastverteilung starten und testen, Failover bei Absturz"
        start: 153
---

# SafeKit-Farm-Cluster: Demo der Netzwerk-Lastverteilung {#farm-cluster-network-load-balancing-demo}

Wie SafeKit einen Farm-Cluster mit Netzwerk-Lastverteilung und automatischem Failover umsetzt.

## Video ansehen {#watch-the-video}

{{< safekit-video >}}

## Überblick {#overview}

Wie SafeKit einen Farm-Cluster mit Netzwerk-Lastverteilung und automatischem Failover umsetzt.

Das Szenario verwendet zwei Knoten mit dem Webserver Apache. Sie konfigurieren den Cluster und das Modul farm.safe, starten das Modul und prüfen, wie der Netzwerkverkehr auf die Knoten verteilt wird. Das letzte Kapitel testet das Failover beim Absturz eines Knotens: Der verbleibende Knoten bedient weiterhin die Anfragen.

Das Video ist in 3 Kapitel unterteilt: 2 Knoten mit Apache, Cluster und farm.safe-Modul konfigurieren und Netzwerk-Lastverteilung starten und testen, Failover bei Absturz.

Das Video dauert 5:04 und ist in englischer Sprache. Das im Video verwendete Demonstrationsvideo kann unten heruntergeladen werden. Weiterführende Informationen finden Sie auf den verwandten Seiten am Ende dieser Seite, oder machen Sie die kostenlosen Quizfragen auf der SafeKit-Schulungsplattform.

## Was Sie lernen werden {#what-you-will-learn}

- Wie Sie den Cluster und das Modul farm.safe konfigurieren
- Wie die Netzwerk-Lastverteilung den Datenverkehr verteilt
- Wie Sie das Failover bei einem Absturz testen

## Videokapitel {#chapters}

Klicken Sie auf ein Kapitel, um das Video an dieser Stelle auf YouTube zu öffnen.

{{< safekit-video-chapters >}}

## Material herunterladen {#download}

- [Demonstrationsvideo (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [SafeKit-Schulungsplattform mit Quizfragen und kostenloser Zertifizierung](<https://training.my.evidian.com/>)

## Verwandte Seiten {#related}

- [SafeKit-Farm-Cluster: Netzwerk-Lastverteilung und Failover](/de/architectures/network-load-balancing-cluster/)
- [Apache: integrierte Lastverteilung und Failover](/de/solutions/apache-load-balancing-failover-2/)
- [Virtuelle IP-Adresse eines SafeKit-Farm-Clusters testen](/de/best-practises/test-load-balancing-vip-farm/)
- [Alle SafeKit-Schulungsvideos](/de/training/)

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}
