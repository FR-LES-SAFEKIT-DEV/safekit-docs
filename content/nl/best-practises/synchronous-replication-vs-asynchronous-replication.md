---
title: "Synchrone of asynchrone replicatie: welke kiezen?"
canonical: "https://safekit.eviden.com/nl/best-practises/synchronous-replication-vs-asynchronous-replication/"
description: "Synchrone replicatie verliest geen data bij failover, asynchrone kan de laatste schrijfacties verliezen. Werking, semi-synchroon en vergelijkingstabel."
category: "best-practises"
lang: "nl"
topics: "Gaat data verloren bij een applicatie-failover met synchrone of asynchrone replicatie?, Inhoudsopgave, Hoe werkt asynchrone replicatie?, Hoe werkt synchrone replicatie?, Hoe werkt semi-synchrone replicatie?, Eindoordeel: de juiste replicatie kiezen voor hoge beschikbaarheid, Vergelijkingstabel: synchroon asynchroon en semi-synchroon, Videogids: Synchrone realtime-replicatie en hoge beschikbaarheid configureren, Veelgestelde vragen: replicatiestrategieën in clusters met hoge beschikbaarheid"
hashpart: "data-loss-risk-synchronous-vs-asynchronous-failover, table-of-contents, how-asynchronous-replication-works, how-synchronous-replication-works, how-semi-synchronous-replication-works, best-practices-synchronous-vs-asynchronous-replication, comparison-synchronous-asynchronous-replication, videoguide-synchronous-real-time-replication-ha, faq-replication-high-availability"
translation: "translate_md 2026-11-20.8 | glossaire 2026-11-20.17 | Translation LLM | 52 expressions"
image: "/images/en/safekit-synchronous-vs-asynchronous-replication.jpg"
display_image: "/images/en/safekit-synchronous-vs-asynchronous-replication.webp"
image_alt: "Synchrone replicatie zonder gegevensverlies tegenover asynchrone replicatie met ontbrekende gegevens tussen twee servers"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Verzendt SafeKit het volledige bestand elke keer dat het wordt gewijzigd via het netwerk?", "answer": "**Nee.** SafeKit maakt gebruik van **replicatie op byteniveau**. Het onderschept specifieke I/O-wijzigingen in bestanden en repliceert alleen de gewijzigde bytes, waardoor het netwerkverkeer wordt geminimaliseerd."}, {"question": "Wordt de replicatie elke keer geactiveerd dat de toepassing naar zijn bestanden schrijft?", "answer": "**Nee.** Replicatie vindt alleen plaats wanneer de toepassing een **I/O-commit** naar de lokale schijf aanvraagt. SafeKit zorgt ervoor dat deze gegevens worden bevestigd door de secundaire server voordat de schrijfactie wordt voltooid."}, {"question": "Vertraagt synchrone replicatie mijn toepassing?", "answer": "De latentie is gekoppeld aan de **netwerk-Round Trip Time (RTT)**. Op een LAN is de impact verwaarloosbaar (vergelijkbaar met NAS/SAN-opslag). Op WAN's met hoge latentie hebben asynchrone modi vaak de voorkeur om prestatieknelpunten te voorkomen en is een back-upoplossing (niet SafeKit) vereist."}, {"question": "Wanneer moet ik kiezen voor synchrone of asynchrone replicatie?", "answer": "Kies **Synchroon** voor hoge beschikbaarheid (automatische failover, geen gegevensverlies). Kies **Asynchroon** voor back-up/DR wanneer de afstand real-time synchronisatie verhindert en automatische failover niet vereist is."}, {"question": "Ondersteunt SafeKit asynchrone replicatie?", "answer": "**Nee.** SafeKit is een HA-oplossing die geen gegevensverlies vereist voor **automatische failover**. Voor puur asynchrone behoeften kunt u beter naar back-upoplossingen kijken."}, {"question": "Maakt hoge beschikbaarheid een back-upoplossing overbodig?", "answer": "**Nee, hoge beschikbaarheid neemt de noodzaak van een uitgebreide back-upoplossing niet weg.**\r\n\r\nRealtime replicatieoplossingen zoals SafeKit zorgen voor bedrijfscontinuïteit. Ze dienen echter een ander doel dan back-ups. Realtime replicatie is ontworpen om te beschermen tegen hardwarestoringen en serveruitval, maar het kan niet beschermen tegen cyberdreigingen zoals ransomware die beide nodes tegelijkertijd versleutelt. Alleen een back-upoplossing met een retentiebeleid kan dit probleem oplossen."}, {"question": "Hoe kan ik synchrone en asynchrone replicatie combineren?", "answer": "U kunt een **hybride architectuur met 3 nodes** gebruiken: een lokaal cluster met 2 nodes met synchrone replicatie voor HA en een derde externe kopie via een back-upoplossing met asynchrone replicatie voor Disaster Recovery.\r\n\r\n**Zie voor meer informatie:** [SafeKit High Availability and Disaster Recovery (HADR)](</nl/best-practises/high-availability-disaster-recovery-hadr/>)"}, {"question": "Welke back-upoplossingen vullen SafeKit aan?", "answer": "**Back-up- en replicatieproducten die herstelpunten bewaren volgens een bewaarbeleid**, zoals Veeam Backup & Replication, Commvault Cloud en Zerto. Veeam Backup & Replication bewaart een configureerbaar aantal herstelpunten voor back-ups en voor asynchrone VM-replica's. Commvault Cloud past bewaarregels toe op basis van dagen en back-upcycli. Zerto repliceert virtuele machines asynchroon en continu, met een journaalgeschiedenis van maximaal 30 dagen. Met deze producten kunnen gegevens worden hersteld vanaf een tijdstip vóór een verwijdering, een beschadiging of een ransomware-aanval, maar de gegevens die sinds het laatste herstelpunt zijn geschreven, gaan verloren. SafeKit voegt synchrone replicatie en automatische failover zonder gegevensverlies toe. Beide benaderingen vullen elkaar aan omdat ze tegen verschillende risico's beschermen: SafeKit houdt de applicatie na een serverstoring zonder gegevensverlies draaiende, maar repliceert ook een verwijdering of een versleuteling door ransomware direct naar de tweede server, terwijl een back-upoplossing geen automatische failover uitvoert en de meest recente gegevens verliest, maar wel een schone kopie van vóór het incident kan herstellen, vaak bewaard op een externe locatie."}]
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
---

