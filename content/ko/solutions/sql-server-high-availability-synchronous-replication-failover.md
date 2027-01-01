---
title: "데이터 손실 없는 SQL Server 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "SafeKit을 통한 SQL Server 고가용성: 2노드 동기 복제와 자동 페일오버를 제공하며, Express와 Standard를 포함한 모든 에디션을 지원하고 SAN이 필요 없습니다."
category: "solutions"
lang: "ko"
topics: "SQL Server 배포에서 SafeKit이 보호하는 대상, sqlserver.safe 모듈의 작동 방식, SQL Server 페일오버 중에 일어나는 일, SQL Server의 기본 고가용성과 SafeKit, SafeKit이 SQL Server에 적합하지 않은 경우, SQL Server 고가용성 FAQ, 관련 페이지"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# 데이터 손실 없는 SQL Server 고가용성 {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit은 동기 복제와 자동 장애 조치를 사용하는 두 서버의 mirror 클러스터로 Microsoft SQL Server 데이터베이스를 보호하며 공유 스토리지가 필요하지 않습니다.

서버에 장애가 발생하면 SafeKit은 가상 IP 주소를 이전하고 다른 서버에서 SQL Server 서비스를 다시 시작합니다. 이 솔루션은 모든 SQL Server 에디션에서 작동합니다.

</div>

![SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Microsoft SQL Server용 SafeKit mirror 클러스터: 가상 IP, 자동 페일오버, 자동 페일백 및 실시간 복제](/images/ko/safekit-sql-server-6-1024.svg "w:512")

## SQL Server 배포에서 SafeKit이 보호하는 대상 {#what-safekit-protects-sqlserver}

SQL Server는 두 서버에 동일한 방식으로 설치됩니다. SafeKit은 SQL Server 소프트웨어를 복제하지 않습니다. SQL Server가 실행되는 동안 변경되는 폴더만 복제합니다.

  * 데이터베이스의 **데이터 파일**(`.mdf`, `.ndf`),
  * **트랜잭션 로그 파일**(`.ldf`),
  * **시스템 데이터베이스**(`master`, `msdb`, `model`). 따라서 로그인, SQL Server 에이전트 작업 및 설정도 다른 서버에 존재합니다.

복제는 동기식이며 바이트 수준에서 이루어집니다. 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 커밋된 트랜잭션은 절대 손실되지 않습니다(RPO = 0).

클라이언트는 **가상 IP 주소**를 통해 SQL Server에 연결합니다. 페일오버 후에도 클라이언트는 같은 주소로 다시 연결하며, 클라이언트 측에서는 아무것도 변경할 필요가 없습니다.

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ 빠른 설치 가이드: SQL Server (sqlserver.safe) ></a>

## sqlserver.safe 모듈의 작동 방식 {#sqlserver-safe-module}

**sqlserver.safe** 모듈은 Windows의 Microsoft SQL Server용으로 바로 사용할 수 있는 SafeKit 구성입니다. SafeKit 웹 콘솔에서 몇 가지 값을 설정합니다.

| 설정 | sqlserver.safe의 값 |
|---|---|
| SafeKit이 시작하는 SQL Server 서비스(SERVICES 매크로) | 기본 인스턴스의 경우 기본값은 `MSSQLServer`입니다. 명명된 인스턴스의 경우 `MSSQL$<instance>`를 입력합니다. |
| 부팅 시 시작 | SafeKit은 이 서비스들을 **수동**으로 설정합니다. |
| 프로세스 체커 | `sqlservr.exe`를 모니터링합니다. 이 프로세스가 중지되면 SafeKit은 SQL Server를 다시 시작합니다. |
| 가상 IP 주소 | 클라이언트와 애플리케이션이 이 주소에 연결합니다(예: 기본 인스턴스의 경우 포트 1433). |
| 복제 폴더 | 기본적으로 SQL Server 2022 기본 인스턴스의 `DATA` 및 `Log` 폴더입니다(`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` 및 `...\MSSQL\Log`). 사용하는 버전, 인스턴스 및 데이터베이스 폴더에 맞게 변경합니다. |

