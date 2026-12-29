---
title: "고가용성을 위한 데이터 복제 기술"
canonical: "https://safekit.eviden.com/ko/best-practises/data-replication-techniques/"
description: "데이터베이스, 디스크, 파일 복제 비교: SQL Server Always On, Oracle Data Guard, PostgreSQL, MySQL과 SafeKit 복제."
category: "best-practises"
lang: "ko"
topics: "데이터 복제 기술은 데이터베이스 수준 디스크 수준 또는 파일 수준 중 어떤 것인가요?, 데이터 복제 기술 비교표, FAQ: 데이터베이스 복제 또는 파일 복제"
hashpart: "data-replication-techniques-at-database-level-disk-level-or-file-level, comparative-tables-between-data-replication-techniques, faq-database-replication-vs-file-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.15 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-data-replication-techniques.jpg"
display_image: "/images/en/safekit-data-replication-techniques.webp"
image_alt: "고가용성을 위한 데이터베이스, 파일 및 디스크 수준의 데이터 복제 기술"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit은 SQL Server Always On, Oracle Data Guard, PostgreSQL 또는 MySQL 복제와 비교하여 어떻습니까?", "answer": "**SafeKit은 데이터베이스뿐 아니라 애플리케이션 전체를 서버 2대와 표준 에디션의 데이터베이스로 복제합니다**. SQL Server Always On 가용성 그룹, Oracle Data Guard, PostgreSQL 스트리밍 복제, MySQL InnoDB Cluster는 단일 데이터베이스 엔진의 트랜잭션 로그를 복제합니다. 이들의 자동 장애 조치에는 일반적으로 추가 구성 요소가 필요합니다. SQL Server에는 Windows Server Failover Clustering, Oracle Data Guard에는 Enterprise Edition과 세 번째 컴퓨터의 옵저버, PostgreSQL에는 Patroni 같은 외부 도구, MySQL InnoDB Cluster에는 3개 이상의 인스턴스가 필요합니다. SafeKit은 데이터베이스 파일을 구성 파일 및 기타 애플리케이션 데이터와 함께 동기식으로 실시간 복제합니다. 다른 서버에서 데이터베이스와 애플리케이션 서비스를 다시 시작하고, 장애가 발생한 서버가 복귀하면 자동으로 재동기화합니다. 읽기 가능한 복제본이나 데이터베이스 사본이 3개 이상 필요한 경우에는 데이터베이스 기본 복제가 더 나은 선택입니다."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# 고가용성을 위한 데이터 복제 기술 {#data-replication-techniques-for-high-availability}

<div class="hero">

<div class="hero-copy">

데이터베이스, 디스크, 파일 수준의 데이터 복제 기술 비교와 SafeKit이 공유 스토리지 없이 동기 복제 및 장애 조치를 제공하는 방법.

</div>

![고가용성을 위한 데이터베이스, 파일 및 디스크 수준의 데이터 복제 기술](/images/en/safekit-data-replication-techniques.webp)

</div>

![데이터베이스, 디스크, 파일 수준의 데이터 복제와 SafeKit](/images/ko/data-replication-techniques.svg "w:728")

## 데이터 복제 기술은 데이터베이스 수준, 디스크 수준 또는 파일 수준 중 어떤 것인가요? {#data-replication-techniques-at-database-level-disk-level-or-file-level}

### 개요 {#overview}

이 글에서는 고가용성 클러스터에서 데이터베이스 수준, 디스크 수준, 파일 수준의 데이터 복제 기술의 장단점을 비교합니다. 장애 조치, 페일백, 구현의 단순성이라는 세 가지 기준을 살펴봅니다.


아래 비교표는 고가용성 소프트웨어 제품인 SafeKit에 구현된 데이터 복제 기술에 대해 자세히 설명합니다.

### 데이터베이스 수준의 데이터 복제 기법이란 무엇인가요? {#what-is-the-data-replication-technique-at-database-level}

데이터베이스 관리 시스템은 두 서버 간에 로그 파일을 복제합니다. [SQL Server 트랜잭션 로그](<https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server>)가 그 예입니다.

가장 널리 사용되는 데이터베이스 복제 기능은 Microsoft SQL Server Always On 가용성 그룹, Oracle Data Guard, PostgreSQL 스트리밍 복제, MySQL InnoDB Cluster입니다. 이들은 트랜잭션 로그를 하나 이상의 대기 서버로 복제하며, 자동 장애 조치에는 일반적으로 추가 구성 요소가 필요합니다.

| 데이터베이스 복제 | 동기 모드 | 자동 장애 조치 | 주요 요구 사항 |
|---|---|---|---|
| SQL Server Always On 가용성 그룹 | 예(동기 커밋) | 예 | Windows Server Failover Clustering(Linux에서는 Pacemaker). Standard 에디션에서 기본 가용성 그룹은 복제본 2개, 그룹당 데이터베이스 1개로 제한됩니다 |
| Oracle Data Guard | 예(Maximum Availability 또는 Maximum Protection) | 예, 빠른 시작 장애 조치 사용 시 | Enterprise Edition. 세 번째 컴퓨터의 옵저버. 이전 기본 데이터베이스를 자동으로 복귀시키기 위한 Flashback Database |
| PostgreSQL 스트리밍 복제 | 예, 동기 대기 서버를 구성한 경우 | 기본 제공되지 않음 | Patroni(etcd 클러스터 포함), repmgr 또는 pg_auto_failover 같은 외부 도구 |
| MySQL InnoDB Cluster(Group Replication) | 예(구성원 간 합의) | 예 | 장애 1건을 견디려면 MySQL 인스턴스 3개 이상. 클라이언트를 리디렉션하는 MySQL Router |

