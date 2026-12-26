---
title: "SafeKit-installatie en -configuratie"
canonical: "https://safekit.eviden.com/nl/training/safekit-installation-and-setup/"
description: "De installatie van SafeKit: pakketinstallatie, configuratie van de nodes in het cluster en de upgradeprocedure."
category: "training"
lang: "nl"
topics: "Bekijk de video, Overzicht, Wat u gaat leren, Videohoofdstukken, Download het materiaal, Gerelateerde pagina's"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKit-installatie en -configuratie"
schemaType: "TechArticle"
trainingui:
  duration: "Duur"
  language: "Taal"
  subtitles: "Ondertitels"
  video_language: "Engels"
  part_of: "Deze video maakt deel uit van de gratis online SafeKit-training en -certificering"
  part_of_link: "gratis online SafeKit-training en -certificering"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKit-installatie"
    description: "De installatie van SafeKit: pakketinstallatie, configuratie van de nodes in het cluster en de upgradeprocedure."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Overzicht"
        start: 0
      - name: "Vereisten"
        start: 47
      - name: "Het SafeKit-pakket installeren"
        start: 223
      - name: "SafeKit-nodes configureren"
        start: 363
      - name: "Upgrade"
        start: 647
---

# SafeKit-installatie en -configuratie {#safekit-installation-and-setup}

De installatie van SafeKit: pakketinstallatie, configuratie van de nodes in het cluster en de upgradeprocedure.

## Bekijk de video {#watch-the-video}

{{< safekit-video >}}

## Overzicht {#overview}

SafeKit wordt geïnstalleerd op twee nodes, die virtuele machines of fysieke servers met Windows of Linux kunnen zijn. Deze video behandelt de volledige procedure, van de vereisten tot de upgrade van een bestaand cluster.

**Op Windows** voert u het installatieprogramma uit, selecteert u **Set console credentials and firewall rules now** en stelt u een wachtwoord in voor de gebruiker **admin** van de SafeKit-console. Stel op alle nodes hetzelfde wachtwoord in. De standaardinstallatiemap is `C:/safekit/`: sluit deze, samen met alle gerepliceerde mappen, uit van antivirusscans.

**Op Linux** downloadt u het pakket `safekit_xx.bin` en voert u het uit om de rpm en het script `safekitinstall` uit te pakken. Voer vervolgens `safekitinstall` uit. Antwoord **yes** op de automatische firewallconfiguratie en stel het wachtwoord in voor de webconsole en de standaardgebruiker **admin**, opnieuw identiek op alle nodes.

Installatiepakketten zijn beschikbaar voor Windows Intel 64-bit (EXE en MSI), Linux Intel 64-bit en Linux ARM 64-bit. De gratis versie bevat alle SafeKit-functies en permanente licentiesleutels kunnen na afloop van de proefperiode worden geactiveerd zonder het pakket te verwijderen.

- Ondersteunde versies van het besturingssysteem: [Nog aan te vullen]
- Netwerkpoorten die tussen de nodes moeten worden geopend: [Nog aan te vullen]
- Beheerdersrechten die voor de installatie vereist zijn: [Nog aan te vullen]

Aan het einde van de video zijn de nodes geconfigureerd in het SafeKit-cluster en weet u hoe u SafeKit upgradet. Volg voor de installatie van een specifieke toepassing de [snelle installatiehandleidingen](/nl/quick-install/).

## Wat u gaat leren {#what-you-will-learn}

- De vereisten die u vóór de installatie moet controleren
- Hoe u het SafeKit-pakket installeert
- Hoe u de SafeKit-nodes configureert
- Hoe u SafeKit upgradet

## Videohoofdstukken {#chapters}

Klik op een hoofdstuk om de video op dit punt te openen op YouTube.

{{< safekit-video-chapters >}}

## Download het materiaal {#download}

- [PowerPoint-slides (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [SafeKit-trainingsplatform, met quizzen en gratis certificering](<https://training.my.evidian.com/>)

## Gerelateerde pagina's {#related}

- [SafeKit-snelinstallatiegidsen](/nl/quick-install/)
- [Windows: SafeKit installeren voor hoge beschikbaarheid (mirror.safe)](/nl/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Linux: SafeKit installeren voor hoge beschikbaarheid (mirror.safe)](/nl/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Gebruikershandleiding SafeKit 8.2](/nl/resources/safekit-user-guide-82/)
- [Gratis proefversie van SafeKit](/nl/resources/safekit-free-trial/)
- [Alle SafeKit-trainingsvideo's](/nl/training/)

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}