SQL Server와 함께 다른 서비스를 다시 시작하려면(예: SQL Server 에이전트, 서비스 이름은 `SQLSERVERAGENT` 또는 명명된 인스턴스의 경우 `SQLAgent$<instance>`) 해당 서비스를 SERVICES 목록에 추가합니다.

모듈의 `start_prim` 및 `stop_prim` 스크립트는 범용입니다. SERVICES 목록의 순서대로 서비스를 시작하고 역순으로 중지합니다. 서비스가 시작되지 않으면 SafeKit은 모듈을 중지하고 오류를 기록합니다. 스크립트를 작성할 필요가 없습니다. 특정한 시작 또는 종료 순서가 필요하면 웹 콘솔에서 `start_prim` 및 `stop_prim`을 사용자 지정할 수 있습니다.

### SQL Server 기반 애플리케이션 보호 {#sqlserver-based-application}

애플리케이션이 SQL Server를 사용하는 경우 SafeKit은 데이터베이스뿐만 아니라 애플리케이션 전체를 보호할 수 있습니다.

  * **애플리케이션 서비스:** 애플리케이션의 서비스를 SERVICES 목록에서 SQL Server 서비스 뒤에 추가합니다. SafeKit은 이 서비스들을 SQL Server 다음에 시작하고 SQL Server보다 먼저 중지하며, 데이터베이스와 함께 페일오버합니다.
  * **애플리케이션 폴더:** SQL Server 데이터베이스 폴더와 함께 애플리케이션의 폴더(파일, 구성, 문서)를 복제 폴더에 추가합니다. SafeKit은 데이터베이스와 마찬가지로 이 폴더들을 동기식으로 복제합니다.
  * **애플리케이션 체커:** 모듈의 `sqlservr.exe` 체커처럼 애플리케이션의 각 프로세스에 프로세스 체커를 추가합니다. 더 깊이 테스트하려면 애플리케이션 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 SQL 쿼리나 HTTP 요청 등으로 애플리케이션을 테스트하기 위해 직접 작성하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 서버에서 애플리케이션을 다시 시작하거나 다른 서버로 페일오버합니다.

이것이 SQL Server 기본 솔루션과의 실질적인 차이점입니다. Always On 가용성 그룹과 페일오버 클러스터 인스턴스는 SQL Server만 보호합니다. 애플리케이션 서버와 그 서비스 및 파일에는 별도의 고가용성 솔루션이 필요합니다.

## SQL Server 페일오버 중에 일어나는 일 {#sqlserver-failover-sequence}

  1. **정상 작동:** SQL Server는 기본 서버에서 실행됩니다. SafeKit은 복제 폴더에 대한 모든 쓰기를 보조 서버에 실시간으로 복제합니다.
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). SQL Server 프로세스에 장애가 발생하면 SafeKit은 먼저 같은 서버에서 SQL Server를 다시 시작합니다.
  3. **페일오버:** 보조 서버가 가상 IP 주소를 인계받고 SQL Server 서비스를 시작합니다.
  4. **복구:** SQL Server가 시작되고 트랜잭션 로그를 사용해 일반적인 크래시 복구를 수행합니다. 로그가 동기식으로 복제되었으므로 커밋된 모든 트랜잭션이 남아 있습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 SQL Server는 계속 실행됩니다.

페일오버 시간은 감지 시간에 SQL Server 시작 및 복구 시간을 더한 값입니다.

복제, 하트비트 및 스플릿 브레인 방지에 대한 자세한 내용은 [mirror 클러스터 아키텍처](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)를 참조하십시오.

## SQL Server의 기본 고가용성과 SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server에는 기본 고가용성 옵션이 있습니다. 읽기 가능한 복제본, 3개 이상의 노드 또는 매우 짧은 데이터베이스 페일오버가 필요한 경우처럼 상황에 따라서는 이것이 올바른 선택입니다. 데이터베이스나 애플리케이션을 해당 파일과 함께 보호하는 단일 2노드 솔루션을 에디션에 관계없이 공유 스토리지 없이 원한다면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
SQL Server Always On availability groups | 예 | 서버 2대 + 쿼럼 감시 | Enterprise Edition(Standard Edition의 기본 가용성 그룹: 그룹당 데이터베이스 1개)  
SQL Server Always On failover cluster instances | 예 | 서버 2대 + 쿼럼 감시 | 공유 스토리지  
SafeKit | 예 | 서버 2대 | 전체 애플리케이션 페일오버: 데이터베이스, 기타 애플리케이션 서비스 및 해당 데이터 폴더. 모든 에디션  

