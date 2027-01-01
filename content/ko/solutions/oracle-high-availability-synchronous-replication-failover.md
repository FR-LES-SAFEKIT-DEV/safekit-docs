---
title: "데이터 손실 없는 Oracle 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "SafeKit을 통한 Oracle 고가용성: 2노드 동기 복제와 자동 페일오버를 제공하며, SE2를 포함한 모든 에디션을 지원하고 RAC, Data Guard, SAN이 필요 없습니다."
category: "solutions"
lang: "ko"
topics: "Oracle 배포에서 SafeKit이 보호하는 대상, oracle.safe 모듈의 작동 방식, Oracle 페일오버 중에 일어나는 일, Oracle의 기본 고가용성과 SafeKit, SafeKit이 Oracle에 적합하지 않은 경우, Oracle 고가용성 FAQ, 관련 페이지"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# 데이터 손실 없는 Oracle 고가용성 {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit은 동기 복제와 자동 장애 조치를 사용하는 두 서버의 mirror 클러스터로 Oracle 데이터베이스를 보호하며 공유 스토리지가 필요하지 않습니다.

서버에 장애가 발생하면 SafeKit은 가상 IP 주소를 이전하고 다른 서버에서 Oracle 서비스를 다시 시작합니다. 이 솔루션은 Windows 및 Linux에서 작동합니다.

</div>

![SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Oracle용 SafeKit mirror 클러스터: 가상 IP, 자동 페일오버, 자동 페일백 및 실시간 복제](/images/ko/safekit-oracle-1024.svg "w:512")

## Oracle 배포에서 SafeKit이 보호하는 대상 {#what-safekit-protects-oracle}

Oracle은 두 서버에 동일한 방식으로 설치됩니다. SafeKit은 Oracle 소프트웨어를 복제하지 않습니다. 데이터베이스가 실행되는 동안 변경되는 폴더만 복제합니다.

  * 데이터베이스의 **데이터 파일**,
  * **제어 파일**,
  * **온라인 리두 로그**, 그리고 ARCHIVELOG 모드를 사용하는 경우 아카이브된 리두 로그.

복제는 동기식이며 바이트 수준에서 이루어집니다. 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 커밋된 트랜잭션은 절대 손실되지 않습니다(RPO = 0).

클라이언트는 **가상 IP 주소**를 통해 Oracle에 연결합니다. 페일오버 후에도 클라이언트는 같은 주소로 다시 연결하며, 클라이언트 측에서는 아무것도 변경할 필요가 없습니다.

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ 빠른 설치 가이드: Oracle (oracle.safe) ></a>

## oracle.safe 모듈의 작동 방식 {#oracle-safe-module}

**oracle.safe** 모듈은 Oracle용으로 바로 사용할 수 있는 SafeKit 구성입니다. Windows용과 Linux용이 있습니다. SafeKit 웹 콘솔에서 몇 가지 값을 설정합니다.

| 설정 | Windows | Linux |
|---|---|---|
| SafeKit이 시작하는 Oracle 서비스(SERVICES 매크로) | 기본값은 `OracleService`입니다. 인스턴스 서비스의 이름을 입력합니다(예: `OracleServiceORCL`). 목록에 리스너 서비스를 추가할 수 있습니다. | 기본값은 `oracle`입니다. Oracle systemd 서비스의 이름을 입력합니다. 일반적으로 `dbora`이며, 이 서비스는 `dbstart`와 `dbshut`으로 리스너와 데이터베이스를 시작합니다. 이 서비스가 없으면 모듈을 구성하기 전에 만드십시오. |
| 부팅 시 시작 | SafeKit은 이 서비스들을 **수동**으로 설정합니다. | SafeKit은 이 서비스들의 부팅 시 시작을 **비활성화**합니다. |
| 프로세스 체커 | `oracle.exe`를 모니터링합니다. 하나의 인스턴스만 모니터링하려면 해당 SID를 체커에 추가합니다. | Oracle 백그라운드 프로세스(`ora_*`)를 모니터링합니다. 하나의 인스턴스만 모니터링하려면 해당 SID를 체커에 추가합니다. |
| 리스너 체커 | 선택 사항(`tnslsnr.exe`)이며 기본적으로 비활성화되어 있습니다. | 선택 사항(`tnslsnr`)이며 기본적으로 비활성화되어 있습니다. |
| 가상 IP 주소 | Oracle Net (SQL\*Net) 리스너가 사용합니다. `tnsnames.ora` 또는 연결 문자열이 이 주소를 가리키도록 설정합니다. | Windows와 같습니다. |
| 복제 폴더 | 기본적으로 비어 있습니다. 데이터 파일, 제어 파일 및 리두 로그의 폴더를 입력합니다. | Windows와 같습니다. |

