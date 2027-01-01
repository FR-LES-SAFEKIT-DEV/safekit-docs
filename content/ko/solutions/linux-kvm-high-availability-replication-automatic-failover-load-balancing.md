---
title: "공유 스토리지 없는 Linux KVM 장애 조치 클러스터"
canonical: "https://safekit.eviden.com/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "SafeKit을 사용한 KVM 고가용성: SAN, Ceph 또는 DRBD 없이 서버 2대에서 Linux KVM 가상 머신의 동기 복제와 자동 페일오버를 제공합니다."
category: "solutions"
lang: "ko"
topics: "KVM 배포에서 SafeKit이 보호하는 대상, kvm.safe 모듈의 작동 방식, KVM 페일오버 중에 일어나는 일, KVM의 기본 고가용성과 SafeKit, 시중 VM HA 솔루션 비교, SafeKit이 KVM에 적합하지 않은 경우, KVM 고가용성 FAQ, 관련 페이지"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# 공유 스토리지 없는 Linux KVM 장애 조치 클러스터 {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

SAN 없는 KVM 고가용성: SafeKit은 서버 2대 간에 Linux 가상 머신을 실시간 복제하고 장애 시 자동으로 재시작합니다.

</div>

![SafeKit 가상 머신 고가용성: 두 하이퍼바이저 호스트 간 가상 머신을 복제하고 장애 후 두 번째 호스트에서 재시작](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit KVM 고가용성 클러스터: 실시간 VM 복제 및 자동 페일오버](/images/ko/safekit-kvm-repli-720-720.svg "w:512")

## KVM 배포에서 SafeKit이 보호하는 대상 {#safekit-kvm-ha-cluster}

KVM과 libvirt는 두 Linux 서버에 모두 설치됩니다. SafeKit은 각 가상 머신(VM)의 폴더를 복제하며, 이 폴더에는 다음이 들어 있습니다.

  * VM의 **가상 디스크**(`.qcow2` 또는 raw 이미지 파일),
  * 선택적으로, VM의 libvirt **스냅샷 메타데이터**(`/var/lib/libvirt/qemu/snapshot/<VM>`).

VM 정의(libvirt XML 파일)는 복제되지 않습니다. 같은 XML 파일을 사용하여 `virsh define`으로 두 서버에 VM을 정의합니다. 한 서버에서 VM 구성을 변경하면 다른 서버에도 다시 적용합니다.

복제는 동기식이며 바이트 수준에서 이루어집니다. 가상 디스크에 대한 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 VM이 기록한 데이터는 손실되지 않습니다(RPO = 0).

VM은 자체 IP 주소를 유지합니다. 페일오버 후 VM은 다른 서버에서 같은 IP 주소로 다시 시작되므로 가상 IP 주소를 구성하지 않습니다. 두 서버는 같은 LAN 또는 VLAN에 있어야 합니다.

각 VM은 자체 SafeKit 모듈에서 실행됩니다(최대 32개 VM). 각 VM의 기본 서버를 선택하므로 두 서버 모두 VM을 실행할 수 있습니다(액티브/액티브).

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ 빠른 설치 가이드: KVM (kvm.safe) ></a>

## kvm.safe 모듈의 작동 방식 {#kvm-safe-module}

**kvm.safe** 모듈은 Linux의 KVM용으로 바로 사용할 수 있는 SafeKit 구성입니다. SafeKit 웹 콘솔에서 `VM_PATH`와 `VM_NAME` 두 값을 설정합니다.