자세히 알아보기: [SQL Server Express 및 Standard용 Always On의 대안인 SafeKit](</ko/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## SafeKit이 SQL Server에 적합하지 않은 경우 {#sqlserver-safekit-limits}

  * **보고서 또는 백업용으로 읽기 가능한 보조 복제본이 필요한 경우:** Always On 가용성 그룹(Enterprise Edition)을 사용하십시오.
  * **3개 이상의 노드가 필요한 경우:** Always On 가용성 그룹 또는 페일오버 클러스터 인스턴스를 사용하십시오.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **데이터베이스가 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다.

보조 서버에 대한 Microsoft 라이선스 조건을 확인하십시오. 대안으로 [hyperv.safe](/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/) 모듈을 사용하는 VM 수준 고가용성이 있습니다. 이 경우 SQL Server는 가상 머신 하나에 한 번만 설치되며, SafeKit은 가상 머신 전체를 복제하고 페일오버합니다. 가상 머신 전체가 다시 시작되므로 페일오버 시간이 더 깁니다.

모든 제한 사항은 [SQL Server 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations)를 참조하십시오.

## SQL Server 고가용성 FAQ {#sqlserver-ha-faq}

### SafeKit은 SQL Server Express 및 Standard에서 작동합니까? {#sqlserver-express-standard}

예. SafeKit은 데이터베이스 파일을 복제하므로 Express를 포함한 모든 SQL Server 에디션에서 작동합니다. 여러 데이터베이스와 읽기 가능한 보조 복제본을 사용하는 Always On 가용성 그룹에는 Enterprise Edition이 필요합니다. [SQL Server Express 및 Standard용 Always On의 대안인 SafeKit](/ko/best-practises/alternative-always-on-sql-server-express-standard-editions/)도 참조하십시오.

### 명명된 인스턴스 또는 여러 인스턴스를 보호할 수 있습니까? {#sqlserver-named-instances}

예. SERVICES 목록에 각 인스턴스의 서비스(`MSSQL$<instance>`)를 입력하고 각 인스턴스의 폴더를 복제 폴더에 추가합니다.

### SQL Server 에이전트 작업과 로그인도 페일오버됩니까? {#sqlserver-agent-logins}

예, 시스템 데이터베이스가 복제 폴더에 있으면 페일오버됩니다. 작업이 새 기본 서버에서 실행되도록 SQL Server 에이전트 서비스를 SERVICES 목록에 추가합니다.

### Active Directory 또는 Windows 페일오버 클러스터가 필요합니까? {#sqlserver-no-ad}

아니요. SafeKit은 Windows Server Failover Clustering을 사용하지 않으며 도메인, 쿼럼 감시 또는 공유 스토리지가 필요하지 않습니다.

### SafeKit은 Linux에서 SQL Server를 보호할 수 있습니까? {#sqlserver-linux}

예. sqlserver.safe 모듈은 Windows용입니다. Linux에서는 범용 **mirror.safe** 모듈에서 시작합니다. SERVICES 목록에 `mssql-server` 서비스를 입력하고, `sqlservr` 프로세스에 체커를 추가하고, 데이터베이스와 해당 로그가 들어 있는 `/var/opt/mssql` 폴더를 복제합니다.

### SafeKit은 SQL Server를 사용하는 애플리케이션도 보호할 수 있습니까? {#sqlserver-application-protection}

예. [SQL Server 기반 애플리케이션 보호](#sqlserver-based-application)를 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: SQL Server (sqlserver.safe)](/ko/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [PostgreSQL 고가용성](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 고가용성](/ko/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [MariaDB 고가용성](/ko/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Firebird 고가용성](/ko/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle 고가용성](/ko/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

Microsoft 및 SQL Server는 Microsoft 그룹의 상표입니다.

{{%  insert-safekit-4-buttons-ko  %}}