Oracle과 함께 다른 서비스(예: 리스너)를 다시 시작하려면 해당 서비스를 SERVICES 목록에 추가합니다.

모듈의 `start_prim` 및 `stop_prim` 스크립트는 범용입니다. SERVICES 목록의 순서대로 서비스를 시작하고 역순으로 중지합니다. 서비스가 시작되지 않으면 SafeKit은 모듈을 중지하고 오류를 기록합니다. 스크립트를 작성할 필요가 없습니다. 특정한 시작 또는 종료 순서가 필요하면 웹 콘솔에서 `start_prim` 및 `stop_prim`을 사용자 지정할 수 있습니다.

### Oracle 기반 애플리케이션 보호 {#oracle-based-application}

애플리케이션이 Oracle을 사용하는 경우 SafeKit은 데이터베이스뿐만 아니라 애플리케이션 전체를 보호할 수 있습니다.

  * **애플리케이션 서비스:** 애플리케이션의 서비스를 SERVICES 목록에서 Oracle 서비스 뒤에 추가합니다. SafeKit은 이 서비스들을 Oracle 다음에 시작하고 Oracle보다 먼저 중지하며, 데이터베이스와 함께 페일오버합니다.
  * **애플리케이션 폴더:** Oracle 데이터베이스 폴더와 함께 애플리케이션의 폴더(파일, 구성, 문서)를 복제 폴더에 추가합니다. SafeKit은 데이터베이스와 마찬가지로 이 폴더들을 동기식으로 복제합니다.
  * **애플리케이션 체커:** 모듈의 `oracle.exe`(Windows) 또는 `ora_*`(Linux) 체커처럼 애플리케이션의 각 프로세스에 프로세스 체커를 추가합니다. 더 깊이 테스트하려면 애플리케이션 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 SQL 쿼리나 HTTP 요청 등으로 애플리케이션을 테스트하기 위해 직접 작성하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 서버에서 애플리케이션을 다시 시작하거나 다른 서버로 페일오버합니다.

이것이 Oracle 기본 솔루션과의 실질적인 차이점입니다. Data Guard와 RAC는 데이터베이스만 보호합니다. 애플리케이션 서버와 그 서비스 및 파일에는 별도의 고가용성 솔루션이 필요합니다.

## Oracle 페일오버 중에 일어나는 일 {#oracle-failover-sequence}

  1. **정상 작동:** Oracle은 기본 서버에서 실행됩니다. SafeKit은 데이터 파일, 제어 파일 및 리두 로그에 대한 모든 쓰기를 보조 서버에 실시간으로 복제합니다.
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). Oracle 프로세스에 장애가 발생하면 SafeKit은 먼저 같은 서버에서 Oracle을 다시 시작합니다.
  3. **페일오버:** 보조 서버가 가상 IP 주소를 인계받고 Oracle 서비스를 시작합니다.
  4. **복구:** Oracle은 데이터베이스를 열고 리두 로그를 사용해 일반적인 크래시 복구를 수행합니다. 리두 로그가 동기식으로 복제되었으므로 커밋된 모든 트랜잭션이 남아 있습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 Oracle은 계속 실행됩니다.

페일오버 시간은 감지 시간에 Oracle 시작 및 크래시 복구 시간을 더한 값입니다.

복제, 하트비트 및 스플릿 브레인 방지에 대한 자세한 내용은 [mirror 클러스터 아키텍처](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)를 참조하십시오.

