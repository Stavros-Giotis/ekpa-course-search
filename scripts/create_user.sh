
set -euo pipefail

# read env 
set -a
source <(sed 's/\r$//' .env)
set +a

docker exec -i oracle-free sqlplus -s "sys/${ORACLE_PWD}@//localhost:1521/FREEPDB1 as sysdba" <<SQL
WHENEVER SQLERROR EXIT FAILURE
DROP USER IF EXISTS ${DB_USER} CASCADE;
CREATE USER ${DB_USER} IDENTIFIED BY "${DB_PASSWORD}";
GRANT DB_DEVELOPER_ROLE TO ${DB_USER};
ALTER USER ${DB_USER} QUOTA UNLIMITED ON USERS;
EXIT
SQL

echo "user ${DB_USER} is ready"