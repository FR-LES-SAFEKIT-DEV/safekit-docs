---
title: "공유 스토리지 없는 Hyper-V 장애 조치 클러스터"
canonical: "https://safekit.eviden.com/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "SafeKit을 사용한 Hyper-V 고가용성: SAN, 감시 서버 또는 Active Directory 없이 서버 2대에서 가상 머신의 동기 복제와 자동 페일오버를 제공합니다."
category: "solutions"
lang: "ko"
topics: "Hyper-V 배포에서 SafeKit이 보호하는 대상, hyperv.safe 모듈의 작동 방식, Hyper-V 페일오버 중에 일어나는 일, Hyper-V의 기본 고가용성과 SafeKit, 시중 VM HA 솔루션 비교, SafeKit이 Hyper-V에 적합하지 않은 경우, Hyper-V 고가용성 FAQ, 관련 페이지"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "SafeKit 가상 머신 고가용성: 두 하이퍼바이저 호스트 간 가상 머신을 복제하고 장애 후 두 번째 호스트에서 재시작"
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

# 공유 스토리지 없는 Hyper-V 장애 조치 클러스터 {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

SAN 없는 Hyper-V 고가용성: SafeKit은 서버 2대 간에 가상 머신을 실시간 복제하고 장애 시 자동으로 재시작합니다.

</div>

![SafeKit 가상 머신 고가용성: 두 하이퍼바이저 호스트 간 가상 머신을 복제하고 장애 후 두 번째 호스트에서 재시작](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit Hyper-V 고가용성 클러스터: 실시간 VM 복제 및 자동 페일오버](/images/ko/safekit-vm-repli-720-720.svg "w:512")

## Hyper-V 배포에서 SafeKit이 보호하는 대상 {#safekit-hyperv-ha-cluster}

Hyper-V 역할은 두 Windows 서버에 모두 설치됩니다. SafeKit은 각 가상 머신(VM)의 폴더를 복제합니다. 이 폴더에는 **VM의 모든 파일**이 들어 있어야 합니다.

  * **VM 구성**(`.vmcx`, `.vmrs`),
  * **가상 하드 디스크**(`.vhdx`),
  * VM의 **프로덕션 검사점**.

VM은 한 서버에서만 만듭니다. 다른 서버에서는 VM의 빈 폴더만 만듭니다. 페일오버 시 SafeKit은 복제된 구성을 사용하여 다른 서버의 Hyper-V에 VM을 등록한 다음 시작합니다.

복제는 동기식이며 바이트 수준에서 이루어지고, 파일의 NTFS 권한도 함께 복제됩니다. 가상 디스크에 대한 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 VM이 기록한 데이터는 손실되지 않습니다(RPO = 0).

VM은 자체 IP 주소를 유지합니다. 페일오버 후 VM은 다른 서버에서 같은 IP 주소로 다시 시작되므로 가상 IP 주소를 구성하지 않습니다. 두 서버는 같은 LAN 또는 VLAN에 있어야 하며, 가상 스위치 이름도 같아야 합니다.

각 VM은 자체 SafeKit 모듈에서 실행됩니다(최대 32개 VM). 각 VM의 기본 서버를 선택하므로 두 서버 모두 VM을 실행할 수 있습니다(액티브/액티브).

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ 빠른 설치 가이드: Hyper-V (hyperv.safe) ></a>

## hyperv.safe 모듈의 작동 방식 {#hyperv-safe-module}

**hyperv.safe** 모듈은 Windows의 Hyper-V용으로 바로 사용할 수 있는 SafeKit 구성입니다. SafeKit 웹 콘솔에서 몇 가지 값을 설정합니다.

