# Quick Reference: Enterprise to Community Migration

## TL;DR - Quick Start

**Goal**: Replace enterprise dependencies with `om_account_accountant` community module  
**Approach**: Hybrid - Create compatibility layer + Update dependencies  
**Time**: 8-13 hours  
**Risk**: Medium

---

## Dependency Changes at a Glance

### Before → After

```
account_accountant    → om_account_accountant
account_reports       → om_account_accountant + selferp_account_reports_compat
web_enterprise        → REMOVE (evaluate if needed)
```

---

## Files to Change - Quick List

### 1. Manifest Files (4 files - 30 minutes)

Update dependencies in:
- `selferp_contract_settlement/__manifest__.py`
- `selferp_l10n_ua_ext/__manifest__.py`
- `selferp_partner_ledger_multi_currency/__manifest__.py`
- `selferp_l10n_ua_sale_print_form/__manifest__.py`

**Change**:
```python
'depends': [
    'account_accountant',      # → 'om_account_accountant'
    'account_reports',         # → 'accounting_pdf_reports'
    'web_enterprise',          # → REMOVE
]
```

### 2. Create Compatibility Module (2-3 hours)

Create new module: `selferp_account_reports_compat/`

**Key files**:
- `__manifest__.py` - Module definition
- `models/account_report.py` - Stub models
- `security/ir.model.access.csv` - Permissions
- `views/menu_views.xml` - Menu compatibility
- `views/report_templates.xml` - Template compatibility

### 3. Update Templates (1-2 hours)

Fix template inheritance in:
- `selferp_contract_settlement/data/partner_ledger.xml`
- `selferp_l10n_ua_ext/data/partner_ledger.xml`
- `selferp_l10n_ua_ext/views/report_templates.xml`

**Change**:
```xml
<!-- FROM -->
inherit_id="account_reports.line_template"

<!-- TO -->
inherit_id="selferp_account_reports_compat.line_template"
```

### 4. Update Menus (15 minutes)

Fix in: `selferp_partner_ledger_multi_currency/views/account_menuitem.xml`

**Change**:
```xml
<!-- FROM -->
parent="account_reports.account_reports_partners_reports_menu"

<!-- TO -->
parent="selferp_account_reports_compat.account_reports_partners_reports_menu"
```

### 5. Handle JavaScript (1 hour)

Evaluate: `selferp_l10n_ua_ext/static/src/js/account_reports.js`

**Options**:
- Remove if not critical
- Rewrite without enterprise dependency
- Create simplified version

### 6. Update Tests (30 minutes)

Fix: `selferp_contract_settlement/tests/test_account_partner_ledger.py`

**Change**:
```python
# FROM
from odoo.addons.account_reports.tests.common import TestAccountReportsCommon

# TO
from odoo.tests.common import TransactionCase
```

---

## Command Cheat Sheet

### Backup
```bash
cd /media/sabry3/sabry_backup/reda_said
tar -czf selferp_backup_$(date +%Y%m%d_%H%M%S).tar.gz selferp_partner_ledger_multi_currency-16.0.1.1.1/
```

### Search for Enterprise References
```bash
cd selferp_partner_ledger_multi_currency-16.0.1.1.1
grep -r "account_accountant" --include="*.py" --include="*.xml"
grep -r "account_reports" --include="*.py" --include="*.xml"
grep -r "web_enterprise" --include="*.py" --include="*.xml"
```

### Test Installation
```bash
# Install modules
./odoo-bin -d test_db -i selferp_account_reports_compat,selferp_contract_settlement --stop-after-init

# Check logs
tail -f /var/log/odoo/odoo.log | grep -i error

# Run tests
./odoo-bin -d test_db --test-enable --test-tags selferp_contract_settlement --stop-after-init
```

---

## Enterprise Features Used - Summary

### ✅ Easy to Replace
- `account_accountant` - basic accounting
- Menu structures
- Basic models

### ⚠️ Need Compatibility Layer
- `account.report` model
- `account.report.column` model
- Report templates
- Search templates

### ❓ Need Evaluation
- `web_enterprise` - may not be needed
- JavaScript widgets - depends on functionality

---

## Step-by-Step Execution Order