# Synchrone of asynchrone replicatie: welke kiezen? {#synchronous-vs-asynchronous-replication}

<div class="hero">

<div class="hero-copy">

Synchrone vs. asynchrone replicatie: waarom synchrone replicatie geen gegevensverlies (RPO 0) geeft in een SafeKit-cluster en wanneer asynchrone replicatie beter past.

</div>

![Synchrone replicatie zonder gegevensverlies tegenover asynchrone replicatie met ontbrekende gegevens tussen twee servers](/images/en/safekit-synchronous-vs-asynchronous-replication.webp)

</div>

![Vergelijkingsdiagram van synchrone versus asynchrone replicatie met het risico op gegevensverlies tijdens failover](/images/nl/synchronous-asynchronous-replication-3-1024.svg "w:512")

## Gaat data verloren bij een applicatie-failover met synchrone of asynchrone replicatie? {#data-loss-risk-synchronous-vs-asynchronous-failover}

Er is een aanzienlijk verschil tussen **synchrone replicatie en asynchrone replicatie**. Afhankelijk van de keuze kunt u gegevensverlies ervaren tijdens een failover van de toepassing. 

  * **Synchrone replicatie**, zoals geïmplementeerd door SafeKit, is essentieel voor **hoge beschikbaarheid (HA)**. Het zorgt voor de failover van transactionele applicaties zonder een enkele byte te verliezen: alle vastgelegde gegevens op de schijf van de primaire server zijn ook aanwezig op de schijf van de secundaire server.
  * **Asynchrone replicatie** wordt doorgaans gebruikt voor **back-up en noodherstel (DR)**. Bij asynchrone replicatie kunnen vastgelegde gegevens op de schijf van de primaire server verloren gaan in het geval van een storing. Deze gegevens zijn nog niet gekopieerd naar de externe locatie.
  * **Semi-synchrone replicatie** is een alternatieve oplossing waarbij vastgelegde gegevens de secundaire server bereiken, maar niet noodzakelijkerwijs naar de schijf worden geschreven.