## Oracle의 기본 고가용성과 SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle에는 기본 고가용성 옵션이 있습니다. 읽기 가능한 복제본, 3개 이상의 노드 또는 매우 짧은 데이터베이스 페일오버가 필요한 경우처럼 상황에 따라서는 이것이 올바른 선택입니다. 데이터베이스나 애플리케이션을 해당 파일과 함께 보호하는 단일 2노드 솔루션을 에디션에 관계없이 공유 스토리지 없이 원한다면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
Oracle Data Guard | 예, 옵저버 사용(Fast-Start Failover) | 서버 2대 + 옵저버 | Enterprise Edition  
Oracle Real Application Clusters (RAC) | 예 | 서버 2대 + 공유 스토리지 | 공유 스토리지. Enterprise Edition 옵션  
Oracle Standard Edition High Availability | 예 | 서버 2대 + 공유 스토리지 | 공유 스토리지(Oracle ASM). Standard Edition 2  
SafeKit | 예 | 서버 2대 | 전체 애플리케이션 페일오버: 데이터베이스, 기타 애플리케이션 서비스 및 해당 데이터 폴더. 모든 에디션  

## SafeKit이 Oracle에 적합하지 않은 경우 {#oracle-safekit-limits}

  * **보고서 또는 백업용으로 읽기 가능한 대기 데이터베이스가 필요한 경우:** Oracle Active Data Guard를 사용하십시오. SafeKit에서 보조 서버는 Oracle이 열지 않는 대기 복사본입니다.
  * **3개 이상의 노드 또는 데이터베이스 부하 분산이 필요한 경우:** Oracle RAC를 사용하십시오.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 Data Guard와 같은 비동기 복제를 사용하십시오.
  * **데이터베이스가 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다.
  * **데이터베이스가 Oracle ASM에 저장된 경우:** SafeKit은 Oracle ASM을 지원하지 않습니다. SafeKit은 파일 폴더를 복제하므로 데이터베이스는 파일 시스템에 저장되어 있어야 합니다.

보조 서버에 대한 Oracle 라이선스 조건을 확인하십시오. 대안으로 [hyperv.safe](/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/) 또는 [kvm.safe](/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) 모듈을 사용하는 VM 수준 고가용성이 있습니다. 이 경우 Oracle은 가상 머신 하나에 한 번만 설치되며, SafeKit은 가상 머신 전체를 복제하고 페일오버합니다. 가상 머신 전체가 다시 시작되므로 페일오버 시간이 더 깁니다.

모든 제한 사항은 [Oracle 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations)를 참조하십시오.

## Oracle 고가용성 FAQ {#oracle-ha-faq}

### SafeKit은 Oracle Standard Edition 2에서 작동합니까? {#oracle-se2}

예. SafeKit은 데이터베이스 파일을 복제하므로 모든 Oracle 에디션에서 작동합니다. Data Guard에 필요한 Enterprise Edition은 필요하지 않습니다.

### 같은 서버에서 여러 Oracle 인스턴스를 보호할 수 있습니까? {#oracle-several-instances}

예. SERVICES 매크로에 각 인스턴스의 서비스를 나열하고, 각 SID에 대한 체커를 추가하고, 각 데이터베이스의 폴더를 복제 폴더에 추가합니다.

### 애플리케이션을 변경해야 합니까? {#oracle-application-changes}

아니요. 애플리케이션은 서버 주소 대신 가상 IP 주소에 연결합니다. 데이터베이스는 기존 폴더에 그대로 유지됩니다.

### SafeKit은 Oracle을 사용하는 애플리케이션도 보호할 수 있습니까? {#oracle-application-protection}

예. [Oracle 기반 애플리케이션 보호](#oracle-based-application)를 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: Oracle (oracle.safe)](/ko/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 고가용성](/ko/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 고가용성](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 고가용성](/ko/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

Oracle 및 MySQL은 Oracle 및/또는 그 계열사의 등록 상표입니다.

{{%  insert-safekit-4-buttons-ko  %}}