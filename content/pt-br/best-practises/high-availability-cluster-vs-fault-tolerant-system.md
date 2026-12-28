---
title: "SafeKit vs. Stratus: cluster HA ou servidor tolerante a falhas?"
canonical: "https://safekit.eviden.com/pt-br/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun e ztC: cluster de alta disponibilidade ou tolerância a falhas? Compare RTO, falhas de software, atualizações, locais e custos."
category: "best-practises"
lang: "pt-br"
topics: "Resposta rápida: SafeKit vs. Stratus, Índice, Qual a diferença entre alta disponibilidade e tolerância a falhas?, A linha de produtos tolerantes a falhas Stratus, Prós e contras: SafeKit vs. Stratus vs. VMware FT, Quando escolher Stratus e quando escolher SafeKit, Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas, Fontes"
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
schemaFaq: [{"question": "SafeKit é uma alternativa ao Stratus everRun?", "answer": "**Sim, para aplicações que podem ser reiniciadas.** Ambas funcionam em dois servidores padrão. everRun protege máquinas virtuais inteiras em seu próprio host baseado em KVM, com um nível de HA e um nível de tolerância a falhas (FT). SafeKit funciona em seus servidores Windows ou Linux existentes, VMs ou instâncias de nuvem e protege a aplicação ou a VM, com replicação em tempo real e failover automático em cerca de um minuto."}, {"question": "A tolerância a falhas protege contra falhas de software?", "answer": "**Não contra falhas dentro do sistema protegido.** Um servidor ou VM tolerante a falhas executa o sistema operacional e o aplicativo como uma única imagem. Ele mascara falhas de hardware, mas uma falha ou travamento do aplicativo ou do sistema operacional convidado ocorre nessa única imagem. SafeKit detecta falhas de aplicativo com verificadores e reinicia o aplicativo, localmente ou no outro servidor, em um sistema operacional separado."}, {"question": "Qual é o tempo de recuperação do SafeKit em comparação com Stratus?", "answer": "Em caso de falha de hardware, um sistema tolerante a falhas tem um tempo de recuperação (RTO) de zero: o aplicativo continua em execução. SafeKit reinicia o aplicativo no outro servidor em cerca de um minuto. Ambos não perdem dados confirmados (RPO = 0): SafeKit usa replicação síncrona."}, {"question": "Stratus ou SafeKit podem ser executados em dois locais?", "answer": "**Sim, ambos, dentro de distâncias metropolitanas.** Stratus documenta everRun SplitSite com um serviço de quórum obrigatório e uma latência máxima de ida e volta de 10 ms para VMs de HA e 2 ms para VMs de FT. SafeKit executa seus dois nós em duas salas de computadores ou dois locais em uma LAN de baixa latência ou VLAN estendida. Stratus ftServer e ztC Endurance são sistemas únicos localizados em um só lugar."}, {"question": "SafeKit requer hardware específico?", "answer": "**Não.** SafeKit é um software instalado em servidores físicos padrão, máquinas virtuais ou instâncias de nuvem que executam Windows ou Linux, sem armazenamento compartilhado e sem hipervisor dedicado."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 53 expressions"
---

# SafeKit vs. Stratus: cluster de alta disponibilidade ou servidor tolerante a falhas? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun e ztC: cluster de alta disponibilidade ou tolerância a falhas? Compare RTO, falhas de software, atualizações, locais e custos.

</div>

![Cluster de alta disponibilidade com failover entre dois servidores versus um sistema tolerante a falhas executado em lockstep](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Resposta rápida: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** vende plataformas tolerantes a falhas (ztC Endurance, ftServer, ztC Edge) e software de tolerância a falhas (everRun). Elas mantêm um servidor ou uma máquina virtual em funcionamento através de falhas de hardware **sem reinicialização (RTO = 0)**.

**SafeKit** é um software de alta disponibilidade para Windows e Linux. Ele replica dados de forma síncrona entre dois servidores padrão e **reinicia o aplicativo no outro servidor em cerca de um minuto**, sem perda de dados (RPO = 0).

Escolha um sistema tolerante a falhas quando nenhuma interrupção for aceitável e o principal risco for o hardware. Escolha SafeKit quando você também precisar de proteção contra **falhas de aplicativos e do sistema operacional**, **atualizações servidor a servidor**, **duas salas de servidores ou locais**, e **hardware padrão, máquinas virtuais ou nuvem**.

{{%  insert-safekit-4-buttons-pt-br  %}}

## Índice {#table-of-contents}

  * [Qual a diferença entre alta disponibilidade e tolerância a falhas?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [A linha de produtos tolerantes a falhas Stratus](#stratus-product-line)
  * [Prós e contras: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Quando escolher Stratus e quando escolher SafeKit](#when-to-choose-stratus-or-safekit)
  * [Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas](#faq-safekit-vs-stratus)
  * [Fontes](#sources)
  * [🔍 Explore SafeKit](#hub)

## Qual a diferença entre alta disponibilidade e tolerância a falhas? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![Cluster de alta disponibilidade SafeKit em comparação com um sistema tolerante a falhas: reinicialização da aplicação versus failover ininterrupto de hardware](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### O que é alta disponibilidade? {#what-is-high-availability}

Um **cluster de alta disponibilidade (HA)** usa dois servidores. Quando ocorre uma falha de hardware ou software, o aplicativo crítico é **reiniciado** no outro servidor. A breve interrupção é o tempo necessário para detectar a falha e reiniciar o aplicativo.

Existem dois tipos de clusters de HA:

  * **Os clusters de hardware** dependem de discos compartilhados, o que cria dependências entre os servidores e o array de discos compartilhado.
  * **Os clusters de software**, como SafeKit, dependem da **replicação de dados em tempo real** e são independentes de hardware: eles funcionam em servidores físicos, máquinas virtuais ou na nuvem.

### O que é tolerância a falhas? {#what-is-fault-tolerance}

Um **sistema tolerante a falhas (FT)** duplica o hardware ou a máquina virtual e mantém ambas as cópias sincronizadas. Quando um componente falha, a cópia redundante continua **sem reiniciar** o sistema operacional ou o aplicativo.

A tolerância a falhas é implementada de três maneiras:

  * **Hardware tolerante a falhas**: componentes redundantes apresentados como um único servidor (Stratus ztC Endurance, Stratus ftServer).
  * **Software de tolerância a falhas em dois servidores**: uma camada de virtualização dedicada mantém uma máquina virtual sincronizada em duas máquinas físicas (nível Stratus everRun FT).
  * **Recurso do hipervisor**: uma cópia secundária de uma VM segue a VM principal em outro host (Tolerância a Falhas VMware vSphere).

Em todos os três casos, o sistema operacional e o aplicativo são executados como **uma única imagem**. A tolerância a falhas mascara as falhas de hardware, mas uma falha ou travamento do aplicativo ou do sistema operacional convidado ocorre nessa única imagem e não é mascarada.

## A linha de produtos tolerantes a falhas Stratus {#stratus-product-line}

Os produtos Stratus agora são vendidos pela Penguin Solutions. A linha atual, conforme descrita pelo fornecedor:

Produto | Tipo | Principais características (documentação do fornecedor)  
---|---|---  
**Stratus ztC Endurance** | Hardware tolerante a falhas | Quatro pares de módulos redundantes e substituíveis a quente (computação, armazenamento, E/S, energia) que atuam como um único sistema. Suporta Windows Server (com Hyper-V opcional), Red Hat Enterprise Linux, Oracle Linux e VMware vSphere. Anunciado com 99,99999% de disponibilidade, sujeito a peças autorizadas, um contrato de suporte ativo e atualizações recomendadas.  
**Stratus ftServer** | Hardware tolerante a falhas | Tolerância a falhas baseada em hardware, sem ponto único de falha, com disponibilidade anunciada de mais de 99,999%.  
**Stratus everRun** | Software em dois servidores padrão | Protege máquinas virtuais em um host baseado em KVM instalado em duas máquinas físicas. Dois níveis por VM: **HA** (algumas falhas exigem uma reinicialização automática da VM, para aplicações que toleram interrupções de alguns minutos) e **FT** (sem tempo de inatividade em caso de falha de hardware). Opção SplitSite para dois sites.  
**Stratus ztC Edge** | Plataforma de ponta | Plataforma de computação de ponta robusta com virtualização integrada e proteção automatizada para locais de OT.  
  
O produto mais próximo do SafeKit é **everRun**: ambos usam dois servidores padrão. A diferença está no nível de proteção: everRun protege **máquinas virtuais** em seu próprio host de virtualização, enquanto SafeKit protege um **aplicativo ou uma VM** em seus servidores Windows ou Linux existentes, VMs ou instâncias de nuvem.

## Prós e contras: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Comparação entre SafeKit, os produtos tolerantes a falhas Stratus e VMware vSphere Fault Tolerance**

Critérios | SafeKit (software de cluster de alta disponibilidade) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Qualquer servidor físico padrão, máquina virtual ou instância de nuvem | Hardware tolerante a falhas Stratus | Dois servidores x86 padrão com o host everRun | Hosts ESXi com CPUs compatíveis com vMotion e uma rede de registro de 10 Gbit  
Sistemas operacionais | Windows e Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Máquinas virtuais convidadas no host everRun baseado em KVM | Máquinas virtuais convidadas no vSphere  
O que é protegido | O aplicativo (ou uma máquina virtual completa com Hyper-V ou KVM) | O servidor inteiro | Máquinas virtuais inteiras | Máquinas virtuais inteiras  
Falha de hardware | O aplicativo foi reiniciado no outro servidor | Sem interrupção | Nível FT: sem interrupção. Nível HA: algumas falhas exigem uma reinicialização da VM | Sem interrupção  
Falha no aplicativo ou no sistema operacional | Detetado pelos verificadores; aplicação reiniciada localmente ou no outro servidor, num sistema operativo separado | Cobre falhas de hardware; ocorre uma falha de aplicativo ou do sistema operacional na imagem do sistema único e é necessário reiniciar | O nível FT cobre falhas de hardware; um aplicativo ou falha do sistema operacional convidado ocorre na imagem de VM única e precisa ser reiniciado | Cobre falhas do host; ocorre uma falha de aplicativo ou do sistema operacional convidado na imagem de VM única e precisa de reinicialização  
Tempo de recuperação (RTO) | Cerca de 1 minuto | 0 em caso de falha de hardware | 0 (FT) ou uma reinicialização da VM (HA) | 0 em caso de falha do host  
Perda de dados (RPO) | 0 (replicação síncrona) | 0 | 0 | 0  
Atualizações do sistema operacional e de aplicativos | Servidor por servidor; as versões N e N+1 podem coexistir | Imagem única: uma atualização que precisa de reinicialização interrompe o aplicativo | Imagem de máquina virtual única | Imagem de máquina virtual única  
Dois quartos ou dois locais | Sim, em uma LAN de baixa latência ou VLAN estendida | Chassi único: componentes redundantes em um único sistema e em um único local | Sim, com SplitSite: quórum necessário, ≤10 ms RTT (VMs HA), ≤2 ms RTT (VMs FT) | Opção de tolerância a falhas do Metro Cluster no vSphere 8 (consulte a documentação do fornecedor)  
Limites de tamanho | Alguns TB e menos de 1 milhão de arquivos replicados por módulo mirror ; até 32 módulos mirror por cluster | Por modelo de plataforma | Por sistema everRun | Até 2 vCPUs por VM FT (vSphere Standard/Enterprise), até 8 (Enterprise Plus, VVF)  
Modelo de custo | Licença de software perpétua por servidor, em servidores que você já possui | Hardware dedicado e contrato de suporte | Licença de software e suporte em dois servidores | Incluído nas edições vSphere ; requer licenciamento vSphere  
  
**Em resumo**, os sistemas tolerantes a falhas **não apresentam interrupção em caso de falhas de hardware**. SafeKit permite **reiniciar em um minuto**, mas também cobre **falhas de software**, **atualizações contínuas** e **dois sites**, em **servidores padrão** **sem armazenamento compartilhado**.

## Quando escolher Stratus e quando escolher SafeKit {#when-to-choose-stratus-or-safekit}

### Quando um sistema tolerante a falhas é a melhor opção {#when-to-choose-fault-tolerance}

  * **Nenhuma interrupção é aceitável**, nem mesmo um minuto: por exemplo, um processo que perde seu estado ou suas conexões ao ser reiniciado.
  * O aplicativo **não pode ser reiniciado de forma limpa** ou não pode ser configurado para reinicialização automática.
  * Você quer **uma caixa** em um local remoto ou industrial, com peças que podem ser trocadas a quente e com manutenção feita por uma equipe local.
  * **A falha de hardware** é o principal risco e o software é estável.

### Quando SafeKit é a melhor opção {#when-to-choose-safekit}

  * O aplicativo **reinicia em alguns segundos ou minutos**, e um RTO de cerca de um minuto é aceitável.
  * Você precisa de proteção contra **falhas de aplicativos e do sistema operacional**, as causas mais comuns de inatividade.
  * Você quer aplicar **patches e atualizações em cada servidor**, sem tempo de inatividade planejado para todo o sistema.
  * Os dois nós devem estar em **duas salas de computadores ou em dois locais**.
  * Você quer usar **servidores padrão, máquinas virtuais ou instâncias de nuvem**, Windows ou Linux, sem hardware dedicado ou um hipervisor dedicado.
  * Você é um **fornecedor de software** que deseja adicionar uma [opção simples de alta disponibilidade ao seu aplicativo](</pt-br/use-cases/application-clustering-software/>).

Para saber mais sobre os objetivos de recuperação, consulte [RPO e RTO](</pt-br/best-practises/what-is-rpo-and-rto-with-examples/>), [HA de VM vs. HA de aplicação](</pt-br/best-practises/vm-ha-vs-application-ha/>) e [alta disponibilidade de Edge](</pt-br/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## Perguntas Frequentes: SafeKit vs. Stratus e tolerância a falhas {#faq-safekit-vs-stratus}

### SafeKit é uma alternativa ao Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Sim, para aplicações que podem ser reiniciadas.** Ambas funcionam em dois servidores padrão. everRun protege máquinas virtuais inteiras em seu próprio host baseado em KVM, com um nível de HA e um nível de tolerância a falhas (FT). SafeKit funciona em seus servidores Windows ou Linux existentes, VMs ou instâncias de nuvem e protege a aplicação ou a VM, com replicação em tempo real e failover automático em cerca de um minuto.

### A tolerância a falhas protege contra falhas de software? {#does-fault-tolerance-protect-against-software-failures}

**Não contra falhas dentro do sistema protegido.** Um servidor ou VM tolerante a falhas executa o sistema operacional e o aplicativo como uma única imagem. Ele mascara falhas de hardware, mas uma falha ou travamento do aplicativo ou do sistema operacional convidado ocorre nessa única imagem. SafeKit detecta falhas de aplicativo com verificadores e reinicia o aplicativo, localmente ou no outro servidor, em um sistema operacional separado.

### Qual é o tempo de recuperação do SafeKit em comparação com Stratus? {#recovery-time-safekit-vs-stratus}

Em caso de falha de hardware, um sistema tolerante a falhas tem um tempo de recuperação (RTO) de zero: o aplicativo continua em execução. SafeKit reinicia o aplicativo no outro servidor em cerca de um minuto. Ambos não perdem dados confirmados (RPO = 0): SafeKit usa replicação síncrona.

### Stratus ou SafeKit podem ser executados em dois locais? {#two-sites-stratus-safekit}

**Sim, ambos, dentro de distâncias metropolitanas.** Stratus documenta everRun SplitSite com um serviço de quórum obrigatório e uma latência máxima de ida e volta de 10 ms para VMs de HA e 2 ms para VMs de FT. SafeKit executa seus dois nós em duas salas de computadores ou dois locais em uma LAN de baixa latência ou VLAN estendida. Stratus ftServer e ztC Endurance são sistemas únicos localizados em um só lugar.

### SafeKit requer hardware específico? {#does-safekit-require-specific-hardware}

**Não.** SafeKit é um software instalado em servidores físicos padrão, máquinas virtuais ou instâncias de nuvem que executam Windows ou Linux, sem armazenamento compartilhado e sem hipervisor dedicado.

## Fontes {#sources}

As informações sobre produtos de terceiros são provenientes da documentação pública dos seus fornecedores, verificadas em 28 de dezembro de 2026:

  * Penguin Solutions: [Plataformas de computação tolerantes a falhas (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Documentação Stratus everRun: [Modos de operação](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Operação de alta disponibilidade](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Criando uma configuração SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [Requisitos, limites e licenciamento vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite e ztC são marcas comerciais da Penguin Solutions. VMware e vSphere são marcas comerciais da Broadcom. Todas as outras marcas comerciais são propriedade de seus respectivos proprietários.


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}