| 설정 | kvm.safe의 값 |
|---|---|
| `VM_PATH` | 기본값은 `/var/lib/libvirt/images`이며, 복제 폴더의 루트입니다. |
| `VM_NAME` | 기본값은 `vm1`이며, VM의 libvirt 이름입니다. SafeKit은 `VM_PATH/VM_NAME` 폴더를 복제합니다. |
| 시작 | `start_prim`은 `virsh start`를 실행하고 VM이 `running` 상태가 되는지 확인합니다. 그렇지 않으면 SafeKit은 오류를 기록하고 모듈을 중지합니다. |
| 중지 | `stop_prim`은 `virsh shutdown`을 실행하여 게스트 운영 체제를 정상적으로 종료합니다. 강제 중지 시에는 `virsh destroy --graceful`을 실행합니다. |
| VM 체커 | 사용자 지정 체커(`vmcheck`)가 5초마다 `virsh domstate`로 VM 상태를 읽습니다. VM이 실행 중이 아니면 SafeKit은 같은 서버에서 VM을 다시 시작합니다. 24시간 동안 3번 다시 시작한 후에는 VM이 다른 서버로 페일오버됩니다. `stopstart` 작업을 사용하면 즉시 페일오버됩니다. |
| 부팅 시 시작 | 두 서버에서 VM의 libvirt 자동 시작을 비활성화합니다(`virsh autostart <VM> --disable`). VM은 SafeKit이 시작합니다. |
| 스냅샷 | VM의 libvirt 스냅샷을 복제하려면 모듈의 두 번째 복제 폴더(`/var/lib/libvirt/qemu/snapshot/VM_NAME`)를 활성화합니다. |

모듈을 구성하기 전에 각 VM을 자체 폴더에 넣습니다. 예를 들어 `vm1.qcow2`를 `/var/lib/libvirt/images/vm1/`로 옮기고 `virsh edit`로 디스크 경로를 변경합니다. 크래시 후 데이터 무결성을 위해 디스크 캐시를 `none`(`cache='none'`)으로 설정합니다.

`start_prim` 및 `stop_prim` 스크립트는 모든 KVM VM에 사용할 수 있는 범용 스크립트입니다. 스크립트를 작성할 필요가 없습니다. 특정한 순서가 필요하면 웹 콘솔에서 이 스크립트를 사용자 지정할 수 있습니다.

### VM에서 실행되는 애플리케이션 보호 {#kvm-applications-in-the-vm}

VM 수준 고가용성에서 SafeKit은 운영 체제, 애플리케이션 및 해당 데이터를 포함한 VM 전체를 다시 시작합니다. 애플리케이션에 대해 알 필요가 없습니다.

VM 체커는 VM이 중지되었거나 크래시된 것을 감지합니다. 실행 중인 VM 내부에서 장애가 발생한 애플리케이션은 감지하지 못합니다. 이를 감지하려면 다음을 추가합니다.

  * **TCP 체커:** VM의 IP 주소와 애플리케이션 포트에 TCP 체커를 추가합니다.
  * **사용자 지정 체커:** SQL 쿼리나 HTTP 요청 등으로 애플리케이션을 테스트하는 스크립트를 추가합니다.

체커가 장애를 감지하면 SafeKit은 같은 서버에서 VM을 다시 시작하거나 다른 서버로 페일오버합니다.

## KVM 페일오버 중에 일어나는 일 {#safekit-kvm-ha-how-it-works}

  1. **정상 작동:** VM은 기본 서버에서 실행됩니다. SafeKit은 VM 가상 디스크에 대한 모든 쓰기를 보조 서버에 실시간으로 복제합니다.
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). VM이 중지되거나 크래시되면 SafeKit은 먼저 같은 서버에서 VM을 다시 시작합니다.
  3. **페일오버:** 보조 서버가 최신 상태의 가상 디스크 복사본에서 `virsh start`로 VM을 시작합니다.
  4. **복구:** 게스트 운영 체제는 정전 후와 같이 부팅됩니다. VM의 파일 시스템과 데이터베이스는 일반적인 크래시 복구를 수행합니다. 모든 쓰기가 동기식으로 복제되었으므로 커밋된 데이터는 손실되지 않습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 VM은 계속 실행됩니다.

페일오버 시간은 감지 시간에 VM 부팅 시간을 더한 값입니다.

계획된 유지 관리를 위해 웹 콘솔에서 VM을 다른 서버로 이동할 수도 있습니다. SafeKit은 VM을 정상적으로 종료하고 다른 서버에서 시작합니다. 이는 라이브 마이그레이션이 아니며 VM이 다시 시작됩니다.

## KVM의 기본 고가용성과 SafeKit {#safekit-kvm-ha-comparison}

