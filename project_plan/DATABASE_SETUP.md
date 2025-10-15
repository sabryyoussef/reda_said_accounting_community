# PostgreSQL Database Setup for Odoo 16

## ✅ Setup Complete!

**Date**: 2025-10-15  
**Database User**: `odoo16_reda`  
**Test Database**: `odoo16_test`  
**Status**: ✅ Ready for Module Installation

---

## 📊 PostgreSQL Configuration

### Database User Created ✅

**Username**: `odoo16_reda`  
**Attributes**:
- ✅ Can create databases (`CREATE DB`)
- ❌ Cannot create roles (security)
- ❌ Not a superuser (security)
- ✅ Password protected

**Verification**:
```bash
sudo -u postgres psql -c "\du odoo16_reda"
```

Output:
```
      List of roles
  Role name  | Attributes 
-------------+------------
 odoo16_reda | Create DB
```

### Test Database Created ✅

**Database Name**: `odoo16_test`  
**Owner**: `odoo16_reda`  
**Encoding**: UTF8  
**Locale**: en_US.UTF-8

**Existing Databases**:
- `odoo16_test` (NEW - for migration testing) ✅
- `odoo16` (existing)
- `250916` (existing)
- `firstdump` (existing)
- `new` (existing)
- `project_custom_error` (existing)

---

## ⚙️ Odoo Configuration Updated

**Config File**: `/media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf`

### Current Configuration

```ini
[options]
; Database Admin Password
admin_passwd = admin

; Database Connection
db_host = localhost
db_port = 5432
db_user = odoo16_reda
db_password = odoo16_reda

; Addons Paths (UPDATED ✅)
addons_path = /media/sabry3/sabry_backup/reda_said/odoo16/addons,/media/sabry3/sabry_backup/reda_said/custom_addons,/media/sabry3/sabry_backup/reda_said/om_account_accountant-16.0.1.0.0,/media/sabry3/sabry_backup/reda_said/selferp_partner_ledger_multi_currency-16.0.1.1.1

; Server Port
xmlrpc_port = 8016
```

### Addons Paths Included:

1. ✅ **Standard Addons**: `/media/sabry3/sabry_backup/reda_said/odoo16/addons`
2. ✅ **Custom Addons**: `/media/sabry3/sabry_backup/reda_said/custom_addons`
   - Contains: `selferp_account_reports_compat`
3. ✅ **Community Accounting**: `/media/sabry3/sabry_backup/reda_said/om_account_accountant-16.0.1.0.0`
   - Contains: `om_account_accountant`, `accounting_pdf_reports`, etc.
4. ✅ **Selferp Modules**: `/media/sabry3/sabry_backup/reda_said/selferp_partner_ledger_multi_currency-16.0.1.1.1`
   - Contains: 4 selferp modules to migrate

---

## 🚀 Quick Start Commands

### Start Odoo with Test Database

```bash
# Activate virtual environment
cd /media/sabry3/sabry_backup/reda_said/odoo16
source venv/bin/activate

# Start Odoo
./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test
```

### Install Community Accounting Module

```bash
source venv/bin/activate
./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test -i om_account_accountant --stop-after-init
```

### Install Compatibility Module

```bash
source venv/bin/activate
./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test -i selferp_account_reports_compat --stop-after-init
```

### Install Selferp Modules (After Migration)

```bash
source venv/bin/activate
./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test -i selferp_contract_settlement,selferp_l10n_ua_ext,selferp_partner_ledger_multi_currency,selferp_l10n_ua_sale_print_form --stop-after-init
```

---

## 🔍 Verification Commands

### Check Database User

```bash
sudo -u postgres psql -c "\du odoo16_reda"
```

### Check Database Exists

```bash
sudo -u postgres psql -l | grep odoo16_test
```

### Connect to Database

```bash
sudo -u postgres psql -d odoo16_test
```

### Test Database Connection as odoo16_reda

```bash
PGPASSWORD=odoo16_reda psql -h localhost -U odoo16_reda -d odoo16_test -c "SELECT version();"
```

### Check Odoo Can Connect

```bash
cd /media/sabry3/sabry_backup/reda_said/odoo16
source venv/bin/activate
./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test --db-filter=odoo16_test --stop-after-init
```

---

## 📁 Directory Structure

```
/media/sabry3/sabry_backup/reda_said/
│
├── odoo16/                                  ← Odoo source
│   ├── venv/                                ← Virtual env ✅
│   ├── odoo/                                ← Core
│   ├── addons/                              ← Standard addons ✅
│   └── odoo-bin                             ← Executable
│
├── odoo16_conf/
│   └── odoo16.conf                          ← Config file ✅ UPDATED
│
├── custom_addons/
│   └── selferp_account_reports_compat/      ← Compatibility module ✅
│
├── om_account_accountant-16.0.1.0.0/        ← Community modules ✅
│   ├── om_account_accountant/
│   ├── accounting_pdf_reports/
│   └── [6 other modules]
│
└── selferp_partner_ledger_multi_currency-16.0.1.1.1/  ← Modules to migrate
    ├── selferp_contract_settlement/
    ├── selferp_l10n_ua_ext/
    ├── selferp_partner_ledger_multi_currency/
    └── selferp_l10n_ua_sale_print_form/
```

---

## 🎯 Migration Workflow

### Phase 1: ✅ COMPLETE
- [x] Created compatibility module
- [x] Set up virtual environment
- [x] Installed all requirements
- [x] Created PostgreSQL user
- [x] Created test database
- [x] Updated Odoo config

