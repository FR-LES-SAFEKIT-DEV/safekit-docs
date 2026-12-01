---
title: "SafeKit のインストール：MySQL の高可用性（mysql.safe）"
canonical: "https://safekit.eviden.com/ja/quick-install/safekit-quick-installation-guide-with-mysql/"
description: "手順ガイド：SafeKit の mysql.safe モジュールを導入し、Windows または Linux 上の MySQL のリアルタイムレプリケーションと自動フェイルオーバーを実現。"
category: "quick-install"
lang: "ja"
topics: "MySQL の高可用性クイックインストールガイド, SafeKit High Availability の制限事項, SafeKit/MySQL ソリューションの概要, Windows および Linux への SafeKit/MySQL ソリューションのインストール (mysql.safe), SafeKit/MySQL Server ソリューションのステップバイステップ設定, SafeKit mirror ソリューションのデモンストレーション"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mysql-solution, installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mysql-server-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/ja/safekit-mysql-1024-install.jpg"
schemaType: "TechArticle"
---

# SafeKit のインストール：MySQL の高可用性（mysql.safe） {#install-safekit-for-mysql-high-availability-mysqlsafe}

![SafeKit のインストール：MySQL の高可用性（mysql.safe）](/images/ja/safekit-mysql-1024-install.jpg "w:512")


{{%  insert-safekit-mirror-guide-ja app="MySQL" mod="mysql"  %}}
 

## SafeKit/MySQL ソリューションの概要 {#overview-of-the-safekit--mysql-solution}

解決策はこちらで説明されています：**💡 [最もシンプルな MySQL 高可用性：2 ノード同期レプリケーションとフェイルオーバー](</ja/solutions/mysql-high-availability-synchronous-replication-failover/>)**。

## Windows および Linux への SafeKit/MySQL ソリューションのインストール (mysql.safe) {#installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe}

### 前提条件 {#prerequisites}

  * 2 つのノード（仮想マシンまたは物理サーバー）に MySQL をインストールする必要があります。



{{%  insert-safekit-installation-package-windows-ja app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-ja app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-ja app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-ja app="MySQL" mod="mysql"  %}}
 

## SafeKit/MySQL Server ソリューションのステップバイステップ設定 {#step-by-step-configuration-of-the-safekit--mysql-server-solution}


{{%  insert-safekit-82-configuration-ja app="MySQL" mod="mysql"  %}}
 

## SafeKit mirror ソリューションのデモンストレーション {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ja  %}}

{{%  insert-safekit-hub-ja  %}}

{{%  insert-safekit-4-buttons-ja  %}}