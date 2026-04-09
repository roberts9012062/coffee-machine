# Database Backup and Monitor Plan

## 1. Monitoring Strategy
We will implement a simple monitoring script `backend/monitor_db.py` that checks:
- Connectivity to the database.
- Existence of critical tables.
- Row counts for critical tables (to detect accidental wipes).

This script can be scheduled to run periodically (e.g., via cron or Task Scheduler).

## 2. Backup Strategy
We will create a backup script `backend/backup_db.py` that:
- Uses `pg_dump` (since we are using PostgreSQL) to export the schema and data.
- Stores backups in a `backups/` directory with timestamps.
- Retains backups for a configurable period (e.g., 7 days).

## 3. Recovery Procedure
If data loss occurs:
1. Identify the latest valid backup in `backups/`.
2. Stop the backend service.
3. Run `psql -U <user> -d <db> -f <backup_file.sql>`.
4. Verify data integrity using `backend/config/check_db.py`.
5. Restart the backend service.

## 4. Implementation Details

### `backend/monitor_db.py`
(See attached file)

### `backend/backup_db.py`
(See attached file)
