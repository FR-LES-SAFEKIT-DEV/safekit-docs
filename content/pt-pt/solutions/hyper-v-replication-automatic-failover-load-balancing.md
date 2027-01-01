---
title: "Cluster de failover Hyper-V sem disco partilhado"
canonical: "https://safekit.eviden.com/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidade de Hyper-V com SafeKit: replicação síncrona e failover automático de VMs em 2 servidores, sem SAN, testemunha nem Active Directory."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do Hyper-V, Como funciona o módulo hyperv.safe, O que acontece durante um failover do Hyper-V, Alta disponibilidade nativa do Hyper-V e SafeKit, Comparação das soluções de HA de VM do mercado, Quando o SafeKit não é a escolha certa para o Hyper-V, Perguntas frequentes sobre alta disponibilidade do Hyper-V, Páginas relacionadas"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Cluster de failover Hyper-V sem disco partilhado {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade de Hyper-V sem SAN: o SafeKit replica máquinas virtuais em tempo real entre dois servidores e reinicia-as automaticamente em caso de falha.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster de alta disponibilidade Hyper-V do SafeKit: replicação de VM em tempo real e failover automático](/images/pt-pt/safekit-vm-repli-720-720.svg "w:512")

## O que o SafeKit protege numa implementação do Hyper-V {#safekit-hyperv-ha-cluster}

A função Hyper-V está instalada nos dois servidores Windows. O SafeKit replica a pasta de cada máquina virtual (VM). Esta pasta tem de conter **todos os ficheiros da VM**:

  * a **configuração da VM** (`.vmcx`, `.vmrs`),
  * os **discos rígidos virtuais** (`.vhdx`),
  * os **pontos de verificação de produção** da VM.

A VM é criada apenas num servidor. No outro servidor, cria apenas a respetiva pasta vazia. No failover, o SafeKit regista a VM no Hyper-V do outro servidor a partir da configuração replicada e, em seguida, inicia-a.

A replicação é síncrona e ao nível do byte, com as permissões NTFS dos ficheiros. Uma escrita no disco virtual só é confirmada quando está nos dois servidores, pelo que nenhum dado escrito pela VM é perdido (RPO = 0).

A VM mantém o seu próprio endereço IP. Após um failover, reinicia no outro servidor com o mesmo endereço IP: não configura nenhum endereço IP virtual. Os dois servidores têm de estar na mesma LAN ou VLAN, com os mesmos nomes de comutadores virtuais.

Cada VM é executada no seu próprio módulo SafeKit (até 32 VMs). Escolhe o servidor primário de cada VM, pelo que os dois servidores podem executar VMs (ativo-ativo).

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Guia de instalação rápida: Hyper-V (hyperv.safe) ></a>

## Como funciona o módulo hyperv.safe {#hyperv-safe-module}

O módulo **hyperv.safe** é uma configuração do SafeKit pronta a utilizar com o Hyper-V em Windows. Basta definir alguns valores na consola web do SafeKit:

| Definição | Valor no hyperv.safe |
|---|---|
| `VM_PATH` | A raiz das pastas replicadas, por exemplo `D:\Repli-Hyper-V`. |
| `VM_NAME` | O nome Hyper-V da VM, por exemplo `VM1`. O SafeKit replica a pasta `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` e `FORCE_STOP` | `stop` por predefinição: o sistema operativo convidado encerra. `save` guarda o estado da VM e `off` desliga-a. |
| Arranque | `start_prim` inicia o serviço de gestão do Hyper-V, regista a VM se ainda não for conhecida neste servidor e inicia-a. Se um arranque normal falhar, remove o estado guardado e inicia novamente a VM. |
| Início no arranque | O SafeKit define a **Automatic Start Action** da VM como **Nothing**: é o SafeKit que inicia a VM, e não o anfitrião Hyper-V. |
| Checker da VM | Um checker personalizado (`vmcheck.ps1`) utiliza o **Hyper-V Heartbeat Service** da VM. Se a VM deixar de responder (bloqueada, com falha ou parada), o SafeKit reinicia-a no mesmo servidor. Após 3 reinícios em 24 horas, a VM faz failover para o outro servidor. Com a ação `stopstart`, faz failover de imediato. O checker aguarda 50 segundos pelo arranque da VM (`-InitialGrace 10`, em passos de 5 segundos). |
| VM existente | Se os ficheiros de uma VM estiverem em várias pastas, exporte a VM para uma única pasta e importe-a novamente. O script `preparevm.ps1` do módulo faz isto por si. |

A pasta replicada tem de estar num volume **NTFS**: o ReFS não é suportado. Utilize apenas **pontos de verificação de produção**: os pontos de verificação padrão não são suportados.

Os scripts do módulo são genéricos para qualquer VM Hyper-V. Não precisa de escrever scripts. Se precisar de uma sequência específica, pode personalizá-los a partir da consola web.

### Proteger as aplicações executadas na VM {#hyperv-applications-in-the-vm}

Com a alta disponibilidade ao nível da VM, o SafeKit reinicia toda a VM: o sistema operativo, as aplicações e os respetivos dados. Não precisa de conhecer as aplicações.

O checker da VM deteta que a VM está parada, com falha ou bloqueada. Não vê uma aplicação que falhe dentro de uma VM em execução. Para a detetar:

  * **Checker TCP:** adicione um checker TCP no endereço IP da VM e na porta da aplicação.
  * **Checker personalizado:** adicione um script que teste a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP.