Het is belangrijk om te begrijpen dat deze oplossingen **elkaar aanvullen**. Synchrone replicatie met SafeKit beschermt uw omgeving tegen hardware- of softwarestoringen en handhaaft een uptime van 24/7. Een back-upoplossing beveiligt uw historische gegevens tegen logische fouten en cyberdreigingen zoals ransomware. Voorbeelden zijn Veeam Backup & Replication, Commvault Cloud en Zerto, die asynchrone replicatie of geplande back-ups met bewaarbeleid gebruiken om herstelpunten gedurende dagen of weken te bewaren.

Om u te helpen de beste architectuur voor uw behoeften te kiezen, worden in dit artikel de technische mechanismen en hun impact op de failover van toepassingen uitgelegd.




{{%  insert-safekit-4-buttons-nl  %}}
 

## Inhoudsopgave {#table-of-contents}

  * [Gaat data verloren bij een applicatie-failover met synchrone of asynchrone replicatie?](#data-loss-risk-synchronous-vs-asynchronous-failover)
  * [Hoe werkt asynchrone replicatie?](#how-asynchronous-replication-works)
  * [Hoe werkt synchrone replicatie?](#how-synchronous-replication-works)
  * [Hoe werkt semi-synchrone replicatie?](#how-semi-synchronous-replication-works)
  * [Eindoordeel: de juiste replicatie kiezen voor hoge beschikbaarheid](#best-practices-synchronous-vs-asynchronous-replication)
  * [Vergelijkingstabel: synchroon, asynchroon en semi-synchroon](#comparison-synchronous-asynchronous-replication)
  * [Videogids: Synchrone realtime-replicatie en hoge beschikbaarheid configureren](#videoguide-synchronous-real-time-replication-ha)
  * [Veelgestelde vragen: replicatiestrategieën in clusters met hoge beschikbaarheid](#faq-replication-high-availability)
  * [SafeKit-navigatiehub voor hoge beschikbaarheid](#hub)


## Hoe werkt asynchrone replicatie? {#how-asynchronous-replication-works}

Bij **asynchrone replicatie** bevestigt de primaire server schrijfbewerkingen onmiddellijk en werkt replica's later bij in **geplande batches** met vertraging. Deze ontkoppeling overwint de latentieproblemen van **replicatie over lange afstanden**, waardoor het een voorkeursstrategie is voor **back-ups en noodherstel** op externe locaties.

Deze efficiëntie brengt echter de uitdaging van **consistentie** met zich mee, waarbij de secundaire server verouderde informatie kan bevatten. Omdat de secundaire update plaatsvindt nadat de primaire schrijfactie is voltooid, zal elke storing van de primaire server leiden tot het verlies van **'in-flight' gegevens**.

## Hoe werkt synchrone replicatie? {#how-synchronous-replication-works}

Met **synchrone replicatie** zoals geïmplementeerd door SafeKit, wanneer een schijf-I/O-bewerking wordt uitgevoerd door de applicatie of de bestandssysteemcache op de primaire server, zorgt het systeem voor gegevensconsistentie via een dubbel-bevestigingsproces.

SafeKit wacht op de **I/O-bevestiging** van zowel de lokale schijf als de secundaire server voordat de definitieve bevestiging wordt teruggestuurd naar de toepassing of de bestandssysteemcache. Dit synchrone mechanisme is essentieel voor de **failover van transactionele toepassingen**, en zorgt ervoor dat transacties volledig beveiligd zijn op beide nodes voordat ze als voltooid worden beschouwd.

## Hoe werkt semi-synchrone replicatie? {#how-semi-synchronous-replication-works}

**Semi-synchrone replicatie** dient als een hybride benadering voor gegevensintegriteit. Net als bij synchrone replicatie wacht SafeKit op een bevestiging van zowel de primaire als de secundaire server voordat de I/O-bewerking wordt bevestigd aan de toepassing of de bestandssysteemcache.

Het cruciale verschil zit in de **responstijd van de secundaire server**. In het semi-synchrone geval stuurt de secundaire server onmiddellijk een bevestiging naar de primaire server zodra **de gegevens in het geheugen zijn ontvangen**, waarna deze naar de schijf worden geschreven. **Synchrone replicatie** vereist daarentegen dat de secundaire server de I/O naar de fysieke schijf schrijft voordat de bevestiging wordt verzonden.

## Eindoordeel: de juiste replicatie kiezen voor hoge beschikbaarheid {#best-practices-synchronous-vs-asynchronous-replication}

De keuze tussen **synchrone en asynchrone replicatie** is een afweging tussen absolute gegevensintegriteit en netwerkprestaties. Voor bedrijfskritieke infrastructuren bepaalt deze beslissing rechtstreeks uw **Recovery Point Objective (RPO)**.

**Samenvattend:**

  * **Asynchrone replicatie:** De gouden standaard voor **back-up**, maar niet voor **hoge beschikbaarheid**. Het ondersteunt connectiviteit over lange afstanden. Er is echter een inherent risico op gegevensverlies, omdat de gegevens van de secundaire node achterlopen op de gegevens van de primaire node.
  * **Synchrone replicatie:** de gouden standaard voor **hoge beschikbaarheid**, maar niet voor **back-up**. Het zorgt ervoor dat de bestanden van de secundaire node een real-time kloon zijn van de primaire node, wat **een failover zonder gegevensverlies** garandeert. 
  * **Semi-synchrone replicatie:** Biedt een middenweg met hoge prestaties voor **hoge beschikbaarheid**. Door gegevens op geheugenniveau te bevestigen vóór het schrijven naar de schijf, wordt de latentie geminimaliseerd met behoud van superieure gegevensbescherming in vergelijking met asynchrone methoden. 


**⭐ SafeKit-aanbeveling:** Geef voor bedrijfskritische toepassingen altijd de voorkeur aan **synchrone of semi-synchrone replicatie** om de bedrijfscontinuïteit te garanderen, de prestaties te maximaliseren en de risico's die gepaard gaan met inconsistente failover te elimineren.

## Vergelijkingstabel: synchroon, asynchroon en semi-synchroon {#comparison-synchronous-asynchronous-replication}

Functie | Synchroon | Semi-synchroon | Asynchroon  
---|---|---|---  
RPO (potentieel gegevensverlies) | Nul | Nul | Niet nul (gegevensverlies: afhankelijk van de laatste asynchrone kopie)  
Bevestiging van externe I/O | Na het schrijven naar de externe schijf | Na schrijven naar RAM op afstand | Wacht niet op bevestiging  
Prestatie-impact | Vereist een netwerk met lage latentie - Afhankelijk van de Round Trip Time (doorgaans RTT<5ms) | Vereist een netwerk met lage latentie - Afhankelijk van de Round Trip Time (doorgaans RTT<5ms) | Ondersteunt netwerken met hoge latentie  
Afstandslimieten | Lokaal / stretched VLAN | Lokaal / stretched VLAN | Wide Area Network (WAN)  
Het beste voor | Hoge beschikbaarheid (automatische failover) | Hoge beschikbaarheid (automatische failover) | Back-upoplossingen (handmatige failover)  
  
## Videogids: Synchrone realtime-replicatie en hoge beschikbaarheid configureren {#videoguide-synchronous-real-time-replication-ha}


{{%  insert-safekit-mirror-video-nl  %}}
 

## Veelgestelde vragen: replicatiestrategieën in clusters met hoge beschikbaarheid {#faq-replication-high-availability}

### Replicatietechnologie en -mechanica {#replication-technology--mechanics}

#### Verzendt SafeKit het volledige bestand elke keer dat het wordt gewijzigd via het netwerk? {#safekit-byte-level-replication-vs-full-file-transfer}

**Nee.** SafeKit maakt gebruik van **replicatie op byteniveau**. Het onderschept specifieke I/O-wijzigingen in bestanden en repliceert alleen de gewijzigde bytes, waardoor het netwerkverkeer wordt geminimaliseerd.

#### Wordt de replicatie elke keer geactiveerd dat de toepassing naar zijn bestanden schrijft? {#safekit-synchronous-replication-timing}

**Nee.** Replicatie vindt alleen plaats wanneer de toepassing een **I/O-commit** naar de lokale schijf aanvraagt. SafeKit zorgt ervoor dat deze gegevens worden bevestigd door de secundaire server voordat de schrijfactie wordt voltooid.

#### Vertraagt synchrone replicatie mijn toepassing? {#synchronous-replication-performance-impact}

De latentie is gekoppeld aan de **netwerk-Round Trip Time (RTT)**. Op een LAN is de impact verwaarloosbaar (vergelijkbaar met NAS/SAN-opslag). Op WAN's met hoge latentie hebben asynchrone modi vaak de voorkeur om prestatieknelpunten te voorkomen en is een back-upoplossing (niet SafeKit) vereist.

* * *

### Implementatiestrategie: HA versus back-up {#deployment-strategy-ha-vs-backup}

#### Wanneer moet ik kiezen voor synchrone of asynchrone replicatie? {#choosing-sync-vs-async}

Kies **Synchroon** voor hoge beschikbaarheid (automatische failover, geen gegevensverlies). Kies **Asynchroon** voor back-up/DR wanneer de afstand real-time synchronisatie verhindert en automatische failover niet vereist is.

#### Ondersteunt SafeKit asynchrone replicatie? {#safekit-support-asynchronous}

**Nee.** SafeKit is een HA-oplossing die geen gegevensverlies vereist voor **automatische failover**. Voor puur asynchrone behoeften kunt u beter naar back-upoplossingen kijken.

#### Maakt hoge beschikbaarheid een back-upoplossing overbodig? {#high-availability-vs-backup}

**Nee, hoge beschikbaarheid neemt de noodzaak van een uitgebreide back-upoplossing niet weg.**

Realtime replicatieoplossingen zoals SafeKit zorgen voor bedrijfscontinuïteit. Ze dienen echter een ander doel dan back-ups. Realtime replicatie is ontworpen om te beschermen tegen hardwarestoringen en serveruitval, maar het kan niet beschermen tegen cyberdreigingen zoals ransomware die beide nodes tegelijkertijd versleutelt. Alleen een back-upoplossing met een retentiebeleid kan dit probleem oplossen.

#### Welke back-upoplossingen vullen SafeKit aan? {#which-backup-solutions-complement-safekit}

**Back-up- en replicatieproducten die herstelpunten bewaren volgens een bewaarbeleid**, zoals Veeam Backup & Replication, Commvault Cloud en Zerto. Veeam Backup & Replication bewaart een configureerbaar aantal herstelpunten voor back-ups en voor asynchrone VM-replica's. Commvault Cloud past bewaarregels toe op basis van dagen en back-upcycli. Zerto repliceert virtuele machines asynchroon en continu, met een journaalgeschiedenis van maximaal 30 dagen. Met deze producten kunnen gegevens worden hersteld vanaf een tijdstip vóór een verwijdering, een beschadiging of een ransomware-aanval, maar de gegevens die sinds het laatste herstelpunt zijn geschreven, gaan verloren. SafeKit voegt synchrone replicatie en automatische failover zonder gegevensverlies toe. Beide benaderingen vullen elkaar aan omdat ze tegen verschillende risico's beschermen: SafeKit houdt de applicatie na een serverstoring zonder gegevensverlies draaiende, maar repliceert ook een verwijdering of een versleuteling door ransomware direct naar de tweede server, terwijl een back-upoplossing geen automatische failover uitvoert en de meest recente gegevens verliest, maar wel een schone kopie van vóór het incident kan herstellen, vaak bewaard op een externe locatie.

**Zie voor meer informatie:** [SafeKit High Availability and Disaster Recovery (HADR)](</nl/best-practises/high-availability-disaster-recovery-hadr/>)

Veeam is een handelsmerk van Veeam Software. Commvault en Commvault Cloud zijn handelsmerken van Commvault Systems, Inc. Zerto is een handelsmerk van Hewlett Packard Enterprise.

#### Hoe kan ik synchrone en asynchrone replicatie combineren? {#combining-synchronous-asynchronous-replication}

U kunt een **hybride architectuur met 3 nodes** gebruiken: een lokaal cluster met 2 nodes met synchrone replicatie voor HA en een derde externe kopie via een back-upoplossing met asynchrone replicatie voor Disaster Recovery.

**Zie voor meer informatie:** [SafeKit High Availability and Disaster Recovery (HADR)](</nl/best-practises/high-availability-disaster-recovery-hadr/>)


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}