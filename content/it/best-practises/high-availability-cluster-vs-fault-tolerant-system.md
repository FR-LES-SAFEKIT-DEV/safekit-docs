---
title: "SafeKit vs. Stratus: cluster HA o server a tolleranza di errore?"
canonical: "https://safekit.eviden.com/it/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun e ztC: cluster HA o tolleranza ai guasti? Confronto tra RTO, guasti software, aggiornamenti, siti e costi."
category: "best-practises"
lang: "it"
topics: "Risposta rapida: SafeKit vs. Stratus, Indice, Qual è la differenza tra alta disponibilità e tolleranza ai guasti?, La linea di prodotti fault-tolerant Stratus, Pro e contro: SafeKit / Stratus e VMware FT a confronto, Quando scegliere Stratus e quando scegliere SafeKit, FAQ: SafeKit vs. Stratus e tolleranza ai guasti, Fonti"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit è un’alternativa a Stratus everRun?", "answer": "**Sì, per le applicazioni che possono essere riavviate.** Entrambi i sistemi funzionano su due server standard. everRun protegge intere macchine virtuali sul proprio host basato su KVM, con un livello HA e un livello di tolleranza ai guasti (FT). SafeKit funziona sui server Windows o Linux esistenti, sulle macchine virtuali o sulle istanze cloud e protegge l’applicazione o la macchina virtuale, con replica in tempo reale e failover automatico in circa un minuto."}, {"question": "La tolleranza ai guasti protegge dai malfunzionamenti del software?", "answer": "**Non contro i guasti all’interno del sistema protetto.** Un server o una VM fault-tolerant esegue il sistema operativo e l’applicazione come singola immagine. Maschera i guasti hardware, ma un crash o un blocco dell’applicazione o del sistema operativo guest si verifica in quella singola immagine. SafeKit rileva i guasti dell’applicazione con i checker e riavvia l’applicazione, localmente o sull’altro server, in un sistema operativo separato."}, {"question": "Qual è il tempo di ripristino di SafeKit rispetto a Stratus?", "answer": "In caso di guasto hardware, un sistema fault-tolerant ha un tempo di ripristino (RTO) pari a zero: l’applicazione continua a funzionare. SafeKit riavvia l’applicazione sull’altro server in circa un minuto. Entrambi non perdono alcun dato confermato (RPO = 0): SafeKit utilizza la replica sincrona."}, {"question": "Stratus o SafeKit possono essere eseguiti su due siti?", "answer": "**Sì, entrambi, entro le distanze della metropolitana.** Stratus documenta everRun SplitSite con un servizio di quorum obbligatorio e una latenza round-trip massima di 10 ms per le VM HA e 2 ms per le VM FT. SafeKit esegue i suoi due nodi in due sale computer o due siti su una LAN a bassa latenza o una VLAN estesa. Stratus ftServer e ztC Endurance sono sistemi singoli situati in un unico luogo."}, {"question": "SafeKit richiede un hardware specifico?", "answer": "**No.** SafeKit è un software installato su server fisici standard, macchine virtuali o istanze cloud con Windows o Linux, senza storage condiviso e senza hypervisor dedicato."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 42 expressions"
---

# SafeKit vs. Stratus: cluster HA o server a tolleranza di errore? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun e ztC: cluster HA o tolleranza ai guasti? Confronto tra RTO, guasti software, aggiornamenti, siti e costi.

</div>