| 설정 | hyperv.safe의 값 |
|---|---|
| `VM_PATH` | 복제 폴더의 루트입니다(예: `D:\Repli-Hyper-V`). |
| `VM_NAME` | VM의 Hyper-V 이름입니다(예: `VM1`). SafeKit은 `VM_PATH\VM_NAME` 폴더를 복제합니다. |
| `NORMAL_STOP` 및 `FORCE_STOP` | 기본값은 `stop`이며, 게스트 운영 체제가 종료됩니다. `save`는 VM 상태를 저장하고 `off`는 VM을 끕니다. |
| 시작 | `start_prim`은 Hyper-V 관리 서비스를 시작하고, 이 서버에 아직 등록되지 않은 VM이면 등록한 후 VM을 시작합니다. 일반 시작이 실패하면 저장된 상태를 제거하고 VM을 다시 시작합니다. |
| 부팅 시 시작 | SafeKit은 VM의 **Automatic Start Action**을 **Nothing**으로 설정합니다. VM은 Hyper-V 호스트가 아니라 SafeKit이 시작합니다. |
| VM 체커 | 사용자 지정 체커(`vmcheck.ps1`)는 VM의 **Hyper-V Heartbeat Service**를 사용합니다. VM이 응답하지 않으면(잠김, 크래시 또는 중지) SafeKit은 같은 서버에서 VM을 다시 시작합니다. 24시간 동안 3번 다시 시작한 후에는 VM이 다른 서버로 페일오버됩니다. `stopstart` 작업을 사용하면 즉시 페일오버됩니다. 체커는 VM이 부팅될 때까지 50초 동안 기다립니다(`-InitialGrace 10`, 5초 단위). |
| 기존 VM | VM 파일이 여러 폴더에 있으면 VM을 하나의 폴더로 내보낸 후 다시 가져옵니다. 모듈의 `preparevm.ps1` 스크립트가 이 작업을 대신 수행합니다. |

복제 폴더는 **NTFS** 볼륨에 있어야 하며, ReFS는 지원되지 않습니다. **프로덕션 검사점**만 사용하십시오. 표준 검사점은 지원되지 않습니다.

모듈의 스크립트는 모든 Hyper-V VM에 사용할 수 있는 범용 스크립트입니다. 스크립트를 작성할 필요가 없습니다. 특정한 순서가 필요하면 웹 콘솔에서 이 스크립트를 사용자 지정할 수 있습니다.

### VM에서 실행되는 애플리케이션 보호 {#hyperv-applications-in-the-vm}

VM 수준 고가용성에서 SafeKit은 운영 체제, 애플리케이션 및 해당 데이터를 포함한 VM 전체를 다시 시작합니다. 애플리케이션에 대해 알 필요가 없습니다.

VM 체커는 VM이 중지되었거나 크래시되었거나 잠긴 것을 감지합니다. 실행 중인 VM 내부에서 장애가 발생한 애플리케이션은 감지하지 못합니다. 이를 감지하려면 다음을 추가합니다.

  * **TCP 체커:** VM의 IP 주소와 애플리케이션 포트에 TCP 체커를 추가합니다.
  * **사용자 지정 체커:** SQL 쿼리나 HTTP 요청 등으로 애플리케이션을 테스트하는 스크립트를 추가합니다.

체커가 장애를 감지하면 SafeKit은 같은 서버에서 VM을 다시 시작하거나 다른 서버로 페일오버합니다.

## Hyper-V 페일오버 중에 일어나는 일 {#safekit-hyperv-ha-how-it-works}

  1. **정상 작동:** VM은 기본 서버에서 실행됩니다. SafeKit은 VM 파일에 대한 모든 쓰기를 보조 서버에 실시간으로 복제합니다.
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). VM이 Hyper-V 하트비트에 응답하지 않으면 SafeKit은 먼저 같은 서버에서 VM을 다시 시작합니다.
  3. **페일오버:** 보조 서버가 필요한 경우 Hyper-V에 VM을 등록하고, 최신 상태의 VM 파일 복사본에서 VM을 시작합니다.
  4. **복구:** 게스트 운영 체제는 정전 후와 같이 부팅됩니다. VM의 파일 시스템과 데이터베이스는 일반적인 크래시 복구를 수행합니다. 모든 쓰기가 동기식으로 복제되었으므로 커밋된 데이터는 손실되지 않습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 VM은 계속 실행됩니다.

페일오버 시간은 감지 시간에 VM 부팅 시간을 더한 값입니다.

계획된 유지 관리를 위해 웹 콘솔에서 VM을 다른 서버로 이동할 수도 있습니다. SafeKit은 VM을 정상적으로 종료하고 다른 서버에서 시작합니다. 이는 라이브 마이그레이션이 아니며 VM이 다시 시작됩니다.

## Hyper-V의 기본 고가용성과 SafeKit {#safekit-hyperv-ha-comparison}

Windows Server에는 Hyper-V용 기본 고가용성 옵션이 있습니다. 호스트가 많고 라이브 마이그레이션을 사용하는 대규모 클러스터에는 이 옵션이 올바른 선택입니다. 공유 스토리지, 쿼럼 감시, Active Directory 없이 서버 2대로 Hyper-V 클러스터를 구성하려면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
Hyper-V + SAN 기반 Windows Server Failover Clustering | 예 | 서버 2대 + 공유 스토리지 + 쿼럼 감시 | 일반적으로 Active Directory 필요(Windows Server 2025부터 Hyper-V용 작업 그룹 클러스터 지원)  
Hyper-V + Storage Spaces Direct | 예 | 서버 2대 + 쿼럼 감시 | Windows Server Datacenter 에디션  
Hyper-V Replica | 아니요: 수동 페일오버 | 서버 2대 | 30초, 5분 또는 15분 간격의 비동기 복제: 최근 데이터가 손실될 수 있음  
SafeKit | 예 | 서버 2대 | 동기식 파일 복제와 VM 페일오버를 하나의 제품으로 제공. 감시 서버 및 Active Directory 불필요. Windows Server 또는 Windows 11의 Hyper-V