Linux에는 KVM용 고가용성 스택이 여러 가지 있습니다. 호스트가 많고 라이브 마이그레이션을 사용하는 대규모 클러스터에는 이 스택이 올바른 선택입니다. 공유 스토리지, 분산 스토리지, 쿼럼 장치 없이 서버 2대로 KVM 클러스터를 구성하려면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
Pacemaker + DRBD | 예 | 서버 2대 + 펜싱(STONITH), 대개 쿼럼 장치도 필요 | 구성할 구성 요소가 여러 개: Corosync, Pacemaker, DRBD, libvirt 리소스  
Proxmox VE HA + Ceph | 예 | 서버 3대 | 분산 스토리지(Ceph)  
Proxmox VE HA + ZFS 복제 | 예 | 서버 3대(또는 2대 + 외부 QDevice) | 1분 이상 간격의 비동기 복제: 마지막 복제 이후 기록된 데이터가 손실될 수 있음  
SafeKit | 예 | 서버 2대 | 동기식 파일 복제와 VM 페일오버를 하나의 제품으로 제공. 쿼럼 장치 불필요

{{%  insert-safekit-comparison-vm-ha-ko  %}}

## SafeKit이 KVM에 적합하지 않은 경우 {#safekit-ha-limitations}

  * **3대 이상의 호스트 또는 여러 호스트 간 라이브 마이그레이션이 필요한 경우:** Ceph를 사용하는 Proxmox VE처럼 공유 스토리지 또는 분산 스토리지를 사용하는 KVM 클러스터를 사용하십시오.
  * **애플리케이션이 VM 재시작을 허용할 수 없는 경우:** SafeKit 페일오버는 VM을 다시 시작합니다. 페일오버 시간을 줄이려면 애플리케이션 수준 모듈(예: [PostgreSQL](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/) 또는 [MySQL](/ko/solutions/mysql-high-availability-synchronous-replication-failover/) 모듈)로 애플리케이션 자체를 보호하십시오.
  * **가상 디스크가 파일이 아닌 경우:** SafeKit은 파일 폴더를 복제합니다. LVM 논리 볼륨, Ceph RBD 또는 iSCSI LUN에 저장된 VM 디스크는 먼저 이미지 파일로 변환해야 합니다.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **VM이 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다.

모든 제한 사항은 [KVM 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations)를 참조하십시오.

## KVM 고가용성 FAQ {#kvm-ha-faq}

### 공유 스토리지, Ceph 또는 DRBD가 필요합니까? {#kvm-no-shared-storage}

아니요. SafeKit은 두 서버의 로컬 디스크 간에 VM 파일을 복제합니다. 관리할 SAN, 분산 스토리지 또는 별도의 복제 계층이 없습니다.

### 두 서버에서 동시에 VM을 실행할 수 있습니까? {#kvm-active-active}

예. VM마다 kvm.safe 모듈을 하나씩 배포하고 기본 서버를 선택합니다. 예를 들어 VM 1은 서버 1에서, VM 2는 서버 2에서 실행됩니다. 각 VM은 다른 서버에 복제되며 독립적으로 페일오버됩니다.

### 페일오버 후에도 VM의 IP 주소가 유지됩니까? {#kvm-ip-address}

예. VM은 다른 서버에서 같은 IP 주소로 다시 시작됩니다. 두 서버는 같은 LAN 또는 VLAN에 있어야 합니다.

### 어떤 게스트 운영 체제가 지원됩니까? {#kvm-guest-os}

SafeKit은 게스트 운영 체제에 의존하지 않습니다. 가상 디스크를 복제하고 libvirt로 VM을 시작하므로 Linux VM과 Windows VM이 같은 방식으로 보호됩니다.

### VM 내부의 애플리케이션을 보호할 수 있습니까? {#kvm-application-protection}

예. [VM에서 실행되는 애플리케이션 보호](#kvm-applications-in-the-vm)를 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: KVM (kvm.safe)](/ko/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hyper-V 고가용성](/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [VM 수준 고가용성과 애플리케이션 수준 고가용성: 무엇을 선택해야 합니까?](/ko/best-practises/vm-ha-vs-application-ha/)
  * [SQL Server 고가용성](/ko/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Oracle 고가용성](/ko/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 고가용성](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

{{%  insert-safekit-4-buttons-ko  %}}