![Cluster ad alta disponibilità con failover tra due server rispetto a un sistema fault-tolerant in esecuzione in lockstep](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Risposta rapida: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** vende piattaforme tolleranti ai guasti (ztC Endurance, ftServer, ztC Edge) e software di tolleranza ai guasti (everRun). Mantengono un server o una macchina virtuale in esecuzione attraverso guasti hardware **senza riavvio (RTO = 0)**.

**SafeKit** è un software ad alta disponibilità per Windows e Linux. Replica i dati in modo sincrono tra due server standard e **riavvia l’applicazione sull’altro server in circa un minuto**, senza perdita di dati (RPO = 0).

Scegliete un sistema fault-tolerant quando non è accettabile alcuna interruzione e il rischio principale è l’hardware. Scegliete SafeKit quando avete bisogno anche di protezione contro **i guasti delle applicazioni e del sistema operativo**, **gli aggiornamenti server per server**, **due sale macchine o siti**, e **hardware standard, macchine virtuali o cloud**.

{{%  insert-safekit-4-buttons-it  %}}

## Indice {#table-of-contents}

  * [Qual è la differenza tra alta disponibilità e tolleranza ai guasti?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [La linea di prodotti fault-tolerant Stratus](#stratus-product-line)
  * [Pro e contro: SafeKit, Stratus e VMware FT a confronto](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Quando scegliere Stratus e quando scegliere SafeKit](#when-to-choose-stratus-or-safekit)
  * [FAQ: SafeKit vs. Stratus e tolleranza ai guasti](#faq-safekit-vs-stratus)
  * [Fonti](#sources)
  * [🔍 Esplora SafeKit](#hub)

## Qual è la differenza tra alta disponibilità e tolleranza ai guasti? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![Cluster ad alta disponibilità SafeKit a confronto con un sistema fault-tolerant: riavvio dell’applicazione contro failover hardware ininterrotto](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### Che cos’è l’alta disponibilità? {#what-is-high-availability}

Un **cluster ad alta disponibilità (HA)** utilizza due server. Quando si verifica un errore hardware o software, l’applicazione critica viene **riavviata** sull’altro server. La breve interruzione è il tempo necessario per rilevare l’errore e riavviare l’applicazione.

Esistono due tipi di cluster HA:

  * **I cluster hardware** si basano su dischi condivisi, il che crea dipendenze tra i server e l’array di dischi condivisi.
  * **I cluster software** come SafeKit si basano sulla **replica di dati in tempo reale** e sono indipendenti dall’hardware: funzionano su server fisici, macchine virtuali o nel cloud.

### Che cos’è la tolleranza ai guasti? {#what-is-fault-tolerance}

Un **sistema fault-tolerant (FT)** duplica l’hardware o la macchina virtuale e mantiene sincronizzate entrambe le copie. Quando un componente si guasta, la copia ridondante continua **senza riavviare** il sistema operativo o l’applicazione.

La tolleranza ai guasti viene implementata in tre modi:

  * **Hardware a tolleranza di errore**: componenti ridondanti presentati come un unico server (Stratus ztC Endurance, Stratus ftServer).
  * **Software di tolleranza ai guasti su due server**: un livello di virtualizzazione dedicato mantiene una VM sincronizzata tra due macchine fisiche (livello Stratus everRun FT).
  * **Funzione dell’hypervisor**: una copia secondaria di una VM segue la VM primaria su un altro host (VMware vSphere Fault Tolerance).

In tutti e tre i casi, il sistema operativo e l’applicazione vengono eseguiti come **un’unica immagine**. La tolleranza ai guasti maschera i guasti hardware, ma un arresto anomalo o un blocco dell’applicazione o del sistema operativo guest si verifica in quell’unica immagine e non viene mascherato.

## La linea di prodotti fault-tolerant Stratus {#stratus-product-line}

I prodotti Stratus sono ora venduti da Penguin Solutions. La linea di prodotti attuale, come descritta dal fornitore:

Prodotto | Tipo | Caratteristiche principali (documentazione del fornitore)  
---|---|---  
**Stratus ztC Endurance** | Hardware a tolleranza di errore | Quattro coppie di moduli ridondanti e sostituibili a caldo (calcolo, archiviazione, I/O, alimentazione) che agiscono come un unico sistema. Supporta Windows Server (con Hyper-V opzionale), Red Hat Enterprise Linux, Oracle Linux e VMware vSphere. Disponibilità dichiarata del 99,99999%, soggetta a parti autorizzate, a un contratto di supporto attivo e agli aggiornamenti consigliati.  
**Stratus ftServer** | Hardware a tolleranza di errore | Tolleranza ai guasti basata sull’hardware, senza un singolo punto di errore, con una disponibilità pubblicizzata superiore al 99,999%.  
**Stratus everRun** | Software su due server standard | Protegge le macchine virtuali su un host basato su KVM installato su due macchine fisiche. Due livelli per VM: **HA** (alcuni guasti richiedono un riavvio automatico della VM, per le applicazioni che tollerano interruzioni di pochi minuti) e **FT** (nessun tempo di inattività in caso di guasto hardware). Opzione SplitSite per due siti.  
**Stratus ztC Edge** | Piattaforma Edge | Piattaforma di edge computing robusta con virtualizzazione integrata e protezione automatizzata per i siti OT.  
  
Il prodotto più simile a SafeKit è **everRun**: entrambi utilizzano due server standard. La differenza sta nel livello di protezione: everRun protegge **le macchine virtuali** sul proprio host di virtualizzazione, mentre SafeKit protegge **un’applicazione o una VM** sui server, sulle VM o sulle istanze cloud Windows o Linux esistenti.

## Pro e contro: SafeKit, Stratus e VMware FT a confronto {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Confronto tra SafeKit, i prodotti fault-tolerant Stratus e VMware vSphere Fault Tolerance**

Criteri | SafeKit (software cluster HA) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Qualsiasi server fisico, VM o istanza cloud standard | Hardware fault-tolerant Stratus | Due server x86 standard con l’host everRun | Host ESXi con CPU compatibili con vMotion e una rete di logging da 10 Gbit  
Sistemi operativi | Windows e Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | VM guest sull’host basato su KVM everRun | VM guest su vSphere  
Cosa è protetto | L’applicazione (o un’intera macchina virtuale con Hyper-V o KVM) | L’intero server | VM intere | VM intere  
Guasto hardware | L’applicazione è stata riavviata sull’altro server | Nessuna interruzione | Livello FT: nessuna interruzione. Livello HA: alcuni errori richiedono il riavvio della VM | Nessuna interruzione  
Errore dell’applicazione o del sistema operativo | Rilevato dai checker; applicazione riavviata localmente o sull’altro server, in un sistema operativo separato | Copre i guasti hardware; si verifica un arresto anomalo dell’applicazione o del sistema operativo nell’immagine di sistema singola e richiede un riavvio | Il livello FT copre i guasti hardware; si verifica un arresto anomalo dell’applicazione o del sistema operativo guest nella singola immagine VM e richiede un riavvio | Copre i guasti dell’host; si verifica un arresto anomalo dell’applicazione o del sistema operativo guest nella singola immagine della VM e richiede un riavvio  
Tempo di ripristino (RTO) | Circa 1 minuto | 0 in caso di guasto hardware | 0 (FT) o un riavvio della VM (HA) | 0 in caso di errore dell’host  
Perdita di dati (RPO) | 0 (replica sincrona) | 0 | 0 | 0  
Aggiornamenti del sistema operativo e delle applicazioni | Server per server, le versioni N e N+1 possono coesistere | Immagine singola: un aggiornamento che richiede un riavvio interrompe l’applicazione | Immagine VM singola | Immagine VM singola  
Due camere o due piazzole | Sì, su una LAN a bassa latenza o su una VLAN estesa | Chassis singolo: componenti ridondanti in un unico sistema e in un’unica posizione | Sì con SplitSite: quorum richiesto, RTT ≤10 ms (VM HA), RTT ≤2 ms (VM FT) | Opzione di tolleranza ai guasti del cluster Metro in vSphere 8 (consultare la documentazione del fornitore)  
Limiti di dimensione | Alcuni TB e meno di circa 1 milione di file replicati per modulo mirror ; fino a 32 moduli mirror per cluster | Per modello di piattaforma | Per sistema everRun | Fino a 2 vCPU per VM FT (vSphere Standard/Enterprise), fino a 8 (Enterprise Plus, VVF)  
Modello di costo | Licenza software perpetua per server, sui server che già possiedi | Hardware dedicato e contratto di assistenza | Licenza software e supporto su due server | Incluso nelle edizioni vSphere ; richiede la licenza vSphere  
  
**In sintesi**, i sistemi fault-tolerant garantiscono **zero interruzioni in caso di guasti hardware**. SafeKit garantisce **un riavvio in un minuto**, ma copre anche **guasti software**, **aggiornamenti rolling** e **due siti**, su **server standard** **senza storage condiviso**.

## Quando scegliere Stratus e quando scegliere SafeKit {#when-to-choose-stratus-or-safekit}

### Quando un sistema fault-tolerant è la scelta migliore {#when-to-choose-fault-tolerance}

  * **Nessuna interruzione è accettabile**, nemmeno per un minuto: ad esempio un processo che perde il suo stato o le sue connessioni quando viene riavviato.
  * L’applicazione **non può essere riavviata correttamente** o non è possibile creare uno script per il riavvio automatico.
  * È necessario **un unico box** in un sito remoto o industriale, con componenti sostituibili a caldo e sottoposti a manutenzione da parte del personale locale.
  * **Il guasto hardware** è il rischio principale e il software è stabile.

### Quando SafeKit è la scelta migliore {#when-to-choose-safekit}

  * L’applicazione **si riavvia in pochi secondi o minuti** ed è accettabile un RTO di circa un minuto.
  * È necessaria una protezione contro **i guasti delle applicazioni e del sistema operativo**, le cause più comuni di interruzione del servizio.
  * È necessario applicare **patch e aggiornare i server uno per uno**, senza tempi di inattività pianificati per l’intero sistema.
  * I due nodi devono trovarsi in **due sale macchine o in due siti**.
  * È possibile utilizzare **server standard, macchine virtuali o istanze cloud**, Windows o Linux, senza hardware dedicato o un hypervisor dedicato.
  * Sei un **fornitore di software** che desidera aggiungere una semplice [opzione di alta disponibilità alla propria applicazione](</it/use-cases/application-clustering-software/>).

Per maggiori informazioni sugli obiettivi di ripristino, vedere [RPO e RTO](</it/best-practises/what-is-rpo-and-rto-with-examples/>), [HA delle VM vs. HA applicativa](</it/best-practises/vm-ha-vs-application-ha/>) e [Alta disponibilità di Edge](</it/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## FAQ: SafeKit vs. Stratus e tolleranza ai guasti {#faq-safekit-vs-stratus}

### SafeKit è un’alternativa a Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Sì, per le applicazioni che possono essere riavviate.** Entrambi i sistemi funzionano su due server standard. everRun protegge intere macchine virtuali sul proprio host basato su KVM, con un livello HA e un livello di tolleranza ai guasti (FT). SafeKit funziona sui server Windows o Linux esistenti, sulle macchine virtuali o sulle istanze cloud e protegge l’applicazione o la macchina virtuale, con replica in tempo reale e failover automatico in circa un minuto.

### La tolleranza ai guasti protegge dai malfunzionamenti del software? {#does-fault-tolerance-protect-against-software-failures}

**Non contro i guasti all’interno del sistema protetto.** Un server o una VM fault-tolerant esegue il sistema operativo e l’applicazione come singola immagine. Maschera i guasti hardware, ma un crash o un blocco dell’applicazione o del sistema operativo guest si verifica in quella singola immagine. SafeKit rileva i guasti dell’applicazione con i checker e riavvia l’applicazione, localmente o sull’altro server, in un sistema operativo separato.

### Qual è il tempo di ripristino di SafeKit rispetto a Stratus? {#recovery-time-safekit-vs-stratus}

In caso di guasto hardware, un sistema fault-tolerant ha un tempo di ripristino (RTO) pari a zero: l’applicazione continua a funzionare. SafeKit riavvia l’applicazione sull’altro server in circa un minuto. Entrambi non perdono alcun dato confermato (RPO = 0): SafeKit utilizza la replica sincrona.

### Stratus o SafeKit possono essere eseguiti su due siti? {#two-sites-stratus-safekit}

**Sì, entrambi, entro le distanze della metropolitana.** Stratus documenta everRun SplitSite con un servizio di quorum obbligatorio e una latenza round-trip massima di 10 ms per le VM HA e 2 ms per le VM FT. SafeKit esegue i suoi due nodi in due sale computer o due siti su una LAN a bassa latenza o una VLAN estesa. Stratus ftServer e ztC Endurance sono sistemi singoli situati in un unico luogo.

### SafeKit richiede un hardware specifico? {#does-safekit-require-specific-hardware}

**No.** SafeKit è un software installato su server fisici standard, macchine virtuali o istanze cloud con Windows o Linux, senza storage condiviso e senza hypervisor dedicato.

## Fonti {#sources}

Le informazioni sui prodotti di terze parti provengono dalla documentazione pubblica dei loro fornitori, verificata il 28 dicembre 2026:

  * Penguin Solutions: [Piattaforme di calcolo fault-tolerant (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Documentazione Stratus everRun: [Modalità di funzionamento](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Funzionamento ad alta disponibilità](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Creazione di una configurazione SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [requisiti, limiti e licenze vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite e ztC sono marchi di Penguin Solutions. VMware e vSphere sono marchi di Broadcom. Tutti gli altri marchi sono di proprietà dei rispettivi titolari.


{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}