Quando um checker deteta uma falha, o SafeKit reinicia a VM no mesmo servidor ou faz o failover da mesma para o outro servidor.

## O que acontece durante um failover do Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **Funcionamento normal:** a VM é executada no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nos ficheiros da VM.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se a VM deixar de responder ao heartbeat do Hyper-V, o SafeKit começa por reiniciá-la no mesmo servidor.
  3. **Failover:** o servidor secundário regista a VM no Hyper-V, se necessário, e inicia-a a partir da sua cópia atualizada dos ficheiros da VM.
  4. **Recuperação:** o sistema operativo convidado arranca como após uma falha de energia. Os sistemas de ficheiros e as bases de dados da VM efetuam a sua recuperação normal após falha (crash recovery). Como cada escrita foi replicada de forma síncrona, nenhum dado confirmado é perdido.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A VM continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque da VM.

Com a consola web, também pode mover uma VM para o outro servidor para uma manutenção planeada. O SafeKit encerra a VM corretamente e inicia-a no outro servidor. Não se trata de uma migração em direto (live migration): a VM é reiniciada.

## Alta disponibilidade nativa do Hyper-V e SafeKit {#safekit-hyperv-ha-comparison}

O Windows Server oferece opções nativas de alta disponibilidade para o Hyper-V. São a escolha certa para clusters grandes, com muitos anfitriões e migração em direto. O **SafeKit** é mais simples quando pretende um cluster Hyper-V de 2 servidores sem armazenamento partilhado, sem testemunha de quórum e sem Active Directory.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering numa SAN | Sim | 2 servidores + armazenamento partilhado + testemunha de quórum | Active Directory normalmente necessário (clusters de grupo de trabalho suportados para o Hyper-V desde o Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Sim | 2 servidores + testemunha de quórum | Edição Windows Server Datacenter  
Hyper-V Replica | Não: failover manual | 2 servidores | Replicação assíncrona, a cada 30 segundos, 5 ou 15 minutos: os dados recentes podem perder-se  
SafeKit | Sim | 2 servidores | Replicação síncrona de ficheiros e failover de VM num único produto; sem testemunha, sem Active Directory; Hyper-V em Windows Server ou Windows 11

{{%  insert-safekit-comparison-vm-ha-pt-pt  %}}

## Quando o SafeKit não é a escolha certa para o Hyper-V {#safekit-ha-limitations}

  * **Precisa de mais de dois anfitriões ou de migração em direto entre muitos anfitriões:** utilize o Windows Server Failover Clustering com armazenamento partilhado ou o Storage Spaces Direct.
  * **A aplicação não pode aceitar um reinício da VM:** um failover do SafeKit reinicia a VM. Para um failover mais curto, proteja a própria aplicação com um módulo ao nível da aplicação, por exemplo o módulo [SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **Os ficheiros da VM estão em ReFS ou utilizam pontos de verificação padrão:** mova-os para um volume NTFS e utilize pontos de verificação de produção.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona, como o Hyper-V Replica.
  * **As VMs são muito grandes:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Consulte todos os limites no [guia de instalação rápida do Hyper-V](/pt-pt/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Hyper-V {#hyperv-ha-faq}

### Preciso do Active Directory, de uma SAN ou de uma testemunha de quórum? {#hyperv-no-ad-san-witness}

Não. O SafeKit não utiliza o Windows Server Failover Clustering. Os dois servidores podem estar num grupo de trabalho, apenas com discos locais. Um checker split-brain substitui a testemunha de quórum.

### Os dois servidores podem executar VMs ao mesmo tempo? {#hyperv-active-active}

Sim. Implemente um módulo hyperv.safe para cada VM e escolha o respetivo servidor primário. Por exemplo, a VM 1 é executada no servidor 1 e a VM 2 no servidor 2. Cada VM é replicada para o outro servidor e faz failover de forma independente.

### A VM mantém o seu endereço IP após um failover? {#hyperv-ip-address}

Sim. A VM reinicia no outro servidor com o mesmo endereço IP. Os dois servidores têm de estar na mesma LAN ou VLAN, e os comutadores virtuais utilizados pela VM têm de ter os mesmos nomes nos dois servidores.

### O que monitoriza o checker da VM? {#hyperv-heartbeat-checker}

Utiliza o Hyper-V Heartbeat Service, um serviço de integração que é executado na VM. Se a VM não responder ao heartbeat, o SafeKit reinicia-a. Para uma manutenção, suspenda o checker antes de parar a VM ou de restaurar um ponto de verificação.

### Que sistemas operativos convidados são suportados? {#hyperv-guest-os}

O SafeKit não depende do sistema operativo convidado. Replica os ficheiros da VM e inicia a VM com o Hyper-V, pelo que as VMs Windows e Linux são protegidas da mesma forma. O checker da VM utiliza o Hyper-V Heartbeat Service: mantenha os serviços de integração do Hyper-V ativados na VM. Estão integrados no Windows e nos kernels Linux recentes.

### Posso proteger a aplicação dentro da VM? {#hyperv-application-protection}

Sim. Consulte [Proteger as aplicações executadas na VM](#hyperv-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Hyper-V (hyperv.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Alta disponibilidade do KVM](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade ao nível da VM ou ao nível da aplicação: qual escolher?](/pt-pt/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

Microsoft, Windows Server e Hyper-V são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-pt-pt  %}}