{{%  insert-safekit-comparison-vm-ha-ko  %}}

## SafeKit이 Hyper-V에 적합하지 않은 경우 {#safekit-ha-limitations}

  * **3대 이상의 호스트 또는 여러 호스트 간 라이브 마이그레이션이 필요한 경우:** 공유 스토리지 또는 Storage Spaces Direct와 함께 Windows Server Failover Clustering을 사용하십시오.
  * **애플리케이션이 VM 재시작을 허용할 수 없는 경우:** SafeKit 페일오버는 VM을 다시 시작합니다. 페일오버 시간을 줄이려면 애플리케이션 수준 모듈(예: [SQL Server](/ko/solutions/sql-server-high-availability-synchronous-replication-failover/) 모듈)로 애플리케이션 자체를 보호하십시오.
  * **VM 파일이 ReFS에 있거나 표준 검사점을 사용하는 경우:** 파일을 NTFS 볼륨으로 옮기고 프로덕션 검사점을 사용하십시오.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 Hyper-V Replica와 같은 비동기 복제를 사용하십시오.
  * **VM이 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다.

모든 제한 사항은 [Hyper-V 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations)를 참조하십시오.

## Hyper-V 고가용성 FAQ {#hyperv-ha-faq}

### Active Directory, SAN 또는 쿼럼 감시가 필요합니까? {#hyperv-no-ad-san-witness}

아니요. SafeKit은 Windows Server Failover Clustering을 사용하지 않습니다. 두 서버는 로컬 디스크만 사용하여 작업 그룹에 속할 수 있습니다. 스플릿 브레인 체커가 쿼럼 감시를 대신합니다.

### 두 서버에서 동시에 VM을 실행할 수 있습니까? {#hyperv-active-active}

예. VM마다 hyperv.safe 모듈을 하나씩 배포하고 기본 서버를 선택합니다. 예를 들어 VM 1은 서버 1에서, VM 2는 서버 2에서 실행됩니다. 각 VM은 다른 서버에 복제되며 독립적으로 페일오버됩니다.

### 페일오버 후에도 VM의 IP 주소가 유지됩니까? {#hyperv-ip-address}

예. VM은 다른 서버에서 같은 IP 주소로 다시 시작됩니다. 두 서버는 같은 LAN 또는 VLAN에 있어야 하며, VM이 사용하는 가상 스위치의 이름이 두 서버에서 같아야 합니다.

### VM 체커는 무엇을 모니터링합니까? {#hyperv-heartbeat-checker}

VM에서 실행되는 통합 서비스인 Hyper-V Heartbeat Service를 사용합니다. VM이 하트비트에 응답하지 않으면 SafeKit은 VM을 다시 시작합니다. 유지 관리 시에는 VM을 중지하거나 검사점을 복원하기 전에 체커를 일시 중단하십시오.

### 어떤 게스트 운영 체제가 지원됩니까? {#hyperv-guest-os}

SafeKit은 게스트 운영 체제에 의존하지 않습니다. VM 파일을 복제하고 Hyper-V로 VM을 시작하므로 Windows VM과 Linux VM이 같은 방식으로 보호됩니다. VM 체커는 Hyper-V Heartbeat Service를 사용하므로 VM에서 Hyper-V 통합 서비스를 활성화된 상태로 유지하십시오. 이 서비스는 Windows와 최신 Linux 커널에 기본 제공됩니다.

### VM 내부의 애플리케이션을 보호할 수 있습니까? {#hyperv-application-protection}

예. [VM에서 실행되는 애플리케이션 보호](#hyperv-applications-in-the-vm)를 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: Hyper-V (hyperv.safe)](/ko/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [KVM 고가용성](/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM 수준 고가용성과 애플리케이션 수준 고가용성: 무엇을 선택해야 합니까?](/ko/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server 고가용성](/ko/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle 고가용성](/ko/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 고가용성](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

Microsoft, Windows Server 및 Hyper-V는 Microsoft 그룹의 상표입니다.

{{%  insert-safekit-4-buttons-ko  %}}