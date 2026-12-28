---
title: "SafeKit vs. Stratus: cluster HA ou servidor tolerante a falhas?"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun e ztC: cluster de alta disponibilidade ou tolerância a falhas? Compare RTO, falhas de software, atualizações, locais e custos."
category: "best-practises"
lang: "pt-pt"
topics: "Resposta rápida: SafeKit vs. Stratus, Índice, Qual é a diferença entre alta disponibilidade e tolerância a falhas?, A linha de produtos tolerantes a falhas Stratus, Prós e contras: SafeKit vs. Stratus vs. VMware FT, Quando escolher Stratus e quando escolher SafeKit, Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas, Fontes"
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
schemaFaq: [{"question": "SafeKit é uma alternativa ao Stratus everRun?", "answer": "**Sim, para aplicações que podem ser reiniciadas.** Ambas funcionam em dois servidores padrão. everRun protege máquinas virtuais inteiras no seu próprio anfitrião baseado em KVM, com um nível de HA e um nível de tolerância a falhas (FT). SafeKit funciona nos seus servidores Windows ou Linux existentes, VMs ou instâncias na nuvem e protege a aplicação ou a VM, com replicação em tempo real e failover automático em cerca de um minuto."}, {"question": "A tolerância a falhas protege contra falhas de software?", "answer": "**Não contra falhas dentro do sistema protegido.** Um servidor ou máquina virtual tolerante a falhas executa o sistema operativo e a aplicação como uma única imagem. Mascaram-se falhas de hardware, mas uma falha ou bloqueio da aplicação ou do sistema operativo convidado ocorre nessa única imagem. SafeKit deteta falhas da aplicação com verificadores e reinicia a aplicação, localmente ou no outro servidor, num sistema operativo separado."}, {"question": "Qual é o tempo de recuperação do SafeKit em comparação com Stratus?", "answer": "Em caso de falha de hardware, um sistema tolerante a falhas tem um tempo de recuperação (RTO) de zero: a aplicação continua a funcionar. SafeKit reinicia a aplicação no outro servidor em cerca de um minuto. Ambos não perdem dados confirmados (RPO = 0): SafeKit utiliza replicação síncrona."}, {"question": "Stratus ou SafeKit podem ser executados em dois locais diferentes?", "answer": "**Sim, ambos, dentro de distâncias de metro.** Stratus documenta everRun SplitSite com um serviço de quórum obrigatório e uma latência máxima de ida e volta de 10 ms para máquinas virtuais de alta disponibilidade e 2 ms para máquinas virtuais de tolerância a falhas. SafeKit executa os seus dois nós em duas salas de computadores ou dois locais numa LAN de baixa latência ou VLAN estendida. Stratus ftServer e ztC Endurance são sistemas únicos localizados num só lugar."}, {"question": "SafeKit requer hardware específico?", "answer": "**Não.** SafeKit é um software instalado em servidores físicos padrão, máquinas virtuais ou instâncias na nuvem que executam Windows ou Linux, sem armazenamento partilhado e sem hipervisor dedicado."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 53 expressions"
---

# SafeKit vs. Stratus: Cluster de alta disponibilidade ou servidor tolerante a falhas? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun e ztC: cluster de alta disponibilidade ou tolerância a falhas? Compare RTO, falhas de software, atualizações, locais e custos.

</div>

![Cluster de alta disponibilidade com failover entre dois servidores versus um sistema tolerante a falhas a funcionar em modo síncrono](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Resposta rápida: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** vende plataformas tolerantes a falhas (ztC Endurance, ftServer, ztC Edge) e software de tolerância a falhas (everRun). Estas mantêm um servidor ou uma máquina virtual a funcionar através de falhas de hardware **sem reinicialização (RTO = 0)**.

**SafeKit** é um software de alta disponibilidade para Windows e Linux. Replica dados de forma síncrona entre dois servidores padrão e **reinicia a aplicação no outro servidor em cerca de um minuto**, sem perda de dados (RPO = 0).

Escolha um sistema tolerante a falhas quando nenhuma interrupção é aceitável e o principal risco é o hardware. Escolha SafeKit quando também precisa de proteção contra **falhas de aplicações e sistemas operativos**, **atualizações servidor a servidor**, **duas salas de computadores ou locais**, e **hardware padrão, máquinas virtuais ou nuvem**.

{{%  insert-safekit-4-buttons-pt-pt  %}}

## Índice {#table-of-contents}

  * [Qual é a diferença entre alta disponibilidade e tolerância a falhas?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [A linha de produtos tolerantes a falhas Stratus](#stratus-product-line)
  * [Prós e contras: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Quando escolher Stratus e quando escolher SafeKit](#when-to-choose-stratus-or-safekit)
  * [Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas](#faq-safekit-vs-stratus)
  * [Fontes](#sources)
  * [🔍 Explore SafeKit](#hub)

## Qual é a diferença entre alta disponibilidade e tolerância a falhas? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![Cluster de alta disponibilidade SafeKit comparado com um sistema tolerante a falhas: reinício da aplicação versus failover ininterrupto do hardware](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### O que é alta disponibilidade? {#what-is-high-availability}

Um **cluster de alta disponibilidade (HA)** utiliza dois servidores. Quando ocorre uma falha de hardware ou software, a aplicação crítica é **reiniciada** no outro servidor. A breve interrupção é o tempo necessário para detetar a falha e reiniciar a aplicação.

Existem dois tipos de clusters de alta disponibilidade:

  * **Os clusters de hardware** dependem de discos partilhados, o que cria dependências entre os servidores e o matriz de discos partilhada.
  * **Os clusters de software**, como SafeKit dependem da **replicação de dados em tempo real** e são independentes do hardware: funcionam em servidores físicos, máquinas virtuais ou na nuvem.

### O que é tolerância a falhas? {#what-is-fault-tolerance}

Um **sistema tolerante a falhas (FT)** duplica o hardware, ou a máquina virtual, e mantém ambas as cópias sincronizadas. Quando um componente falha, a cópia redundante continua **sem reiniciar** o sistema operativo ou a aplicação.

A tolerância a falhas é implementada de três formas:

  * **Hardware tolerante a falhas**: componentes redundantes apresentados como um único servidor (Stratus ztC Endurance, Stratus ftServer).
  * **Software de tolerância a falhas em dois servidores**: uma camada de virtualização dedicada mantém uma máquina virtual sincronizada entre duas máquinas físicas (nível Stratus everRun FT).
  * **Funcionalidade do hipervisor**: uma cópia secundária de uma máquina virtual segue a máquina virtual principal noutro anfitrião (Tolerância a Falhas VMware vSphere).

Em todos os três casos, o sistema operativo e a aplicação são executados como **uma única imagem**. A tolerância a falhas mascara as falhas de hardware, mas uma falha ou bloqueio da aplicação ou do sistema operativo convidado ocorre nessa única imagem e não é mascarada.

## A linha de produtos tolerantes a falhas Stratus {#stratus-product-line}

Os produtos Stratus são agora vendidos pela Penguin Solutions. A linha atual de produtos, conforme descrita pelo fornecedor:

Produto | Tipo | Principais características (documentação do fornecedor)  
---|---|---  
**Stratus ztC Endurance** | Hardware tolerante a falhas | Quatro pares de módulos redundantes, substituíveis a quente (computação, armazenamento, E/S, energia) que funcionam como um único sistema. Suporta Windows Server (com Hyper-V opcional), Red Hat Enterprise Linux, Oracle Linux e VMware vSphere. Anunciado com 99,99999% de disponibilidade, sujeito a peças autorizadas, um contrato de suporte ativo e atualizações recomendadas.  
**Stratus ftServer** | Hardware tolerante a falhas | Tolerância a falhas baseada em hardware, sem um único ponto de falha, anunciada com mais de 99,999% de disponibilidade.  
**Stratus everRun** | Software em dois servidores padrão | Protege máquinas virtuais num anfitrião baseado em KVM instalado em duas máquinas físicas. Dois níveis por VM: **HA** (algumas falhas requerem um reinício automático da VM, para aplicações que toleram interrupções de alguns minutos) e **FT** (sem tempo de inatividade em caso de falha de hardware). Opção SplitSite para dois locais.  
**Stratus ztC Edge** | Plataforma de ponta | Plataforma de computação de ponta robusta com virtualização integrada e proteção automatizada para locais de tecnologia operacional.  
  
O produto mais próximo do SafeKit é **everRun**: ambos utilizam dois servidores padrão. A diferença reside no nível de proteção: everRun protege **máquinas virtuais** no seu próprio anfitrião de virtualização, enquanto SafeKit protege uma **aplicação ou uma VM** nos seus servidores Windows ou Linux existentes, VMs ou instâncias na nuvem.

## Prós e contras: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Comparação entre SafeKit, os produtos tolerantes a falhas Stratus e VMware vSphere Fault Tolerance**

Critérios | SafeKit (software de cluster de alta disponibilidade) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Qualquer servidor físico padrão, máquina virtual ou instância na nuvem | Hardware tolerante a falhas Stratus | Dois servidores x86 padrão com o anfitrião everRun | Hosts ESXi com CPUs compatíveis com vMotion e uma rede de registo de 10 Gbit  
Sistemas operativos | Windows e Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Máquinas virtuais convidadas no anfitrião everRun baseado em KVM | Máquinas Virtuais Convidado no vSphere  
O que está protegido | A aplicação (ou uma máquina virtual completa com Hyper-V ou KVM) | O servidor inteiro | Máquinas Virtuais Completas | Máquinas Virtuais Completas  
Falha de hardware | A aplicação foi reiniciada no outro servidor | Sem interrupções | Nível FT: sem interrupções. Nível HA: algumas falhas requerem reinicialização da VM | Sem interrupções  
Falha da aplicação ou do sistema operativo | Detetado pelos verificadores; aplicação reiniciada localmente ou no outro servidor, num sistema operativo separado | Cobre falhas de hardware; uma aplicação ou o sistema operativo falha na imagem única do sistema e precisa de ser reiniciado | O nível FT abrange falhas de hardware; uma aplicação ou o sistema operativo convidado falha na imagem da VM única e precisa de ser reiniciado | Cobre falhas do anfitrião; uma aplicação ou o sistema operativo convidado falha na imagem da máquina virtual e precisa de ser reiniciado  
Tempo de recuperação (RTO) | Cerca de 1 minuto | 0 em caso de falha de hardware | 0 (FT) ou uma reinicialização da VM (HA) | 0 em caso de falha do anfitrião  
Perda de dados (RPO) | 0 (replicação síncrona) | 0 | 0 | 0  
Atualizações do sistema operativo e das aplicações | Servidor a servidor; as versões N e N+1 podem coexistir | Imagem única: uma atualização que requer reinicialização interrompe a aplicação | Imagem de máquina virtual única | Imagem de máquina virtual única  
Dois quartos ou dois locais | Sim, numa LAN de baixa latência ou numa VLAN estendida | Chassi único: componentes redundantes num único sistema e numa única localização | Sim, com SplitSite: quórum necessário, ≤10 ms RTT (VMs HA), ≤2 ms RTT (VMs FT) | Opção de Tolerância a Falhas do Metro Cluster no vSphere 8 (consulte a documentação do fornecedor)  
Limites de tamanho | Alguns TB e menos de cerca de 1 milhão de ficheiros replicados por módulo mirror ; até 32 módulos mirror por cluster | Por modelo de plataforma | Por cada sistema everRun | Até 2 vCPUs por VM FT (vSphere Standard/Enterprise), até 8 (Enterprise Plus, VVF)  
Modelo de custos | Licença de software perpétua por servidor, para os servidores que já possui | Hardware dedicado e contrato de suporte | Licença de software e suporte em dois servidores | Incluído nas edições vSphere ; requer licenciamento vSphere  
  
**Em resumo**, os sistemas tolerantes a falhas **não apresentam interrupções em caso de falhas de hardware**. SafeKit permite **um reinício em um minuto**, mas também cobre **falhas de software**, **atualizações contínuas** e **dois locais**, em **servidores padrão** **sem armazenamento partilhado**.

## Quando escolher Stratus e quando escolher SafeKit {#when-to-choose-stratus-or-safekit}

### Quando um sistema tolerante a falhas é a melhor opção {#when-to-choose-fault-tolerance}

  * **Nenhuma interrupção é aceitável**, nem mesmo um minuto: por exemplo, um processo que perde o seu estado ou as suas ligações quando reiniciado.
  * A aplicação **não consegue reiniciar de forma limpa** ou não é possível programá-la para reiniciar automaticamente.
  * Pretende **uma caixa** num local remoto ou industrial, com peças substituíveis a quente, com manutenção feita por pessoal local.
  * **A falha de hardware** é o principal risco e o software é estável.

### Quando SafeKit é a melhor opção {#when-to-choose-safekit}

  * A aplicação **reinicia em alguns segundos ou minutos** e um RTO de cerca de um minuto é aceitável.
  * É preciso ter proteção contra **falhas de aplicações e de sistemas operativos**, as causas mais comuns de interrupções no serviço.
  * Pretende aplicar **correções e atualizações servidor a servidor**, sem interrupções planeadas de todo o sistema.
  * Os dois nós devem estar em **duas salas de computadores ou em dois locais**.
  * Pretende utilizar **servidores padrão, máquinas virtuais ou instâncias na nuvem**, Windows ou Linux, sem hardware dedicado ou um hipervisor dedicado.
  * Você é um **fornecedor de software** que deseja adicionar uma [opção simples de alta disponibilidade à sua aplicação](</pt-pt/use-cases/application-clustering-software/>).

Para mais informações sobre os objetivos de recuperação, consulte [RPO e RTO](</pt-pt/best-practises/what-is-rpo-and-rto-with-examples/>), [HA de VM vs. HA de aplicação](</pt-pt/best-practises/vm-ha-vs-application-ha/>) e [alta disponibilidade de Edge](</pt-pt/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas {#faq-safekit-vs-stratus}

### SafeKit é uma alternativa ao Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Sim, para aplicações que podem ser reiniciadas.** Ambas funcionam em dois servidores padrão. everRun protege máquinas virtuais inteiras no seu próprio anfitrião baseado em KVM, com um nível de HA e um nível de tolerância a falhas (FT). SafeKit funciona nos seus servidores Windows ou Linux existentes, VMs ou instâncias na nuvem e protege a aplicação ou a VM, com replicação em tempo real e failover automático em cerca de um minuto.

### A tolerância a falhas protege contra falhas de software? {#does-fault-tolerance-protect-against-software-failures}

**Não contra falhas dentro do sistema protegido.** Um servidor ou máquina virtual tolerante a falhas executa o sistema operativo e a aplicação como uma única imagem. Mascaram-se falhas de hardware, mas uma falha ou bloqueio da aplicação ou do sistema operativo convidado ocorre nessa única imagem. SafeKit deteta falhas da aplicação com verificadores e reinicia a aplicação, localmente ou no outro servidor, num sistema operativo separado.

### Qual é o tempo de recuperação do SafeKit em comparação com Stratus? {#recovery-time-safekit-vs-stratus}

Em caso de falha de hardware, um sistema tolerante a falhas tem um tempo de recuperação (RTO) de zero: a aplicação continua a funcionar. SafeKit reinicia a aplicação no outro servidor em cerca de um minuto. Ambos não perdem dados confirmados (RPO = 0): SafeKit utiliza replicação síncrona.

### Stratus ou SafeKit podem ser executados em dois locais diferentes? {#two-sites-stratus-safekit}

**Sim, ambos, dentro de distâncias de metro.** Stratus documenta everRun SplitSite com um serviço de quórum obrigatório e uma latência máxima de ida e volta de 10 ms para máquinas virtuais de alta disponibilidade e 2 ms para máquinas virtuais de tolerância a falhas. SafeKit executa os seus dois nós em duas salas de computadores ou dois locais numa LAN de baixa latência ou VLAN estendida. Stratus ftServer e ztC Endurance são sistemas únicos localizados num só lugar.

### SafeKit requer hardware específico? {#does-safekit-require-specific-hardware}

**Não.** SafeKit é um software instalado em servidores físicos padrão, máquinas virtuais ou instâncias na nuvem que executam Windows ou Linux, sem armazenamento partilhado e sem hipervisor dedicado.

## Fontes {#sources}

As informações sobre produtos de terceiros provêm da documentação pública dos seus fornecedores, consultada em 28 de dezembro de 2026:

  * Penguin Solutions: [Plataformas de computação tolerantes a falhas (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Documentação Stratus everRun: [Modos de operação](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Operação de alta disponibilidade](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Criação de uma configuração SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [Requisitos, limites e licenciamento da Tolerância a Falhas vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite e ztC são marcas comerciais da Penguin Solutions. VMware e vSphere são marcas comerciais da Broadcom. Todas as outras marcas comerciais são propriedade dos seus respetivos proprietários.


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}
