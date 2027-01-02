---
title: "Windows 고가용성 소프트웨어: 장애 조치 클러스터, SAN 불필요"
canonical: "https://safekit.eviden.com/ko/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "모든 애플리케이션을 위한 Windows 고가용성 소프트웨어: 동기 복제, 가상 IP 및 자동 페일오버를 갖춘 2노드 클러스터. SAN이나 AD가 필요 없습니다."
category: "solutions"
lang: "ko"
topics: "Windows에서 SafeKit이 보호하는 대상, Windows에서 mirror.safe 모듈의 작동 방식, Windows용 SafeKit mirror 클러스터는 어떻게 작동합니까?, Windows의 기본 고가용성과 SafeKit, SafeKit이 Windows에 적합하지 않은 경우, Windows 고가용성 FAQ, 관련 페이지"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "SafeKit을 이용한 Windows 고가용성: 데스크톱 애플리케이션을 실행하는 두 서버가 실시간 복제하며 사용자는 가상 IP로 연결"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Windows 고가용성 소프트웨어: 장애 조치 클러스터, SAN 불필요 {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit은 Windows용 고가용성 소프트웨어입니다. 두 서버로 구성된 mirror 클러스터로 모든 애플리케이션을 보호합니다. 동기 복제, 가상 IP 주소 및 자동 페일오버를 제공하며 공유 스토리지가 필요하지 않습니다.

서버나 애플리케이션에 장애가 발생하면 SafeKit은 가상 IP 주소를 이전하고 다른 서버에서 최신 데이터로 애플리케이션을 다시 시작합니다.

</div>

![SafeKit을 이용한 Windows 고가용성: 데스크톱 애플리케이션을 실행하는 두 서버가 실시간 복제하며 사용자는 가상 IP로 연결](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![Windows용 SafeKit mirror 클러스터: 가상 IP, 자동 페일오버, 자동 페일백 및 실시간 복제](/images/ko/safekit-windows-app-1024.svg "w:512")

## Windows에서 SafeKit이 보호하는 대상 {#what-safekit-protects-windows}

애플리케이션은 두 서버에 동일한 방식으로 설치됩니다. SafeKit은 애플리케이션 소프트웨어나 운영 체제를 복제하지 않습니다. 애플리케이션이 실행되는 동안 변경되는 폴더만 복제합니다. 예를 들어 `C:\ProgramData\<app>` 또는 `D:\<app>\data`이며, 시스템 디스크에 있는 폴더도 가능합니다.

  * 데이터베이스를 포함한 애플리케이션의 **데이터**,
  * 애플리케이션의 **구성 파일**,
  * 애플리케이션의 **로그** 또는 페일오버 후에도 유지되어야 하는 기타 폴더.

복제는 동기식이며 파일 내부의 바이트 수준에서 이루어집니다. 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 페일오버 시 데이터가 손실되지 않습니다(RPO = 0). 폴더는 애플리케이션이 예상하는 위치에 그대로 유지되며, 공유 디스크로 옮길 필요가 없습니다.

클라이언트는 **가상 IP 주소**를 통해 애플리케이션에 연결합니다. 페일오버 후에도 클라이언트는 같은 주소로 다시 연결하며, 클라이언트 측에서는 아무것도 변경할 필요가 없습니다.

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ 빠른 설치 가이드: Windows (mirror.safe) ></a>

## Windows에서 mirror.safe 모듈의 작동 방식 {#windows-mirror-safe-module}

**mirror.safe** 모듈은 모든 Windows 애플리케이션을 위한 SafeKit의 범용 모듈입니다. SafeKit과 함께 제공됩니다. SafeKit 웹 콘솔에서 사용자 지정하는 빈 모듈로, 미리 설정된 서비스나 복제 폴더가 없습니다. 스크립트를 작성할 필요 없이 애플리케이션의 값을 입력합니다.

| 설정 | 값 |
|---|---|
| SafeKit이 시작하는 서비스(SERVICES 매크로) | 기본적으로 비어 있습니다. 애플리케이션의 Windows 서비스 이름을 시작 순서대로 쉼표로 구분하여 입력합니다. |
| 부팅 시 시작 | SafeKit은 이 서비스들을 **수동**으로 설정합니다. 이 서비스들은 SafeKit만 기본 서버에서 시작합니다. |
| 가상 IP 주소 | 두 서버와 같은 서브넷에 있는 주소입니다. 클라이언트는 이 주소 또는 이 주소를 가리키는 DNS 이름을 사용합니다. 클라우드에서는 클라우드 로드 밸런서가 이 주소를 대신합니다. |
| 복제 폴더 | 기본적으로 비어 있습니다. 애플리케이션의 데이터, 구성 및 로그 폴더를 입력합니다. 시스템 디스크에 있는 폴더도 가능합니다. 이 폴더들은 두 서버에 모두 있어야 합니다. |
| 프로세스 체커 | 기본적으로 없습니다. 애플리케이션의 프로세스(예: `myapp.exe`)를 추가합니다. 모니터링되는 프로세스가 중지되면 SafeKit은 애플리케이션을 다시 시작합니다. |
| `start_prim.ps1` 및 `stop_prim.ps1` 스크립트 | 다른 애플리케이션 모듈과 같습니다. SERVICES 목록의 순서대로 서비스를 시작하고 역순으로 중지합니다. 서비스가 시작되지 않으면 SafeKit은 모듈을 중지하고 오류를 기록합니다. 웹 콘솔에서 편집할 수 있습니다. |

### 애플리케이션 전체 보호 {#windows-application-protection}

  * **여러 서비스:** 애플리케이션의 모든 서비스를 SERVICES 매크로에 나열합니다. 예를 들어 데이터베이스 서비스, 애플리케이션 서버, 웹 프런트엔드 순입니다. SafeKit은 이 순서대로 서비스를 시작하고 함께 페일오버합니다.
  * **Windows 서비스가 아닌 애플리케이션:** 시작 및 중지 명령을 `start_prim` 및 `stop_prim` 스크립트에 넣습니다.
  * **애플리케이션 체커:** 프로세스 체커와 함께 애플리케이션 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 HTTP 요청이나 SQL 쿼리 등으로 애플리케이션을 테스트하기 위해 직접 작성하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 서버에서 애플리케이션을 다시 시작하거나 다른 서버로 페일오버합니다.

## Windows용 SafeKit mirror 클러스터는 어떻게 작동합니까? {#safekit-mirror-cluster}

  1. **정상 작동:** 애플리케이션은 기본 서버에서 실행됩니다. SafeKit은 복제 폴더에 대한 모든 쓰기를 보조 서버에 실시간으로 동기식 복제합니다(RPO = 0).
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). 체커가 애플리케이션 장애를 감지하면 SafeKit은 먼저 같은 서버에서 애플리케이션을 다시 시작합니다.
  3. **페일오버:** 보조 서버가 가상 IP 주소를 인계받고 `start_prim`을 실행합니다. 이 스크립트가 애플리케이션 서비스를 시작합니다.
  4. **복구:** 애플리케이션은 정전 후와 같이 최신 데이터로 시작됩니다. 데이터베이스는 일반적인 크래시 복구를 수행합니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 애플리케이션은 계속 실행됩니다.

페일오버 시간은 감지 시간에 애플리케이션 시작 시간을 더한 값입니다.

복제, 하트비트 및 스플릿 브레인 방지에 대한 자세한 내용은 [mirror 클러스터 아키텍처](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)를 참조하십시오.

## Windows의 기본 고가용성과 SafeKit {#native-windows-high-availability-vs-safekit}

Windows에는 기본 고가용성 옵션이 있습니다. 3개 이상의 노드를 실행하거나 페일오버 클러스터용으로 설계된 애플리케이션을 보호하는 경우처럼 상황에 따라서는 이것이 올바른 선택입니다. 공유 스토리지와 Active Directory 없이 애플리케이션을 해당 파일과 함께 보호하는 단일 2노드 제품을 원한다면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
Windows Server Failover Clustering | 예 | 서버 2대 + 쿼럼 감시 | 공유 또는 복제 스토리지. Active Directory 또는 작업 그룹  
SafeKit | 예 | 서버 2대 | 전체 애플리케이션 페일오버: 애플리케이션 서비스 및 해당 데이터 폴더. 공유 스토리지 불필요, Active Directory 불필요  

Microsoft 및 Windows Server는 Microsoft 그룹의 상표입니다.

## SafeKit이 Windows에 적합하지 않은 경우 {#safekit-ha-limitations}

  * **3개 이상의 노드 또는 같은 애플리케이션의 스케일 아웃이 필요한 경우:** 클러스터 스택이나 애플리케이션의 기본 클러스터링을 사용하십시오. SafeKit mirror 모듈은 두 서버에서 실행됩니다.
  * **애플리케이션이 데이터를 보관하지 않는 경우:** 로드 밸런서 뒤에 여러 인스턴스를 두는 것으로 충분할 수 있습니다. SafeKit은 스테이트리스 애플리케이션을 위해 부하 분산 기능을 갖춘 [farm 클러스터](/ko/architectures/network-load-balancing-cluster/)도 제공합니다.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **데이터 볼륨이 매우 크거나 수백만 개의 파일이 있는 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다. 파일이 약 1,000,000개를 넘는 경우에도 더 오래 걸립니다.
  * **독립 모듈이 32개 넘게 필요한 경우:** SafeKit 클러스터는 최대 32개의 mirror 모듈을 실행합니다.

애플리케이션을 잘 모르는 경우 [hyperv.safe](/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/) 모듈을 사용하는 VM 수준 고가용성이 대안입니다. SafeKit은 가상 머신 전체를 복제하고 페일오버합니다. 가상 머신 전체가 다시 시작되므로 페일오버 시간이 더 깁니다.

모든 제한 사항은 [Windows 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations)를 참조하십시오.

## Windows 고가용성 FAQ {#windows-ha-faq}

### 애플리케이션을 변경해야 합니까? {#windows-application-changes}

아니요. 애플리케이션은 기존 폴더에 그대로 유지됩니다. 클라이언트는 서버 주소 대신 가상 IP 주소에 연결합니다.

### Active Directory나 도메인이 필요합니까? {#windows-active-directory}

아니요. SafeKit 클러스터는 Active Directory나 LDAP에 의존하지 않습니다. 두 서버는 작업 그룹에 있어도 됩니다.

### Windows 서비스가 아닌 애플리케이션을 보호할 수 있습니까? {#windows-non-service-application}

예. 웹 콘솔에서 모듈의 `start_prim.ps1` 및 `stop_prim.ps1` 스크립트에 시작 및 중지 명령을 넣습니다.

### 같은 두 서버에서 여러 애플리케이션을 보호할 수 있습니까? {#windows-several-applications}

예. 애플리케이션마다 mirror 모듈을 하나씩 만들고, 각 모듈에 고유한 가상 IP 주소와 폴더를 지정합니다. 각 모듈은 서로 다른 기본 서버에서 실행할 수 있으며, 이렇게 하면 [액티브/액티브 클러스터](/ko/architectures/active-active-cluster-real-time-replication/)가 됩니다.

### 클라우드에서도 작동합니까? {#windows-cloud}

예. AWS, Azure 또는 Google Cloud에서는 클라우드 로드 밸런서가 가상 IP 주소를 대신합니다. [mirror 클러스터를 사용한 클라우드 고가용성](/ko/solutions/cloud-high-availability-cluster-synchronous-replication-failover/)을 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: Windows (mirror.safe)](/ko/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Linux 고가용성](/ko/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Windows 부하 분산 및 페일오버](/ko/solutions/windows-load-balancing-failover/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [2노드 클러스터의 하트비트, 페일오버 및 쿼럼](/ko/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

{{%  insert-safekit-4-buttons-ko  %}}