### Phase 2-6: Update Selferp Modules (Pending)
- [ ] Update module manifests
- [ ] Update template inheritance
- [ ] Update menu references
- [ ] Handle JavaScript dependencies
- [ ] Update tests

### Phase 7: Install & Test
```bash
# 1. Install community accounting
./odoo-bin -c odoo16_conf/odoo16.conf -d odoo16_test -i om_account_accountant --stop-after-init

# 2. Install compatibility module
./odoo-bin -c odoo16_conf/odoo16.conf -d odoo16_test -i selferp_account_reports_compat --stop-after-init

# 3. Verify installation
./odoo-bin -c odoo16_conf/odoo16.conf -d odoo16_test --log-level=info
```

### Phase 8: Upgrade Selferp Modules
```bash
# After updating code
./odoo-bin -c odoo16_conf/odoo16.conf -d odoo16_test -u selferp_contract_settlement,selferp_l10n_ua_ext --stop-after-init
```

---

## 🔐 Security Notes

### Database User Security ✅

The `odoo16_reda` user is configured with minimal privileges:
- ✅ Can only create databases
- ❌ Cannot create other users
- ❌ Cannot become superuser
- ✅ Password protected

### Connection Security

**Local connections** (recommended):
```
Host: localhost
Port: 5432
User: odoo16_reda
Password: [as set during creation]
```

**Remote connections** (if needed):
Edit PostgreSQL `pg_hba.conf` to allow connections from specific IPs only.

---

## 🐛 Troubleshooting

### Cannot Connect to Database

**Error**: `FATAL: password authentication failed`

**Solution**:
```bash
# Reset password
sudo -u postgres psql
postgres=# ALTER USER odoo16_reda WITH PASSWORD 'newpassword';
postgres=# \q

# Update odoo16.conf with new password
```

### Database Permission Issues

**Error**: `permission denied for database`

**Solution**:
```bash
# Grant ownership
sudo -u postgres psql
postgres=# ALTER DATABASE odoo16_test OWNER TO odoo16_reda;
postgres=# \q
```

### Cannot Create Database

**Error**: `permission denied to create database`

**Solution**:
```bash
# Grant createdb privilege
sudo -u postgres psql
postgres=# ALTER USER odoo16_reda CREATEDB;
postgres=# \q
```

### Module Not Found

**Error**: `No module named 'xxx'`

**Solution**:
```bash
# Check addons_path in config file
# Verify path exists
ls -la /media/sabry3/sabry_backup/reda_said/custom_addons/

# Restart Odoo to reload paths
```

---

## 📊 Database Management

### Create Additional Database

```bash
sudo -u postgres createdb -O odoo16_reda database_name
```

### Drop Test Database (if needed)

```bash
sudo -u postgres dropdb odoo16_test
```

### Backup Database

```bash
# Backup
sudo -u postgres pg_dump odoo16_test > odoo16_test_backup_$(date +%Y%m%d).sql

# Restore
sudo -u postgres psql odoo16_test < odoo16_test_backup_20251015.sql
```

### List All Databases

```bash
sudo -u postgres psql -l
```

### Check Database Size

```bash
sudo -u postgres psql -c "SELECT pg_database.datname, pg_size_pretty(pg_database_size(pg_database.datname)) AS size FROM pg_database WHERE datname = 'odoo16_test';"
```

---

## 📚 References

- **Migration Plan**: `/media/sabry3/sabry_backup/reda_said/project_plan/MIGRATION_PLAN.md`
- **Quick Reference**: `/media/sabry3/sabry_backup/reda_said/project_plan/QUICK_REFERENCE.md`
- **Venv Setup**: `/media/sabry3/sabry_backup/reda_said/odoo16/VENV_SETUP.md`
- **Compat Module**: `/media/sabry3/sabry_backup/reda_said/custom_addons/selferp_account_reports_compat/README.md`

---

## ✅ Setup Summary

| Component | Status | Details |
|-----------|--------|---------|
| PostgreSQL User | ✅ | `odoo16_reda` with CREATE DB |
| Test Database | ✅ | `odoo16_test` owned by odoo16_reda |
| Odoo Config | ✅ | Updated with all addon paths |
| Virtual Environment | ✅ | Python 3.12.3, 65 packages |
| Community Modules | ✅ | om_account_accountant path added |
| Custom Modules | ✅ | selferp_account_reports_compat ready |
| Selferp Modules | ✅ | Path added, ready for migration |

---

## 🎯 Next Steps

1. **Test Database Connection**:
   ```bash
   cd /media/sabry3/sabry_backup/reda_said/odoo16
   source venv/bin/activate
   ./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test --stop-after-init
   ```

2. **Install Community Accounting**:
   ```bash
   ./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test -i om_account_accountant --stop-after-init
   ```

3. **Install Compatibility Module**:
   ```bash
   ./odoo-bin -c /media/sabry3/sabry_backup/reda_said/odoo16_conf/odoo16.conf -d odoo16_test -i selferp_account_reports_compat --stop-after-init
   ```

4. **Continue with Phase 2-6** of migration (update selferp modules)

---

**Setup Completed**: 2025-10-15  
**Status**: ✅ **READY FOR MODULE INSTALLATION**  
**Test Database**: `odoo16_test`  
**Config File**: `odoo16_conf/odoo16.conf`

🚀 Ready to proceed with Phase 7: Install and Test Compatibility Module!