1. ✅ **Backup** (5 min)
2. ✅ **Create compatibility module** (2-3 hours)
3. ✅ **Update manifests** (30 min)
4. ✅ **Update templates** (1-2 hours)
5. ✅ **Update menus** (15 min)
6. ✅ **Handle JavaScript** (1 hour)
7. ✅ **Update tests** (30 min)
8. ✅ **Test everything** (2-3 hours)

---

## Testing Checklist

Quick validation after migration:

```bash
# 1. Modules install?
[ ] No installation errors
[ ] All models created
[ ] All views loaded

# 2. UI works?
[ ] Menus visible
[ ] Reports accessible
[ ] No JavaScript errors

# 3. Features work?
[ ] Partner ledger generates
[ ] Multi-currency displays
[ ] Contract settlements work
[ ] Ukrainian localization active

# 4. No errors?
[ ] No missing view warnings
[ ] No missing model errors
[ ] Clean server logs
```

---

## Rollback Plan

If something breaks:

```bash
# 1. Stop Odoo
sudo systemctl stop odoo

# 2. Restore backup
cd /media/sabry3/sabry_backup/reda_said
tar -xzf selferp_backup_YYYYMMDD_HHMMSS.tar.gz

# 3. Restore database
dropdb test_db
createdb test_db
pg_restore -d test_db backup.dump

# 4. Start Odoo
sudo systemctl start odoo
```

---

## Critical Models to Stub

Must create in compatibility module:

1. `account.report`
2. `account.report.column`
3. `account.report.line`
4. `account.report.expression`

---

## Expected Errors During Migration

### Common Errors & Fixes

**Error**: `Model 'account.report' not found`  
**Fix**: Install `selferp_account_reports_compat` first

**Error**: `View not found: account_reports.line_template`  
**Fix**: Update template inheritance to use compat module

**Error**: `Menu not found: account_reports.account_reports_partners_reports_menu`  
**Fix**: Update menu parent references

**Error**: `JavaScript error: accountReportsWidget undefined`  
**Fix**: Remove or rewrite JS without enterprise dependency

---

## Module Installation Order

Install in this sequence:

1. `om_account_accountant` (community base)
2. `selferp_account_reports_compat` (compatibility layer)
3. `selferp_l10n_ua_ext` (localization)
4. `selferp_l10n_ua_sale_print_form` (print forms)
5. `selferp_contract_settlement` (contracts)
6. `selferp_partner_ledger_multi_currency` (multi-currency)

---

## Key Decision Points

### web_enterprise - Keep or Remove?

**Evidence**: No Python imports found  
**Recommendation**: Try removing first  
**Fallback**: If errors occur, investigate specific needs

### JavaScript - Rewrite or Remove?

**File**: `account_reports.js`  
**Check**: What functionality does it provide?  
**Options**:
- If critical: Rewrite
- If optional: Remove
- If UI enhancement: Find alternative

### Templates - Inherit or Standalone?

**Recommendation**: Use compatibility layer  
**Benefit**: Easier migration, less code changes  
**Trade-off**: Extra module to maintain

---

## Success Indicators

### You're done when:

1. ✅ All modules install without errors
2. ✅ No `account_accountant` in any manifest
3. ✅ No `account_reports` in any manifest
4. ✅ No `web_enterprise` in any manifest
5. ✅ All reports work
6. ✅ All tests pass
7. ✅ No console errors
8. ✅ Performance acceptable

---

## Need Help?

1. **Check logs**: Always start here
2. **Search error**: Google the specific error message
3. **Review plan**: Check main MIGRATION_PLAN.md
4. **Test isolation**: Test one module at a time
5. **Ask community**: Odoo forums, Stack Overflow

---

## Contact & Resources

- Main Plan: `MIGRATION_PLAN.md`
- Community Module: `/media/sabry3/sabry_backup/reda_said/om_account_accountant-16.0.1.0.0`
- Current Modules: `/media/sabry3/sabry_backup/reda_said/selferp_partner_ledger_multi_currency-16.0.1.1.1`

---

**Version**: 1.0  
**Updated**: 2025-10-15  
**Complexity**: Medium  
**Estimated Time**: 8-13 hours

