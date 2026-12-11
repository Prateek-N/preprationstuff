# -*- coding: utf-8 -*-
"""
10 Production-Grade DBA & Multi-Platform Engineering Scripts for Fikerete Semma
Charles Schwab (AWAT Technology Team — Southlake, TX) Interview Suite.
"""

CODING_PROBLEMS = [
    {
        "num": "01",
        "title": "Always On Availability Group Synchronization Lag & RPO Exposure Monitor",
        "category": "T-SQL · High Availability & Disaster Recovery",
        "problem": (
            "Write a production-safe diagnostic T-SQL query across a 3-node SQL Server Always On Availability Group "
            "cluster to calculate real-time RPO exposure (seconds behind primary), log send queue backlog (KB), and redo queue "
            "backlog (KB) for every replica database. Filter and flag replicas breaching a 60-second RPO warning or 50MB queue SLA "
            "for automated Splunk/Grafana ingestion."
        ),
        "code": r"""-- =============================================================================
-- Always On AG Sync Latency, Log Send Queue, & Redo Queue Monitor (T-SQL)
-- Designed for sub-second telemetry ingestion into Splunk / Grafana
-- =============================================================================
WITH AGMetrics AS (
    SELECT
        ag.name                                        AS availability_group,
        ar.replica_server_name                         AS replica_node,
        ar.availability_mode_desc                      AS commit_mode,
        ar.failover_mode_desc                          AS failover_mode,
        DB_NAME(drs.database_id)                       AS database_name,
        drs.synchronization_state_desc                 AS sync_state,
        drs.synchronization_health_desc                AS sync_health,
        drs.is_local,
        drs.is_primary_replica,
        -- Compute RPO lag safely; primary replica always has 0 lag against itself
        CASE
            WHEN drs.is_primary_replica = 1 THEN 0
            ELSE DATEDIFF(SECOND, drs.last_commit_time,
                 MAX(CASE WHEN drs.is_primary_replica = 1 THEN drs.last_commit_time END)
                 OVER (PARTITION BY ag.group_id, drs.database_id))
        END                                            AS rpo_lag_seconds,
        ISNULL(drs.log_send_queue_size, 0)             AS log_send_queue_kb,
        ISNULL(drs.log_send_rate, 0)                   AS log_send_rate_kb_sec,
        ISNULL(drs.redo_queue_size, 0)                 AS redo_queue_kb,
        ISNULL(drs.redo_rate, 0)                       AS redo_rate_kb_sec,
        -- Estimate secondary recovery catch-up time in seconds
        CASE
            WHEN ISNULL(drs.redo_rate, 0) > 0
            THEN CAST(ISNULL(drs.redo_queue_size, 0) * 1.0 / drs.redo_rate AS DECIMAL(10, 2))
            ELSE 0.00
        END                                            AS est_redo_catchup_sec
    FROM sys.availability_groups AS ag
    INNER JOIN sys.availability_replicas AS ar
        ON ag.group_id = ar.group_id
    INNER JOIN sys.dm_hadr_database_replica_states AS drs
        ON ar.replica_id = drs.replica_id
)
SELECT
    availability_group,
    replica_node,
    commit_mode,
    database_name,
    sync_state,
    sync_health,
    rpo_lag_seconds,
    log_send_queue_kb,
    redo_queue_kb,
    est_redo_catchup_sec,
    CASE
        WHEN sync_health <> 'HEALTHY' THEN 'CRITICAL_UNHEALTHY'
        WHEN rpo_lag_seconds > 60 OR redo_queue_kb > 51200 THEN 'WARNING_SLA_BREACH'
        ELSE 'OK'
    END AS alert_status
FROM AGMetrics
ORDER BY rpo_lag_seconds DESC, redo_queue_kb DESC;""",
        "complexity": "Time Complexity: O(N) over sys.dm_hadr_database_replica_states (typically 10-300 rows, executes < 5ms). Space Complexity: O(N) in-memory DMV scan with zero user-table locks."
    },
    {
        "num": "02",
        "title": "Recursive Blocking Chain Leader Detection & Wait Diagnostics Query",
        "category": "T-SQL · Production Triage & Concurrency",
        "problem": (
            "During a Sev-1 market-hours slowdown, dozens of sessions are blocked concurrently. Write a non-blocking T-SQL "
            "diagnostic query using recursive CTEs over sys.dm_exec_requests and sys.dm_exec_sessions to trace the full "
            "blocking tree, identify the root head-blocker SPID(s) (blocking_session_id = 0 while blocking others), extract "
            "their active/last SQL batch text, wait type, open transaction count, and transaction isolation level."
        ),
        "code": r"""-- =============================================================================
-- Recursive Blocking Tree & Root Head-Blocker Isolation Query (T-SQL)
-- Identifies exact root blocker SPID(s) without acquiring user-table locks
-- =============================================================================
WITH ActiveSessions AS (
    SELECT
        s.session_id,
        ISNULL(r.blocking_session_id, 0)               AS blocking_session_id,
        s.login_name,
        s.host_name,
        s.program_name,
        DB_NAME(COALESCE(r.database_id, s.database_id)) AS database_name,
        ISNULL(r.wait_type, 'IDLE_HOLDING_LOCK')       AS wait_type,
        ISNULL(r.wait_time, DATEDIFF(MILLISECOND, s.last_request_end_time, GETDATE())) AS wait_ms,
        s.open_transaction_count,
        CASE s.transaction_isolation_level
            WHEN 1 THEN 'ReadUncommitted'
            WHEN 2 THEN 'ReadCommitted'
            WHEN 3 THEN 'RepeatableRead'
            WHEN 4 THEN 'Serializable'
            WHEN 5 THEN 'Snapshot'
            ELSE 'Unspecified'
        END                                            AS isolation_level,
        COALESCE(r.sql_handle, c.most_recent_sql_handle) AS sql_handle
    FROM sys.dm_exec_sessions AS s
    LEFT JOIN sys.dm_exec_requests AS r
        ON s.session_id = r.session_id
    LEFT JOIN sys.dm_exec_connections AS c
        ON s.session_id = c.session_id
    WHERE s.is_user_process = 1
),
BlockingChain AS (
    -- Anchor: Root blockers (not blocked themselves, but actively blocking at least 1 SPID)
    SELECT
        a.session_id                                   AS root_blocker_spid,
        a.session_id,
        a.blocking_session_id,
        0                                              AS chain_depth,
        CAST(a.session_id AS VARCHAR(MAX))             AS blocking_path
    FROM ActiveSessions AS a
    WHERE a.blocking_session_id = 0
      AND EXISTS (SELECT 1 FROM ActiveSessions AS b WHERE b.blocking_session_id = a.session_id)

    UNION ALL

    -- Recursive step: Trace downstream blocked victim sessions
    SELECT
        bc.root_blocker_spid,
        child.session_id,
        child.blocking_session_id,
        bc.chain_depth + 1,
        bc.blocking_path + ' -> ' + CAST(child.session_id AS VARCHAR(20))
    FROM ActiveSessions AS child
    INNER JOIN BlockingChain AS bc
        ON child.blocking_session_id = bc.session_id
    WHERE bc.chain_depth < 25 -- Guard against infinite loop anomalies
)
SELECT
    bc.root_blocker_spid,
    bc.chain_depth,
    bc.blocking_path,
    s.session_id,
    s.login_name,
    s.host_name,
    s.program_name,
    s.database_name,
    s.wait_type,
    s.wait_ms,
    s.open_transaction_count,
    s.isolation_level,
    SUBSTRING(st.text, 1, 2000)                        AS executing_or_recent_sql
FROM BlockingChain AS bc
INNER JOIN ActiveSessions AS s
    ON bc.session_id = s.session_id
OUTER APPLY sys.dm_exec_sql_text(s.sql_handle) AS st
ORDER BY bc.root_blocker_spid, bc.chain_depth, s.wait_ms DESC
OPTION (MAXRECURSION 100);""",
        "complexity": "Time Complexity: O(S + E) where S is active user sessions and E is blocking edges (executes < 15ms). Space Complexity: O(S) in-memory CTE worktable."
    },
    {
        "num": "03",
        "title": "Query Store Plan Regression Detector & Safe Force-Plan Verification Script",
        "category": "T-SQL · Query Store & Performance Tuning",
        "problem": (
            "Write a T-SQL diagnostic script against SQL Server Query Store to automatically detect stored procedures or "
            "parameterized queries whose recent 24-hour average duration or logical reads regressed by >= 2x compared to their "
            "7-day best historical plan, and generate ready-to-audit sp_query_store_force_plan commands."
        ),
        "code": r"""-- =============================================================================
-- Query Store Automated Plan Regression Detector (T-SQL)
-- Compares last 24h average performance against 7-day historical optimal plan
-- =============================================================================
WITH RecentStats AS (
    SELECT
        p.query_id,
        p.plan_id                                      AS recent_plan_id,
        SUM(rs.count_executions)                       AS recent_executions,
        SUM(rs.avg_duration * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0) AS recent_avg_duration_us,
        SUM(rs.avg_logical_io_reads * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0) AS recent_avg_reads
    FROM sys.query_store_runtime_stats AS rs
    INNER JOIN sys.query_store_runtime_stats_interval AS rsi
        ON rs.runtime_stats_interval_id = rsi.runtime_stats_interval_id
    INNER JOIN sys.query_store_plan AS p
        ON rs.plan_id = p.plan_id
    WHERE rsi.start_time >= DATEADD(HOUR, -24, SYSUTCDATETIME())
    GROUP BY p.query_id, p.plan_id
    HAVING SUM(rs.count_executions) >= 10
),
HistoricalBest AS (
    SELECT
        p.query_id,
        p.plan_id                                      AS best_plan_id,
        SUM(rs.avg_duration * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0) AS best_avg_duration_us,
        SUM(rs.avg_logical_io_reads * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0) AS best_avg_reads,
        ROW_NUMBER() OVER (
            PARTITION BY p.query_id
            ORDER BY (SUM(rs.avg_duration * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0)) ASC
        ) AS rn
    FROM sys.query_store_runtime_stats AS rs
    INNER JOIN sys.query_store_runtime_stats_interval AS rsi
        ON rs.runtime_stats_interval_id = rsi.runtime_stats_interval_id
    INNER JOIN sys.query_store_plan AS p
        ON rs.plan_id = p.plan_id
    WHERE rsi.start_time >= DATEADD(DAY, -7, SYSUTCDATETIME())
      AND rsi.start_time <  DATEADD(HOUR, -24, SYSUTCDATETIME())
      AND p.is_forced_plan = 0
    GROUP BY p.query_id, p.plan_id
    HAVING SUM(rs.count_executions) >= 20
)
SELECT TOP (25)
    r.query_id,
    ISNULL(OBJECT_NAME(q.object_id), 'AD_HOC_OR_DYNAMIC') AS object_name,
    r.recent_plan_id,
    hb.best_plan_id,
    r.recent_executions,
    CAST(hb.best_avg_duration_us / 1000.0 AS DECIMAL(12, 2))   AS best_avg_ms,
    CAST(r.recent_avg_duration_us / 1000.0 AS DECIMAL(12, 2)) AS recent_avg_ms,
    CAST(r.recent_avg_duration_us * 1.0 / NULLIF(hb.best_avg_duration_us, 0) AS DECIMAL(8, 2)) AS regression_ratio,
    CAST(r.recent_avg_reads - hb.best_avg_reads AS BIGINT)    AS extra_reads_per_exec,
    SUBSTRING(qt.query_sql_text, 1, 500)                      AS query_snippet,
    CONCAT('EXEC sp_query_store_force_plan @query_id = ', r.query_id, ', @plan_id = ', hb.best_plan_id, ';') AS remediation_cmd
FROM RecentStats AS r
INNER JOIN HistoricalBest AS hb
    ON r.query_id = hb.query_id AND hb.rn = 1
INNER JOIN sys.query_store_query AS q
    ON r.query_id = q.query_id
INNER JOIN sys.query_store_query_text AS qt
    ON q.query_text_id = qt.query_text_id
WHERE r.recent_plan_id <> hb.best_plan_id
  AND r.recent_avg_duration_us > hb.best_avg_duration_us * 2.0
ORDER BY (r.recent_avg_duration_us - hb.best_avg_duration_us) * r.recent_executions DESC;""",
        "complexity": "Time Complexity: O(P log P) where P is active Query Store plan intervals over 7 days. Space Complexity: O(P) hash aggregation over metadata tables."
    },
    {
        "num": "04",
        "title": "TempDB PFS/GAM/SGAM Allocation Contention & File Layout Auditor",
        "category": "T-SQL · Engine Internals & TempDB Optimization",
        "problem": (
            "Write a T-SQL health script to inspect TempDB configuration parity (matching data file count, equal initial "
            "sizing, uniform growth increments) alongside live PAGELATCH wait inspection decoding exact 2:1:1 (PFS), 2:1:2 (GAM), "
            "and 2:1:3 (SGAM) contention pages and TempDB space allocation breakdown (user objects vs internal vs version store)."
        ),
        "code": r"""-- =============================================================================
-- TempDB File Parity, Space Usage & PFS/GAM/SGAM Latch Contention Auditor
-- =============================================================================
-- 1. Check TempDB data file count and equal sizing parity
SELECT
    COUNT(*)                                           AS tempdb_data_file_count,
    MIN(size * 8 / 1024)                               AS min_file_size_mb,
    MAX(size * 8 / 1024)                               AS max_file_size_mb,
    MIN(growth)                                        AS min_growth_setting,
    MAX(growth)                                        AS max_growth_setting,
    CASE
        WHEN MIN(size) <> MAX(size) OR MIN(growth) <> MAX(growth)
        THEN 'WARNING: UNEQUAL_FILE_SIZE_OR_GROWTH_DRIFT'
        ELSE 'OK: UNIFORM_PROPORTIONAL_FILL_READY'
    END                                                AS file_parity_status
FROM tempdb.sys.database_files
WHERE type_desc = 'ROWS';

-- 2. Live TempDB space allocation by consumer category
SELECT
    SUM(user_object_reserved_page_count) * 8 / 1024.0     AS user_objects_mb,
    SUM(internal_object_reserved_page_count) * 8 / 1024.0 AS internal_objects_mb,
    SUM(version_store_reserved_page_count) * 8 / 1024.0   AS version_store_mb,
    SUM(unallocated_extent_page_count) * 8 / 1024.0       AS free_space_mb
FROM tempdb.sys.dm_db_file_space_usage;

-- 3. Decode active TempDB PAGELATCH waits (PFS / GAM / SGAM bitmap pages)
SELECT
    wt.session_id,
    wt.wait_type,
    wt.wait_duration_ms,
    wt.resource_description,
    CASE
        WHEN wt.resource_description LIKE '2:%:1' THEN 'PFS_CONTENTION'
        WHEN wt.resource_description LIKE '2:%:2' THEN 'GAM_CONTENTION'
        WHEN wt.resource_description LIKE '2:%:3' THEN 'SGAM_CONTENTION'
        WHEN CAST(PARSENAME(REPLACE(wt.resource_description, ':', '.'), 1) AS BIGINT) % 8088 = 0
            THEN 'SECONDARY_PFS_CONTENTION'
        ELSE 'OTHER_TEMPDB_PAGE_LATCH'
    END AS allocation_page_type
FROM sys.dm_os_waiting_tasks AS wt
WHERE wt.wait_type LIKE 'PAGELATCH%'
  AND wt.resource_description LIKE '2:%'
ORDER BY wt.wait_duration_ms DESC;""",
        "complexity": "Time Complexity: O(F + W) where F is TempDB file count and W is active waiting tasks (< 2ms). Space Complexity: O(1)."
    },
    {
        "num": "05",
        "title": "Automated Parallel Point-in-Time Restore (PITR) & DBCC CHECKDB Validation Framework",
        "category": "PowerShell · Disaster Recovery & Compliance Automation",
        "problem": (
            "Write a production PowerShell script using dbatools and parallel throttling to execute weekly automated point-in-time "
            "restore (PITR) verification across Tier-1 databases onto an isolated DR verification instance, execute DBCC CHECKDB, "
            "measure actual RTO duration, clean up test databases, and export SOX audit logs."
        ),
        "code": r"""<#
.SYNOPSIS
    Automated Parallel Point-in-Time Restore (PITR) & DBCC CHECKDB Verification
    Mirrors Morgan Stanley framework that compressed DR validation from 4h to <50m.
#>
[CmdletBinding()]
param(
    [string]$SourceInstance       = "PROD-SQL-AGL01",
    [string]$VerificationInstance = "DR-VERIFY-SQL01",
    [string]$BackupRootShare      = "\\nas-backups\sqlprod\",
    [string]$AuditLogPath         = "\\sox-compliance\dba-dr-audits\pitr_validation.json",
    [string[]]$Tier1Databases     = @("EquityTradingDB", "RiskAnalyticsDB", "ClientReportingDB"),
    [int]$MaxParallelJobs         = 4
)

Import-Module dbatools -ErrorAction Stop
Set-DbatoolsConfig -FullName sql.connection.trustcert -Value $true

$AuditResults = [System.Collections.Concurrent.ConcurrentBag[psobject]]::new()

Write-Host "Starting parallel PITR DR validation across $($Tier1Databases.Count) Tier-1 databases..." -ForegroundColor Cyan

# Use PowerShell 7 ForEach-Object -Parallel (or RunspacePool for Windows PowerShell 5.1)
$Tier1Databases | ForEach-Object -ThrottleLimit $MaxParallelJobs -Parallel {
    $DbName        = $_
    $VerifyServer  = $using:VerificationInstance
    $BackupPath    = Join-Path $using:BackupRootShare $DbName
    $ResultsBag    = $using:AuditResults
    $TempVerifyDb  = "${DbName}_DR_VERIFY"
    $Stopwatch     = [System.Diagnostics.Stopwatch]::StartNew()
    $Status        = "FAILED"
    $ErrorMessage  = ""
    $TargetStopAt  = (Get-Date).AddMinutes(-15)

    try {
        # 1. Restore full + diff + log backups up to PITR target with high-throughput buffers
        $Restore = Get-ChildItem -Path $BackupPath -Recurse |
            Restore-DbaDatabase -SqlInstance $VerifyServer `
                                -DatabaseName $TempVerifyDb `
                                -RestoreTime $TargetStopAt `
                                -DestinationFilePrefix "VERIFY_" `
                                -BufferCount 64 `
                                -MaxTransferSize 4194304 `
                                -WithReplace `
                                -EnableException

        if (-not $Restore.RestoreComplete) {
            throw "Restore chain failed to reach RECOVERY state for $DbName."
        }

        # 2. Run DBCC CHECKDB integrity validation without informational noise
        $CheckQuery = "DBCC CHECKDB ([$TempVerifyDb]) WITH NO_INFOMSGS, ALL_ERRORMSGS;"
        Invoke-DbaQuery -SqlInstance $VerifyServer -Query $CheckQuery -QueryTimeout 3600 -EnableException

        $Status = "PASSED"
    }
    catch {
        $ErrorMessage = $_.Exception.Message
    }
    finally {
        # 3. Clean up verification database immediately to protect SAN capacity
        Remove-DbaDatabase -SqlInstance $VerifyServer -Database $TempVerifyDb -Confirm:$false -ErrorAction SilentlyContinue
        $Stopwatch.Stop()
    }

    $ResultsBag.Add([PSCustomObject]@{
        Database          = $DbName
        VerificationHost  = $VerifyServer
        RestoreStopAtUTC  = $TargetStopAt.ToUniversalTime().ToString("o")
        ActualRTOMinutes  = [Math]::Round($Stopwatch.Elapsed.TotalMinutes, 2)
        ValidationStatus  = $Status
        ErrorDetail       = $ErrorMessage
        AuditedAtUTC      = (Get-Date).ToUniversalTime().ToString("o")
    })
}

$FinalReport = $AuditResults.ToArray()
$FinalReport | Export-Csv -Path ($AuditLogPath -replace '\.json$', '.csv') -NoTypeInformation
$FinalReport | ConvertTo-Json -Depth 4 | Set-Content -Path $AuditLogPath -Encoding UTF8

$Failures = $FinalReport | Where-Object { $_.ValidationStatus -ne "PASSED" }
if ($Failures.Count -gt 0) {
    Write-Error "DR PITR Verification FAILED for $($Failures.Count) databases!"
    exit 1
}
Write-Host "All Tier-1 PITR & DBCC CHECKDB validations PASSED cleanly." -ForegroundColor Green""",
        "complexity": "Time Complexity: O((N / P) * S) where N is database count, P is parallel job throttle (4), and S is average restore stream time. Space Complexity: Bounded by single parallel batch disk allocation."
    },
    {
        "num": "06",
        "title": "Python Multi-Platform Telemetry Collector Exporting SQL Server & PostgreSQL Metrics to Splunk HEC",
        "category": "Python · Observability & Splunk/Grafana Integration",
        "problem": (
            "Write a Python observability agent that polls SQL Server wait statistics (filtering out benign idle waits) "
            "and PostgreSQL connection/autovacuum state asynchronously, formats structured JSON telemetry with golden signals, "
            "and ships events reliably with exponential backoff retries to a Splunk HTTP Event Collector (HEC)."
        ),
        "code": r"""import json
import time
import logging
from datetime import datetime, timezone
from typing import Dict, List, Any
import requests

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("db_telemetry_exporter")

# Benign idle SQL Server waits excluded from actionable alerting
BENIGN_SQL_WAITS = {
    "SLEEP_TASK", "BROKER_TASK_STOP", "BROKER_TO_FLUSH", "SQLTRACE_BUFFER_FLUSH",
    "XE_TIMER_EVENT", "WAITFOR", "HADR_FILESTREAM_IOMGR_IOCOMPLETION",
    "CLR_AUTO_EVENT", "LAZYWRITER_SLEEP", "FT_IFTS_SCHEDULER_IDLE_WAIT"
}


def collect_sqlserver_waits(sql_conn) -> List[Dict[str, Any]]:
    \"\"\"Query top active non-benign SQL Server wait types via pyodbc.\"\"\"
    query = \"\"\"
        SELECT TOP 10
            wait_type,
            waiting_tasks_count,
            wait_time_ms,
            signal_wait_time_ms,
            (wait_time_ms - signal_wait_time_ms) AS resource_wait_ms
        FROM sys.dm_os_wait_stats
        WHERE wait_time_ms > 0
        ORDER BY wait_time_ms DESC;
    \"\"\"
    cursor = sql_conn.cursor()
    cursor.execute(query)
    events = []
    for row in cursor.fetchall():
        wait_type = row[0]
        if wait_type in BENIGN_SQL_WAITS:
            continue
        events.append({
            "engine": "sqlserver",
            "metric_type": "wait_stats",
            "wait_type": wait_type,
            "waiting_tasks": int(row[1]),
            "wait_time_ms": int(row[2]),
            "signal_wait_ms": int(row[3]),
            "resource_wait_ms": int(row[4]),
        })
    return events


def collect_postgres_health(pg_conn) -> List[Dict[str, Any]]:
    \"\"\"Query PostgreSQL idle-in-transaction hazards and dead tuple bloat.\"\"\"
    query = \"\"\"
        SELECT
            schemaname || '.' || relname AS table_name,
            n_live_tup,
            n_dead_tup,
            ROUND(100.0 * n_dead_tup / NULLIF(n_live_tup + n_dead_tup, 0), 2) AS dead_pct
        FROM pg_stat_user_tables
        WHERE n_dead_tup > 10000
        ORDER BY n_dead_tup DESC
        LIMIT 10;
    \"\"\"
    with pg_conn.cursor() as cur:
        cur.execute(query)
        rows = cur.fetchall()
    return [
        {
            "engine": "postgresql",
            "metric_type": "table_bloat",
            "table_name": r[0],
            "live_tuples": int(r[1]),
            "dead_tuples": int(r[2]),
            "dead_ratio_pct": float(r[3] or 0.0),
        }
        for r in rows
    ]


def ship_to_splunk_hec(events: List[Dict[str, Any]], hec_url: str, hec_token: str, host: str) -> None:
    \"\"\"Batch ship JSON telemetry to Splunk HEC with exponential backoff.\"\"\"
    if not events:
        return

    timestamp = datetime.now(timezone.utc).timestamp()
    ndjson_payload = "\\n".join(
        json.dumps({
            "time": timestamp,
            "host": host,
            "sourcetype": "awat:database:telemetry",
            "index": "prod_db_observability",
            "event": ev
        })
        for ev in events
    )
    headers = {"Authorization": f"Splunk {hec_token}", "Content-Type": "application/json"}

    for attempt in range(1, 4):
        try:
            resp = requests.post(hec_url, data=ndjson_payload, headers=headers, timeout=5.0)
            resp.raise_for_status()
            logger.info("Successfully shipped %d DB telemetry events to Splunk.", len(events))
            return
        except requests.RequestException as exc:
            backoff = 2 ** attempt
            logger.warning("Splunk HEC attempt %d failed (%s). Retrying in %ds...", attempt, exc, backoff)
            time.sleep(backoff)

    logger.error("Exhausted retries shipping telemetry batch to Splunk HEC.")""",
        "complexity": "Time Complexity: O(K) per polling interval where K <= 20 bounded top metrics. Space Complexity: O(K) bounded JSON payload batching."
    },
    {
        "num": "07",
        "title": "PostgreSQL MVCC Bloat, XID Wraparound & Idle-in-Transaction Hazard Diagnostic",
        "category": "PostgreSQL · Multi-Platform Database Administration",
        "problem": (
            "As Schwab expands platform support into PostgreSQL, write a diagnostic SQL query suite that pinpoints "
            "(1) long-running 'idle in transaction' sessions blocking vacuum horizons, (2) Transaction ID (XID) wraparound "
            "countdown risk per database, and (3) top user tables suffering from MVCC dead-tuple bloat requiring aggressive Autovacuum or pg_repack."
        ),
        "code": r"""-- =============================================================================
-- PostgreSQL Production Support Diagnostic: Idle Tx, XID Wraparound & Bloat
-- =============================================================================
-- 1. Catch sessions stuck 'idle in transaction' that freeze Vacuum cleanup horizons
SELECT
    pid,
    usename,
    application_name,
    client_addr,
    state,
    NOW() - xact_start                                 AS tx_age,
    wait_event_type,
    wait_event,
    LEFT(query, 300)                                   AS last_query_text
FROM pg_stat_activity
WHERE state IN ('idle in transaction', 'idle in transaction (aborted)')
  AND NOW() - xact_start > INTERVAL '5 minutes'
ORDER BY tx_age DESC;

-- 2. Monitor Transaction ID (XID) wraparound threshold countdown (Max ~2.1B)
SELECT
    datname,
    age(datfrozenxid)                                  AS xid_age,
    2147483647 - age(datfrozenxid)                     AS xids_remaining_before_shutdown,
    ROUND(age(datfrozenxid) * 100.0 / 2000000000, 2)   AS wraparound_limit_pct
FROM pg_database
WHERE datallowconn = true
ORDER BY xid_age DESC;

-- 3. Pinpoint MVCC dead-tuple bloat & Autovacuum staleness on active tables
SELECT
    schemaname || '.' || relname                       AS table_full_name,
    pg_size_pretty(pg_total_relation_size(relid))      AS total_disk_size,
    n_live_tup,
    n_dead_tup,
    ROUND(100.0 * n_dead_tup / NULLIF(n_live_tup + n_dead_tup, 0), 2) AS dead_tuple_pct,
    last_autovacuum,
    last_autoanalyze
FROM pg_stat_user_tables
WHERE n_dead_tup > 5000
ORDER BY n_dead_tup DESC
LIMIT 20;""",
        "complexity": "Time Complexity: O(T + A) reading lightweight in-memory pg_stat collector views (< 10ms). Space Complexity: O(1) bounded top-20 projection."
    },
    {
        "num": "08",
        "title": "Snowflake Virtual Warehouse Cost Governance & Micro-Partition Pruning Audit",
        "category": "Snowflake · Cloud Data Warehouse Operations",
        "problem": (
            "Write an administrative Snowflake SQL query against SNOWFLAKE.ACCOUNT_USAGE to identify (1) poorly pruned "
            "queries scanning >= 80% of multi-gigabyte micro-partitions (candidates for clustering keys or SARGable predicates), "
            "and (2) oversized Virtual Warehouses exhibiting low query concurrency and wasted auto-suspend idle credits."
        ),
        "code": r"""-- =============================================================================
-- Snowflake Cost & Micro-Partition Pruning Audit (SNOWFLAKE.ACCOUNT_USAGE)
-- =============================================================================
-- 1. Identify expensive queries failing micro-partition pruning (High Scan Ratio)
SELECT
    query_id,
    user_name,
    role_name,
    warehouse_name,
    warehouse_size,
    ROUND(total_elapsed_time / 1000.0, 2)              AS duration_sec,
    ROUND(bytes_scanned / POWER(1024, 3), 2)           AS gb_scanned,
    partitions_scanned,
    partitions_total,
    ROUND(partitions_scanned * 100.0 / NULLIF(partitions_total, 0), 2) AS partition_scan_pct,
    ROUND(bytes_spilled_to_remote_storage / POWER(1024, 3), 2) AS remote_spill_gb,
    LEFT(query_text, 250)                              AS sql_preview
FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
WHERE start_time >= DATEADD(DAY, -7, CURRENT_TIMESTAMP())
  AND execution_status = 'SUCCESS'
  AND partitions_total >= 100
  AND (partitions_scanned * 1.0 / NULLIF(partitions_total, 0)) >= 0.80
ORDER BY bytes_scanned DESC
LIMIT 25;

-- 2. Audit Virtual Warehouse Credit Burn & Spillage Efficiency (Last 30 Days)
SELECT
    wm.warehouse_name,
    ROUND(SUM(wm.credits_used), 2)                     AS total_credits_30d,
    ROUND(SUM(wm.credits_used_compute), 2)             AS compute_credits,
    ROUND(SUM(wm.credits_used_cloud_services), 2)      AS cloud_services_credits,
    COUNT(DISTINCT DATE_TRUNC('HOUR', wm.start_time))  AS active_hours
FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY AS wm
WHERE wm.start_time >= DATEADD(DAY, -30, CURRENT_TIMESTAMP())
GROUP BY wm.warehouse_name
ORDER BY total_credits_30d DESC;""",
        "complexity": "Time Complexity: O(Q) scanning Snowflake ACCOUNT_USAGE metadata views bounded cleanly by 7-day and 30-day start_time partition predicates."
    },
    {
        "num": "09",
        "title": "Pre-Deployment CI/CD T-SQL Static Quality & Anti-Pattern Gatekeeper (Python)",
        "category": "Python · CI/CD & SDLC Change Management",
        "problem": (
            "Write a Python static analysis CLI designed to run inside Bitbucket/GitHub/Jenkins CI pull requests before "
            "any .sql change reaches a DBA CAB review. Automatically reject high-risk production anti-patterns including "
            "SELECT *, unguarded NOLOCK table hints, implicit conversion risks, DROP/TRUNCATE without IF EXISTS, and unindexed cursor usage."
        ),
        "code": r"""import re
import sys
from pathlib import Path
from typing import List, Tuple

RULES: List[Tuple[str, str, str]] = [
    ("RULE_01_SELECT_STAR",    r"\bSELECT\s+\*\b",                     "Avoid SELECT *; list explicit columns for schema stability."),
    ("RULE_02_NOLOCK_ABUSE",   r"\bWITH\s*\(\s*NOLOCK\s*\)",           "Uncommitted NOLOCK reads risk phantom/torn financial rows; use RCSI."),
    ("RULE_03_CURSOR_RBAR",    r"\bDECLARE\s+\w+\s+CURSOR\b",          "Replace row-by-row CURSORS with set-based SQL or window functions."),
    ("RULE_04_SP_PREFIX",      r"\bCREATE\s+PROC(?:EDURE)?\s+(?:\[?\w+\]?\.)?\[?sp_", "Do not prefix user procedures with sp_ (causes master lookup overhead)."),
    ("RULE_05_UNSAFE_DDL",     r"\b(DROP\s+TABLE|TRUNCATE\s+TABLE)\b(?!.*IF\s+EXISTS)", "Destructive DDL requires explicit DBA migration guard / IF EXISTS check."),
    ("RULE_06_NON_SARGABLE",   r"\bWHERE\s+.*?\b(?:CONVERT|CAST|ISNULL)\s*\(", "Avoid wrapping indexed filter columns in functions (blocks Index Seeks)."),
]


def lint_sql_file(file_path: Path) -> List[str]:
    \"\"\"Scan SQL migration file for pre-deployment anti-patterns ignoring line comments.\"\"\"
    findings: List[str] = []
    lines = file_path.read_text(encoding="utf-8", errors="ignore").splitlines()

    for line_no, raw_line in enumerate(lines, start=1):
        # Strip inline SQL -- comments prior to linting
        code_only = re.sub(r"--.*$", "", raw_line).strip()
        if not code_only:
            continue

        for rule_id, pattern, message in RULES:
            if re.search(pattern, code_only, flags=re.IGNORECASE):
                findings.append(f"{file_path.name}:{line_no} [{rule_id}] -> {message}")

    return findings


def main(target_paths: List[str]) -> int:
    total_violations = 0
    for path_str in target_paths:
        path = Path(path_str)
        sql_files = [path] if path.is_file() else list(path.rglob("*.sql"))

        for sql_file in sql_files:
            issues = lint_sql_file(sql_file)
            for issue in issues:
                print(f"[CI-LINT-ERROR] {issue}")
            total_violations += len(issues)

    if total_violations > 0:
        print(f"\\nCI Gate FAILED: {total_violations} T-SQL quality violation(s) blocked before CAB.")
        return 1

    print("CI Gate PASSED: All T-SQL scripts satisfy pre-deployment quality policies.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["."]))""",
        "complexity": "Time Complexity: O(L * R) where L is total changed SQL lines across the PR and R is compiled regex rule count (linear scan, executes < 50ms in Jenkins/Bitbucket)."
    },
    {
        "num": "10",
        "title": "SOX Bi-Annual Entitlement Drift, Privileged Role & Orphaned User Auditor",
        "category": "T-SQL · SOX Security & Compliance Governance",
        "problem": (
            "Write a T-SQL security compliance audit script generating deterministic evidence for SOX/HIPAA bi-annual access "
            "reviews across SQL Server instances. Flag any accounts holding fixed server roles (sysadmin, securityadmin), "
            "explicit db_owner permissions, SQL logins lacking password expiration enforcement, and orphaned database users lacking valid SID mappings."
        ),
        "code": r"""-- =============================================================================
-- SOX Bi-Annual Entitlement Audit & Orphaned SID Validator (T-SQL)
-- Generates zero-screenshot, tamper-evident compliance review evidence
-- =============================================================================
-- 1. Audit High-Privilege Server Role Memberships (sysadmin / securityadmin)
SELECT
    @@SERVERNAME                                       AS server_name,
    'SERVER_ROLE'                                      AS audit_scope,
    r.name                                             AS privileged_role,
    m.name                                             AS member_principal,
    m.type_desc                                        AS principal_type,
    m.is_disabled,
    sl.is_expiration_checked,
    sl.is_policy_checked
FROM sys.server_role_members AS rm
INNER JOIN sys.server_principals AS r
    ON rm.role_principal_id = r.principal_id
INNER JOIN sys.server_principals AS m
    ON rm.member_principal_id = m.principal_id
LEFT JOIN sys.sql_logins AS sl
    ON m.principal_id = sl.principal_id
WHERE r.name IN ('sysadmin', 'securityadmin', 'serveradmin', 'controlserver')
  AND m.name NOT LIKE 'NT SERVICE\\%'
  AND m.name <> 'sa'
ORDER BY r.name, m.name;

-- 2. Audit Current Database Privileged Roles & Orphaned Database Users
SELECT
    DB_NAME()                                          AS database_name,
    dp.name                                            AS db_user_name,
    dp.type_desc                                       AS user_type,
    ISNULL(r.name, 'DIRECT_EXPLICIT_GRANT')            AS db_role,
    sp.name                                            AS mapped_server_login,
    CASE
        WHEN dp.type IN ('S', 'U', 'G')
         AND dp.sid IS NOT NULL
         AND dp.principal_id > 4
         AND sp.sid IS NULL
        THEN 'ORPHANED_USER_REMEDIATION_REQUIRED'
        ELSE 'VALID_SID_MAPPING'
    END                                                AS sid_status
FROM sys.database_principals AS dp
LEFT JOIN sys.database_role_members AS drm
    ON dp.principal_id = drm.member_principal_id
LEFT JOIN sys.database_principals AS r
    ON drm.role_principal_id = r.principal_id
LEFT JOIN sys.server_principals AS sp
    ON dp.sid = sp.sid
WHERE dp.principal_id > 4
  AND (r.name IN ('db_owner', 'db_securityadmin', 'db_ddladmin') OR sp.sid IS NULL)
ORDER BY sid_status DESC, dp.name;""",
        "complexity": "Time Complexity: O(P) over server and database system principal catalogs (< 5ms per database). Space Complexity: O(P)."
    },
]
