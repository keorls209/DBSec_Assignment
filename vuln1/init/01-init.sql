CREATE USER app_guest WITH PASSWORD 'guest123';
CREATE USER db_backup_svc WITH PASSWORD 'B@ckup_Svc_99X!';

GRANT pg_execute_server_program TO db_backup_svc;
GRANT CREATE ON SCHEMA public TO db_backup_svc;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO app_guest, db_backup_svc;

CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    role VARCHAR(50),
    email VARCHAR(100)
);

CREATE TABLE server_logs (
    log_id SERIAL PRIMARY KEY,
    event_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    severity VARCHAR(10),
    message TEXT
);

INSERT INTO employees (name, role, email) VALUES
('Alice Smith', 'HR Manager', 'alice@erp.local'),
('Bob Jones', 'Accountant', 'bob@erp.local'),
('Charlie Brown', 'IT Support', 'charlie@erp.local');

INSERT INTO server_logs (severity, message) VALUES
('INFO', 'Server started successfully.'),
('WARNING', 'Failed login attempt from 192.168.1.50'),
('DEBUG', 'Cronjob auth stored temporarily: db_backup_svc / B@ckup_Svc_99X! - TODO: Move to vault'),
('INFO', 'Weekly backup job completed.');

GRANT SELECT ON employees TO app_guest;
GRANT SELECT ON server_logs TO app_guest;

CREATE TABLE setup_flag(output text);
COPY setup_flag FROM PROGRAM 'echo "FLAG{CVE_2019_9193_Chained_With_Log_Leak}" > /tmp/flag.txt';
DROP TABLE setup_flag;