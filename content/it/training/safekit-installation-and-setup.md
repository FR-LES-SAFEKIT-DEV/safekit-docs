---
title: "Installazione e configurazione di SafeKit"
canonical: "https://safekit.eviden.com/it/training/safekit-installation-and-setup/"
description: "L'installazione di SafeKit: installazione del pacchetto, configurazione dei nodi nel cluster e procedura di aggiornamento."
category: "training"
lang: "it"
topics: "Guarda il video, Panoramica, Cosa imparerete, Capitoli del video, Scarica il materiale, Pagine correlate"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "Installazione e configurazione di SafeKit"
schemaType: "TechArticle"
trainingui:
  duration: "Durata"
  language: "Lingua"
  subtitles: "Sottotitoli"
  video_language: "Inglese"
  part_of: "Questo video fa parte della formazione online e certificazione gratuite SafeKit"
  part_of_link: "formazione online e certificazione gratuite SafeKit"
videos:
  - id: "iP8sd28GBnM"
    name: "Installazione di SafeKit"
    description: "L'installazione di SafeKit: installazione del pacchetto, configurazione dei nodi nel cluster e procedura di aggiornamento."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Panoramica"
        start: 0
      - name: "Prerequisiti"
        start: 47
      - name: "Installare il pacchetto SafeKit"
        start: 223
      - name: "Configurare i nodi SafeKit"
        start: 363
      - name: "Aggiornamento"
        start: 647
---

# Installazione e configurazione di SafeKit {#safekit-installation-and-setup}

L'installazione di SafeKit: installazione del pacchetto, configurazione dei nodi nel cluster e procedura di aggiornamento.

## Guarda il video {#watch-the-video}

{{< safekit-video >}}

## Panoramica {#overview}

SafeKit viene installato su due nodi, che possono essere macchine virtuali o server fisici con Windows o Linux. Questo video illustra l'intera procedura, dai prerequisiti all'aggiornamento di un cluster esistente.

**Su Windows**, eseguite il programma di installazione, selezionate **Set console credentials and firewall rules now**, quindi impostate una password per l'utente **admin** della console SafeKit. Impostate la stessa password su tutti i nodi. La directory di installazione predefinita è `C:/safekit/`: escludetela dalle scansioni antivirus, insieme a tutte le cartelle replicate.

**Su Linux**, scaricate il pacchetto `safekit_xx.bin` ed eseguitelo per estrarre l'rpm e lo script `safekitinstall`, quindi eseguite `safekitinstall`. Rispondete **yes** alla configurazione automatica del firewall e impostate la password per la console web e per l'utente predefinito **admin**, anche in questo caso identica su tutti i nodi.

I pacchetti di installazione sono disponibili per Windows Intel 64 bit (EXE e MSI), Linux Intel 64 bit e Linux ARM 64 bit. La versione gratuita include tutte le funzionalità di SafeKit e le chiavi di licenza permanenti possono essere attivate al termine del periodo di prova senza disinstallare il pacchetto.

- Versioni del sistema operativo supportate: [Da completare]
- Porte di rete da aprire tra i nodi: [Da completare]
- Diritti di amministratore richiesti per l'installazione: [Da completare]

Al termine del video, i nodi sono configurati nel cluster SafeKit e sapete come aggiornare SafeKit. Per l'installazione di un'applicazione specifica, seguite le [guide di installazione rapida](/it/quick-install/).

## Cosa imparerete {#what-you-will-learn}

- I prerequisiti da verificare prima dell'installazione
- Come installare il pacchetto SafeKit
- Come configurare i nodi SafeKit
- Come aggiornare SafeKit

## Capitoli del video {#chapters}

Fate clic su un capitolo per aprire il video a questo punto su YouTube.

{{< safekit-video-chapters >}}

## Scarica il materiale {#download}

- [Slide PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [Piattaforma di formazione SafeKit, con quiz e certificazione gratuita](<https://training.my.evidian.com/>)

## Pagine correlate {#related}

- [Guide di installazione rapida di SafeKit](/it/quick-install/)
- [Installa SafeKit per l’alta disponibilità di Windows (mirror.safe)](/it/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Installa SafeKit per l’alta disponibilità di Linux (mirror.safe)](/it/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Guida utente di SafeKit 8.2](/it/resources/safekit-user-guide-82/)
- [Prova gratuita di SafeKit](/it/resources/safekit-free-trial/)
- [Tutti i video di formazione SafeKit](/it/training/)

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}
