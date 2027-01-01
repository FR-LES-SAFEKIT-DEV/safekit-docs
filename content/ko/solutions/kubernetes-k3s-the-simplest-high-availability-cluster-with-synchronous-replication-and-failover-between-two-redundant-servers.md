---
title: "단 2개 노드로 구현하는 Kubernetes K3s 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "SafeKit을 사용한 2노드 K3s 고가용성: MariaDB 데이터 저장소와 NFS 볼륨 복제, 가상 IP, 자동 페일오버를 etcd 쿼럼이나 Longhorn 없이 제공합니다."
category: "solutions"
lang: "ko"
topics: "간단한 K3s 고가용성: MetalLB와 Longhorn 대신 SafeKit을 선택하는 이유, Kubernetes K3s에서 SafeKit mirror 클러스터는 어떻게 작동합니까?, k3s.safe 모듈의 작동 방식, 비교: SafeKit과 표준 K3s 스택(MetalLB 및 Longhorn), SafeKit이 K3s에 적합하지 않은 경우, FAQ: SafeKit은 Kubernetes K3s 고가용성 클러스터를 어떻게 구현합니까?, 관련 페이지"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 단 2개 노드로 구현하는 Kubernetes K3s 고가용성 {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

SafeKit을 사용한 2노드 Kubernetes K3s 고가용성: 외부 스토리지나 etcd 쿼럼 없이 동기식 복제와 자동 페일오버를 제공합니다.

</div>

![SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![2노드 K3s 고가용성을 위한 SafeKit 아키텍처: 가상 IP, 실시간 복제, 자동 페일오버](/images/ko/safekit-mirror-k3s-1024.svg "w:512")

**2노드 K3s 클러스터를 위한 비공유(shared-nothing) 고가용성(HA)**

## 간단한 K3s 고가용성: MetalLB와 Longhorn 대신 SafeKit을 선택하는 이유 {#safekit-k3s-ha-introduction}

K3s 고가용성에 흔히 사용되는 오픈 소스 애드온(가상 IP용 MetalLB 또는 kube-vip, 복제 스토리지용 Longhorn)은 대규모 데이터 센터에서는 잘 작동하지만 2노드 온프레미스 사이트에는 복잡합니다. **SafeKit**은 이러한 별도의 네트워크 및 스토리지 도구를 하나의 고가용성 엔진으로 대체합니다.

### 2노드 K3s 고가용성(HA)에 SafeKit을 사용하는 이유 {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **진정한 2노드 고가용성:** SafeKit은 **2개 노드**만으로 완전한 이중화를 제공합니다. _etcd_ 쿼럼을 위한 세 번째 노드가 필요하지 않습니다.
  * **데이터 손실 없음(RPO=0):** **바이트 수준 동기식 복제**가 무거운 블록 스토리지를 대체하며, 로컬 SSD의 성능을 그대로 활용합니다.
  * **파일 수준 복제:** 복제는 애플리케이션에 투명합니다. SafeKit은 데이터베이스와 관련된 모든 폴더 및 데이터를 보호합니다. 기존 폴더를 설치된 위치 그대로 복제할 수 있으며, **시스템 디스크**에 있어도 됩니다.
  * **내장 가상 IP(VIP):** SafeKit은 클러스터 IP 주소를 커널 수준에서 관리합니다. **MetalLB**를 구성할 필요가 없습니다.
  * **자동 페일오버 및 페일백:** 노드에 장애가 발생하면 다른 노드가 즉시 작업을 넘겨받습니다. 장애 노드가 복구되면 SafeKit이 수동 작업 없이 **데이터를 자동으로 재동기화**합니다.
  * **매우 낮은 오버헤드:** SafeKit에는 스토리지 Pod(CSI/Longhorn)나 네트워크 Pod(CNI/MetalLB)가 필요하지 않습니다. 더 많은 RAM과 CPU를 애플리케이션에 사용할 수 있습니다.
  * **IT 제너럴리스트를 위한 솔루션:** **간단한 웹 콘솔**과 자동 배포 스크립트가 네트워크 및 스토리지를 위한 복잡한 **인프라 YAML**을 대체합니다. 애플리케이션에만 집중할 수 있습니다.


<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Kubernetes HA 클러스터 빠른 설치 가이드 ></a>

## Kubernetes K3s에서 SafeKit mirror 클러스터는 어떻게 작동합니까? {#safekit-mirror-cluster}

### SafeKit은 K3s 고가용성을 어떻게 제공합니까? {#safekit-k3s-architecture-table}

**SafeKit을 사용한 2노드 K3s 클러스터의 아키텍처와 이중화**

2노드 K3s 클러스터 | SafeKit PRIM(기본 노드) | SafeKit SECOND(보조 노드)  
---|---|---  
워크로드 | K3s 마스터 및 에이전트 서비스가 활성 상태입니다. 클러스터를 관리하고 Pod를 실행합니다. | K3s 마스터 및 에이전트 서비스도 활성 상태입니다. 부하를 분담하고 고가용성을 제공합니다.  
NFS 스토리지 및 PV |  • 가상 IP와 NFS 포트 호스팅<br>• 활성 NFS 내보내기 관리<br>• K3s 영구 볼륨(PV) 저장  | 동기식 미러링: SafeKit이 모든 영구 볼륨을 실시간으로 복제하므로 데이터 손실이 없습니다.  
구성 데이터베이스 |  • 가상 IP와 MariaDB 포트 호스팅<br>• 활성 K3s 구성 데이터베이스 관리  | 데이터베이스 복제: MariaDB 데이터베이스가 동기식으로 미러링되므로 페일오버 시에도 클러스터 상태가 유지됩니다.  
  
**자동 페일오버:** 기본 노드에 장애가 발생하면 SafeKit이 가상 IP와 스토리지 서비스를 보조 노드로 자동으로 이동합니다. K3s 클러스터는 계속 실행됩니다.

### 1단계. mirror 클러스터의 바이트 수준 파일 복제 {#step-1-byte-level-file-replication-in-a-mirror-cluster}

이 단계는 **서버 1**(PRIM)과 **서버 2**(SECOND) 사이의 고가용성 아키텍처를 보여 줍니다. [아키텍처 표](#safekit-k3s-architecture-table)에 나와 있듯이 두 서버 모두 K3s 마스터 및 에이전트 구성 요소를 실행합니다.


![Kubernetes K3s mirror 클러스터의 바이트 수준 파일 복제](/images/en/safekit-prim-second-300.png "w:300")


**가상 IP(VIP)**, **NFS 영구 스토리지**, **MariaDB**는 서버 1(PRIM)에서만 활성 상태입니다. 두 노드의 K3s 마스터는 가상 IP와 MariaDB 포트를 통해 클러스터 상태를 읽습니다. SafeKit은 MariaDB와 NFS 영구 파일의 [동기식 복제](</ko/best-practises/synchronous-replication-vs-asynchronous-replication/>)를 제공하므로, 장애가 발생해도 **데이터가 손실되지 않습니다(RPO=0)**.

K3s 마스터는 K3s 에이전트와 직접 통신하여 워크로드를 두 개(또는 그 이상)의 노드에 분산합니다. 외부 클라이언트는 PRIM 노드에 있는 [클러스터의 가상 IP 주소](</ko/best-practises/how-a-virtual-ip-address-works/>)에 연결합니다. K3s 마스터는 표준 Kubernetes 메커니즘을 사용하여 트래픽을 여러 노드의 Pod로 보냅니다. Pod도 가상 IP와 NFS 포트를 통해 PRIM 서버에 있는 **영구 볼륨**(PV)에 액세스합니다.

### 2단계. 자동 페일오버와 서비스 연속성 {#step-2-automatic-failover-and-service-continuity}

**서버 1**(PRIM)에 장애가 발생하면 **서버 2**(SECOND)가 클러스터를 자동으로 넘겨받습니다.


![Kubernetes K3s mirror 클러스터의 페일오버](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit은 장애를 감지하고 클러스터의 **가상 IP 주소**를 즉시 서버 2로 이동합니다. 그런 다음 로컬 **MariaDB** 및 **NFS 서비스**를 시작합니다. 1단계의 동기식 복제 덕분에 모든 MariaDB 데이터베이스와 NFS 영구 볼륨(PV) 파일은 서버 2에서 이미 최신 상태이므로 데이터가 손실되지 않습니다.

클러스터 상태가 유지되므로 서버 2의 **K3s 마스터**는 계속 실행됩니다. 서버 1의 에이전트가 손실된 것을 감지하고, 영향을 받은 Pod를 남은 K3s 에이전트에 자동으로 다시 스케줄링합니다. 전체 페일오버 시간(RTO)은 장애 감지 시간(기본값 30초)에 보조 노드에서 K3s가 시작되는 시간을 더한 값입니다.

서버 1이 중지된 동안 MariaDB와 NFS는 서버 2에서 계속 실행되며, 변경 내용은 로컬에만 기록됩니다.

### 3단계. 페일백과 자동 재통합 {#step-3-failback-and-automatic-reintegration}

**페일백**은 문제를 해결한 후 서버 1이 다시 시작될 때 이루어집니다. SafeKit은 MariaDB와 NFS 파일을 자동으로 재동기화하며, 중단 기간 동안 서버 2에서 변경된 데이터만 복사합니다. 재통합 중에도 **서비스는 중단되지 않습니다**. K3s 마스터와 에이전트는 서버 2에서 계속 실행됩니다.


![K3s mirror 클러스터의 자동 재동기화와 페일백](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit은 서버가 중지된 방식에 따라 복구 시간을 조정합니다.

  * **정상 종료:** 서버 1에서 SafeKit이 정상적으로 중지된 경우, **변경 추적 비트맵**을 사용하여 파일 내부의 변경된 영역만 재동기화합니다. 재통합이 매우 빠릅니다.
  * **시스템 충돌(예: 정전):** 서버 1이 비정상적으로 중지된 경우, 안전을 위해 비트맵을 사용하지 않습니다. SafeKit은 마지막 동기화 시점 이후 수정된 모든 파일을 재동기화하여 **완전한 데이터 무결성**을 보장합니다.


### 4단계. 고가용성과 부하 분산 복원 {#step-4-restoring-high-availability-and-load-distribution}

재통합 후 클러스터는 1단계와 같이 다시 **완전한 미러 모드**가 됩니다. 고가용성이 복원됩니다. **MariaDB**와 **NFS**는 서버 2에서 계속 활성 상태이며, SafeKit은 모든 파일 변경 내용을 서버 1로 실시간 복제합니다.


![Kubernetes K3s mirror 클러스터의 정상 운영 복귀](/images/en/safekit-second-prim-300.png "w:300")


**K3s 마스터**와 **K3s 에이전트**는 서버 1에서 자동으로 다시 시작됩니다. Kubernetes 스케줄러는 서버 1을 다시 정상 노드로 인식하고, Pod를 다시 옮겨 두 서버에 부하를 분산할 수 있습니다.

MariaDB와 NFS를 다시 서버 1(원래 PRIM 역할)에서 실행하려면, 관리자가 적절한 시점에 웹 콘솔에서 **전환**을 수동으로 시작할 수 있습니다. 구성에서 자동화할 수도 있습니다.

## k3s.safe 모듈의 작동 방식 {#k3s-safe-module}

**k3s.safe** 모듈은 Linux 기반 2노드 K3s 클러스터를 위해 바로 사용할 수 있는 SafeKit 구성입니다. 모듈과 함께 제공되는 `k3sconfig.sh` 스크립트는 Ubuntu 24.04 노드 2개에 MariaDB, NFS 서버, SafeKit, K3s를 설치하고 모듈을 구성합니다.

| 설정 | k3s.safe의 값 |
|---|---|
| `VIRTUALIP` | 클러스터의 가상 IP 주소입니다. MariaDB와 NFS 서버가 이 주소에서 수신 대기하며, 클라이언트는 이 주소를 통해 K3s 서비스에 액세스합니다. |
| K3s 데이터 저장소 | K3s는 클러스터 상태를 etcd 대신 **MariaDB**(외부 데이터 저장소)에 저장합니다. SafeKit은 `/var/lib/mysql`을 복제하고 `mariadbd` 프로세스를 모니터링합니다(`MYSQLPROC` 매크로). |
| `STORAGEDIR` | 기본값은 `/var/SKreplicated-storage`입니다. XFS 파일 시스템으로 포맷된 `replicatedVolume` 파일 하나가 들어 있습니다. SafeKit은 이 폴더를 복제합니다. |
| `NFSPROVDIR` | 기본값은 `/var/SKexported-storage`입니다. 기본 노드는 복제된 볼륨 파일을 이 폴더에 마운트하고 NFS로 내보냅니다. |
| 영구 볼륨 | `nfs-subdir-external-provisioner` Helm 차트가 `nfs-client` 스토리지 클래스를 사용하여 이 NFS 공유에 Pod의 영구 볼륨(PV)을 생성합니다. |

모듈의 스크립트가 수행하는 작업은 다음과 같습니다.

  * **기본 노드(`start_prim`):** 가상 IP에서 MariaDB를 시작하고, 복제된 볼륨을 마운트하고, NFS 서버를 시작하여 공유를 내보낸 다음, K3s를 시작하고 노드를 스케줄링 가능 상태로 만듭니다(`kubectl uncordon`).
  * **보조 노드(`start_second`):** K3s를 시작하고 노드를 스케줄링 가능 상태로 만듭니다. 두 노드 모두 Pod를 실행합니다.
  * **중지 시(`stop_prim`):** 노드를 드레인하고(`kubectl drain`), K3s를 중지하고, NFS 서버를 중지하고 볼륨을 마운트 해제한 다음, MariaDB를 중지합니다.

배포에 다른 작업이 필요하면 웹 콘솔에서 스크립트를 편집할 수 있습니다.

### K3s에서 실행되는 애플리케이션 보호 {#k3s-application-checkers}

애플리케이션은 일반적인 Kubernetes 도구(Helm, YAML)로 배포합니다. 애플리케이션의 영구 볼륨에는 `nfs-client` 스토리지 클래스를 사용하십시오. 그러면 해당 데이터가 SafeKit으로 복제됩니다. K3s 서비스 로드 밸런서(Klipper)가 가상 IP 주소에서 수신 대기하므로, 페일오버 후에도 사용자는 `http://<virtual-ip>:<port>`에서 애플리케이션에 액세스할 수 있습니다.

  * **Kubernetes 프로브:** K3s는 liveness 프로브를 사용하여 장애가 발생한 Pod를 어느 노드에서든 다시 시작합니다.
  * **SafeKit 체커:** 가상 IP 주소와 중요 서비스의 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 HTTP 요청 등으로 애플리케이션을 테스트하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 노드에서 모듈을 다시 시작하거나 다른 노드로 페일오버합니다.

## 비교: SafeKit과 표준 K3s 스택(MetalLB 및 Longhorn) {#safekit-k3s-ha-comparison}

**비교: SafeKit과 표준 오픈 소스 스택(MetalLB + Longhorn)**

기능 | SafeKit(k3s.safe) | MetalLB + Longhorn(표준 Kubernetes)  
---|---|---  
아키텍처 | 올인원: 네트워크, 복제, 페일오버를 하나의 패키지로 제공합니다. | 직접 구축하는 스택: 여러 개의 개별 패키지(CNI, CSI, 로드 밸런서)가 필요합니다.  
하드웨어 | 진정한 2노드 HA: 세 번째 감시 노드 없이 완전한 이중화를 제공합니다. | 내장 etcd를 사용하는 서버 노드 3개, 또는 자체적으로 고가용성이어야 하는 외부 데이터 저장소를 사용하는 서버 노드 2개. Longhorn은 기본적으로 복제본 3개를 유지합니다.  
네트워크(VIP) | 네이티브: 가상 IP는 운영 체제가 관리하며 K3s에 투명합니다. | 복잡함: MetalLB를 L2 또는 BGP 구성으로 설치해야 하며, speaker Pod가 각 노드의 CPU와 RAM을 사용합니다.  
스토리지 | 바이트 수준 동기식 복제: 표준 시스템 디스크에서 기존 폴더를 실시간으로 복제하며, CPU 및 네트워크 오버헤드가 낮습니다. | 블록 수준: 스토리지 Pod를 사용하는 분산 블록 스토리지(Longhorn)로, 더 많은 리소스를 사용합니다.  
페일오버 | 독립적: SafeKit은 컨테이너 런타임 외부에서 실행됩니다. 운영 체제와 하드웨어를 직접 모니터링하므로 Kubernetes 컨트롤 플레인이나 컨테이너 엔진이 멈춰도 페일오버가 작동합니다. | Kubernetes의 노드 감지에 의존: 장애가 발생한 노드는 약 1분 후 NotReady가 되며, Longhorn 볼륨을 사용하는 Pod는 Longhorn의 "Pod Deletion Policy When Node is Down" 설정이나 수동 강제 삭제를 통해 약 5~7분 후 다른 노드에서 다시 시작됩니다.  
관리 | 간단함: 하나의 웹 콘솔로 관리하며 Kubernetes 전문가가 필요하지 않습니다. | 전문적: YAML, Helm, Kubernetes 컨트롤러에 대한 깊은 지식이 필요합니다.  
  
**요약하면**, 표준 스택(MetalLB + Longhorn)은 모듈식이며 Kubernetes 전문가에게 적합하지만, 네트워크와 스토리지의 페일오버는 Kubernetes의 노드 감지에 의존합니다. **SafeKit**은 Kubernetes 외부의 독립적인 계층으로 실행되며, 자체 하트비트로 장애 노드를 감지하고 가상 IP, MariaDB 및 NFS 스토리지를 다른 노드로 옮깁니다. 복구는 자동으로 이루어지고 데이터는 일관성을 유지하며, 3노드 쿼럼이나 복잡한 구성이 필요하지 않습니다.

SafeKit에도 제한이 있습니다. 클러스터는 2노드뿐이며, 영구 볼륨은 기본 노드가 NFS로 제공하므로 보조 노드의 Pod는 네트워크를 통해 액세스합니다.

Kubernetes는 The Linux Foundation의 등록 상표입니다.

## SafeKit이 K3s에 적합하지 않은 경우 {#safekit-ha-limitations}

  * **3개 이상의 노드나 대규모 클러스터가 필요한 경우:** 서버 노드 3개에서 내장 etcd를 사용하거나 고가용성 외부 데이터 저장소를 사용하는 K3s와 함께, Longhorn 같은 분산 스토리지를 사용하십시오.
  * **Pod에 매우 빠른 스토리지가 필요한 경우:** 영구 볼륨은 기본 노드가 NFS로 제공합니다. 보조 노드의 Pod는 네트워크를 통해 영구 볼륨에 액세스합니다. I/O 집약적인 데이터베이스에는 Kubernetes 외부에서 애플리케이션 수준 모듈(예: [PostgreSQL](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/) 또는 [MySQL](/ko/solutions/mysql-high-availability-synchronous-replication-failover/) 모듈)을 사용하는 것을 고려하십시오.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **볼륨이 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다. 영구 볼륨은 하나의 볼륨 파일에 들어 있으므로 Pod 안의 파일 수는 영향을 주지 않습니다.
  * **Linux 배포판이 Ubuntu 24.04가 아닌 경우:** `k3sconfig.sh`는 Ubuntu 24.04용으로 작성되었습니다. 다른 배포판에서는 스크립트의 패키지 이름과 경로를 조정하십시오.

모든 제한 사항은 [Kubernetes K3s 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations)를 참조하십시오.

## FAQ: SafeKit은 Kubernetes K3s 고가용성 클러스터를 어떻게 구현합니까? {#safekit-mirror-k3s-cluster}

### 2노드 Kubernetes K3s 클러스터에서 고가용성을 구현하려면 어떻게 해야 합니까? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

**SafeKit k3s.safe mirror 모듈**을 사용하십시오. 외부 NFS 스토리지, 외부 구성 데이터베이스, Kubernetes 전문 지식 없이 이중화된 환경을 배포할 수 있습니다.

### 엣지 및 IoT 컴퓨팅에 K3s를 사용하는 이유는 무엇입니까? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>)는 **IoT 및 엣지 컴퓨팅**에서 선호되는 Kubernetes 엔진입니다. 리소스가 제한된 환경을 위해 설계된 경량 인증 배포판입니다. 표준 Kubernetes보다 운영이 간단하면서도 완전한 호환성을 유지합니다.

### k3s.safe mirror 모듈의 주요 기능은 무엇입니까? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

k3s.safe 모듈은 K3s를 위한 완전한 HA 스택을 제공합니다.

  * **두 개의 활성 노드:** 2개의 K3s 마스터/에이전트가 동시에 실행되며 Pod를 호스팅합니다.
  * **데이터베이스 복제:** 노드 간에 MariaDB 구성 데이터베이스를 실시간으로 복제합니다.
  * **영구 스토리지:** 내장 NFS 동적 프로비저너(nfs-client)를 통해 영구 볼륨을 복제합니다.
  * **네트워크 연속성:** 가상 IP 주소를 통해 클라이언트가 투명하게 액세스할 수 있습니다.
  * **자동 복구:** 자동 페일오버 및 페일백.

### 쿼럼을 위해 세 번째 노드가 필요합니까? {#k3s-no-third-node}

아니요. K3s는 내장 etcd 대신 MariaDB를 데이터 저장소로 사용하므로 3노드 etcd 쿼럼이 필요하지 않습니다. SafeKit은 두 노드 간에 MariaDB를 복제하고, 스플릿 브레인 체커로 네트워크 격리를 처리합니다. 라우터처럼 네트워크에서 안정적인 요소에 ping을 보내는 스플릿 브레인 체커를 추가할 수 있습니다.

### 장애가 발생한 노드의 Pod는 어떻게 됩니까? {#k3s-pods-after-failover}

페일오버 후에는 데이터 저장소와 영구 볼륨이 이미 남은 노드에 있으므로, 이 노드의 K3s 서버는 계속 실행됩니다. K3s 서버는 장애가 발생한 노드의 Pod를 다시 스케줄링합니다. 이 노드가 기본 노드가 되면 모듈이 다른 노드를 클러스터에서 제거하므로, Kubernetes는 노드 타임아웃을 기다리지 않습니다.

### 애플리케이션은 어떤 스토리지 클래스를 사용해야 합니까? {#k3s-storage-class}

nfs-subdir-external-provisioner 차트가 생성하는 `nfs-client` 스토리지 클래스입니다. 다른 스토리지 클래스(예: K3s local-path 프로비저너)로 생성된 볼륨은 한 노드의 로컬 디스크에 있으며 복제되지 않습니다.

### Kubernetes 없이 더 간단한 솔루션이 있습니까? {#k3s-simpler-without-kubernetes}

예. Kubernetes API, Helm 차트, 자동 스케줄링이 필요하지 않다면 [Docker](/ko/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) 또는 [Podman](/ko/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)과 범용 mirror.safe 모듈로 컨테이너를 직접 실행하십시오. 컨테이너 또는 컨테이너 그룹마다 모듈을 하나씩 배포하며, 각 모듈에는 자체 가상 IP 주소와 복제 볼륨이 있습니다. 일부 컨테이너는 서버 1에서, 나머지는 서버 2에서 실행되므로 두 서버가 모두 활성 상태입니다(액티브/액티브). 각 모듈은 독립적으로 다른 서버로 페일오버합니다. 관리할 Kubernetes 컨트롤 플레인, 데이터 저장소, NFS 계층이 없습니다. 그 대신 각 컨테이너를 실행할 서버를 사용자가 선택하며, 자동 스케줄링이나 자동 확장은 없습니다.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: Kubernetes K3s (k3s.safe)](/ko/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Docker 고가용성](/ko/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Podman 고가용성](/ko/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM 고가용성](/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

{{%  insert-safekit-4-buttons-ko  %}}