자동 장애 조치에는 동기 복제가 필요합니다. 그렇지 않으면 장애 조치 후 보조 서버에서 마지막으로 커밋된 트랜잭션의 데이터가 손실됩니다.

이 기술은 데이터베이스를 복제하지만 애플리케이션의 다른 데이터는 복제하지 않습니다. 그러나 많은 애플리케이션의 장애 조치에는 구성 파일과 같은 다른 데이터도 복제해야 합니다.

서버가 다운되어 일부 데이터베이스 파일이 손실되면 페일백은 자동으로 이루어지지 않습니다. 숙련된 DBA가 다운된 서버에서 데이터베이스를 복원해야 합니다. 데이터베이스 파일이 손상되지 않은 경우 일부 제품은 이전 기본 서버를 자동으로 복귀시킬 수 있습니다. 예를 들어 Flashback Database를 사용하는 Oracle Data Guard가 있습니다.

### 디스크 수준의 데이터 복제 기술이란 무엇인가요? {#what-is-the-data-replication-technique-at-disk-level}

디스크 내부의 수정 사항은 두 서버 간에 복제됩니다. [DRBD 오픈 소스 소프트웨어](<https://linbit.com/drbd/>)가 그 예입니다.

자동 장애 조치 시 데이터 손실을 방지하려면 디스크 간 복제가 동기식이어야 합니다.

이 기술은 다른 파일뿐만 아니라 데이터베이스도 복제할 수 있습니다. 하지만 애플리케이션 데이터 구성에 큰 영향을 미칩니다. 모든 데이터는 복제된 디스크에 저장되어야 합니다. 복제할 데이터 중 일부가 시스템 디스크에 있고 각 서버가 자체 시스템 디스크를 유지해야 하는 경우 이는 불가능할 수 있습니다.

파일 시스템이 있는 복제된 디스크를 구성하려면 특정 기술이 필요합니다. 또한 애플리케이션 데이터를 복제된 디스크로 이동하는 데에도 기술이 필요합니다.

### 파일 수준 데이터 복제 기술이란 무엇인가요? {#what-is-the-data-replication-technique-at-file-level}

파일 내부의 수정 사항은 두 서버 간에 복제됩니다. [SafeKit 고가용성 소프트웨어](</ko/>)가 그 예입니다.

자동 장애 조치 시 데이터 손실을 방지하려면 [실시간 동기 복제](</ko/best-practises/synchronous-replication-vs-asynchronous-replication/>)가 필요합니다.

이 기술은 다른 파일뿐만 아니라 데이터베이스도 복제할 수 있습니다. 애플리케이션의 데이터 구성에는 영향을 주지 않습니다. 예를 들어, 애플리케이션 데이터가 시스템 디스크에 있는 경우에도 실시간 파일 복제가 작동합니다.

솔루션 구성은 매우 간단합니다. 복제할 디렉터리 경로만 구성하면 됩니다.

## 데이터 복제 기술 비교표 {#comparative-tables-between-data-replication-techniques}


{{%  insert-safekit-mirror-comparison-table-ko  %}}

## FAQ: 데이터베이스 복제 또는 파일 복제 {#faq-database-replication-vs-file-replication}

### SafeKit은 SQL Server Always On, Oracle Data Guard, PostgreSQL 또는 MySQL 복제와 비교하여 어떻습니까? {#how-does-safekit-compare-with-database-replication}

**SafeKit은 데이터베이스뿐 아니라 애플리케이션 전체를 서버 2대와 표준 에디션의 데이터베이스로 복제합니다**. SQL Server Always On 가용성 그룹, Oracle Data Guard, PostgreSQL 스트리밍 복제, MySQL InnoDB Cluster는 단일 데이터베이스 엔진의 트랜잭션 로그를 복제합니다. 이들의 자동 장애 조치에는 일반적으로 추가 구성 요소가 필요합니다. SQL Server에는 Windows Server Failover Clustering, Oracle Data Guard에는 Enterprise Edition과 세 번째 컴퓨터의 옵저버, PostgreSQL에는 Patroni 같은 외부 도구, MySQL InnoDB Cluster에는 3개 이상의 인스턴스가 필요합니다. SafeKit은 데이터베이스 파일을 구성 파일 및 기타 애플리케이션 데이터와 함께 동기식으로 실시간 복제합니다. 다른 서버에서 데이터베이스와 애플리케이션 서비스를 다시 시작하고, 장애가 발생한 서버가 복귀하면 자동으로 재동기화합니다. 읽기 가능한 복제본이나 데이터베이스 사본이 3개 이상 필요한 경우에는 데이터베이스 기본 복제가 더 나은 선택입니다.

Microsoft, SQL Server 및 Windows Server는 Microsoft Corporation의 상표입니다. Oracle 및 MySQL은 Oracle 및/또는 그 계열사의 등록 상표입니다. PostgreSQL은 PostgreSQL Community Association of Canada의 등록 상표입니다. DRBD는 LINBIT의 등록 상표입니다.

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}