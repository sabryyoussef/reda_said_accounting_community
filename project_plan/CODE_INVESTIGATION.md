# Code Investigation Report

## Purpose
This document contains detailed findings from investigating enterprise module dependencies in the `selferp_partner_ledger_multi_currency-16.0.1.1.1` modules.

---

## 1. Module Dependency Tree

```
selferp_partner_ledger_multi_currency
└── web_enterprise ⚠️
└── selferp_contract_settlement
    ├── account_accountant ❌
    ├── account_reports ❌
    ├── web_enterprise ⚠️
    ├── contacts ✅
    ├── sale ✅
    ├── purchase ✅
    └── selferp_l10n_ua_sale_print_form
        ├── sale ✅
        ├── web_enterprise ⚠️
        └── selferp_l10n_ua_ext
            ├── account_accountant ❌
            ├── account_reports ❌
            ├── web_enterprise ⚠️
            ├── l10n_ua ✅
            ├── purchase ✅
            ├── sale ✅
            └── stock ✅

Legend:
✅ Community module (OK)
❌ Enterprise module (must replace)
⚠️ Enterprise module (evaluate if needed)
```

---

## 2. Python Code Analysis

### 2.1 Import Statements

#### No Direct Imports Found ✅
```bash
# Searched for:
grep -r "from odoo.addons.account_accountant" 
# Result: NO MATCHES

grep -r "from odoo.addons.web_enterprise"
# Result: NO MATCHES
```

#### One Test Import ⚠️
```bash
grep -r "from odoo.addons.account_reports"
# Result: 1 MATCH
```

**File**: `selferp_contract_settlement/tests/test_account_partner_ledger.py:8`
```python
from odoo.addons.account_reports.tests.common import TestAccountReportsCommon
```

**Impact**: Low (test file only)  
**Solution**: Replace with `odoo.tests.common.TransactionCase`

### 2.2 Model Inheritance

#### account.report Model (account_reports)

**Inheriting Modules**:

1. **selferp_partner_ledger_multi_currency/models/account_report.py**
```python
_inherit = 'account.report'
```

2. **selferp_l10n_ua_ext/models/account_report.py**
```python
_inherit = 'account.report'
```

**Impact**: High - Core functionality  
**Solution**: Create stub model in compatibility module

#### Custom Handler Model

**File**: `selferp_partner_ledger_multi_currency/models/account_report_partner_ledger_multi_currency.py`
```python
_name = 'account.report.partner_ledger.multi_currency.handler'
```

**Dependencies**:
```python
dummy, parent_record_id = self.env['account.report']._get_model_info_from_id(parent_line_id)
dummy, currency_id = self.env['account.report']._get_model_info_from_id(line_dict_id)
report = self.env['account.report']
```

**Impact**: High - Uses enterprise model methods  
**Solution**: Implement `_get_model_info_from_id` in stub model

### 2.3 Model Methods Used

#### From account.report

1. `_get_model_info_from_id(line_id)` - Parse line IDs
   - Used in: `account_report_partner_ledger_multi_currency.py`
   - Used in: `account_partner_ledger.py`
   - **Must implement** in compatibility module

2. `browse(options.get('report_id'))` - Standard Odoo ORM
   - Used in: `account_partner_ledger.py`
   - **No special implementation needed**

3. `env.ref('account_reports.partner_ledger_report')` - Get report record
   - Used in: `account_partner_ledger.py`
   - **Must create** record in compatibility module

---

## 3. XML/View Analysis

### 3.1 Template Inheritance

#### Templates Being Inherited

**File**: `selferp_partner_ledger_multi_currency/data/account_report_partner_ledger_multi_currency_data.xml:5`
```xml
<template id="line_template_partner_ledger_report" 
          inherit_id="account_reports.line_template" 
          primary="True">
```

**File**: `selferp_contract_settlement/data/partner_ledger.xml:5`
```xml
<template id="line_template_partner_ledger_report" 
          inherit_id="account_reports.line_template_partner_ledger_report">
```

**File**: `selferp_l10n_ua_ext/data/partner_ledger.xml`
```xml
<!-- Line 5 -->
<template id="partner_ledger_search_template_extra_options" 
          inherit_id="account_reports.search_template_extra_options" 
          primary="True">

<!-- Line 10 -->
<template id="partner_ledger_search_template" 
          inherit_id="account_reports.search_template" 
          primary="True">
```

**File**: `selferp_l10n_ua_ext/views/report_templates.xml:37`
```xml
<template id="search_template" 
          inherit_id="account_reports.search_template">
```

**Impact**: High - Core UI functionality  
**Solution**: Create equivalent templates in compatibility module

### 3.2 Menu References

**File**: `selferp_partner_ledger_multi_currency/views/account_menuitem.xml:14`
```xml
<menuitem id="account_report_partner_ledger_multi_currency_menu"
          name="Multi Currency Partner Ledger"
          parent="account_reports.account_reports_partners_reports_menu"
          .../>
```

**Impact**: Medium - Menu organization  
**Solution**: Create menu in compatibility module

### 3.3 Record References

**File**: `selferp_l10n_ua_ext/data/partner_ledger.xml:17`
```xml
<record id="account_reports.partner_ledger_report" model="account.report">
    <field name="search_template">selferp_l10n_ua_ext.partner_ledger_search_template</field>
</record>
```

**Impact**: Medium - Updates enterprise record  
**Solution**: Create own record or update in compatibility module

### 3.4 View Inheritance

**File**: `selferp_l10n_ua_ext/views/account_report_views.xml:8`
```xml
<record id="account_report_form_inherit" model="ir.ui.view">
    <field name="name">account.report.form.inherit.selferp_l10n_ua_ext</field>
    <field name="model">account.report</field>
    <field name="inherit_id" ref="account_reports.account_report_form"/>
    ...
</record>
```

**Impact**: Medium - Form view customization  
**Solution**: Create base form view in compatibility module

---

## 4. Data Model Usage

### 4.1 account.report Records

**Created In**:
- `selferp_partner_ledger_multi_currency/data/account_report_partner_ledger_multi_currency_data.xml`

**Record**: `account_report_partner_ledger_multi_currency`
```xml
<record id="account_report_partner_ledger_multi_currency" model="account.report">
    <field name="name">Multi Currency Partner Ledger</field>
    <field name="root_report_id" ref="account_reports.partner_ledger_report"/>
    <field name="column_ids" eval="[
        Command.create({...}),
        ...
    ]"/>
    ...
</record>
```

**Impact**: High - Core data structure  
**Solution**: Model must exist in compatibility module

### 4.2 account.report.column Records

**Created In**: Same file as above

**Columns Defined**:
1. `account_report_partner_ledger_multi_currency_journal_code`
2. `account_report_partner_ledger_multi_currency_account_code`
3. `account_report_partner_ledger_multi_currency_ref`
4. `account_report_partner_ledger_multi_currency_matching_number`
5. `account_report_partner_ledger_multi_currency_debit`
6. `account_report_partner_ledger_multi_currency_credit`
7. `account_report_partner_ledger_multi_currency_balance`

**Impact**: High - Report structure  
**Solution**: `account.report.column` model must exist

---

## 5. JavaScript/Assets Analysis

### 5.1 JavaScript Dependencies

**File**: `selferp_l10n_ua_ext/static/src/js/account_reports.js:6`
```javascript
const { accountReportsWidget, M2MFilters } = require('account_reports.account_report');
```

**Usage Analysis**:
```javascript
// Line 22
self.$searchview_buttons.parent().find('.o_account_reports_filter_account_type > button.dropdown-toggle').click();
```

**Impact**: Medium - UI enhancement  
**Functionality**: Auto-clicks filter dropdown  
**Critical?**: No - UI convenience feature  
**Solution Options**:
1. Remove if not essential
2. Rewrite with standard Odoo JS
3. Create simplified version

### 5.2 Asset Bundles

**File**: `selferp_contract_settlement/__manifest__.py`
```python
'assets': {
    'account_reports.assets_financial_report': [  # ❌ Enterprise bundle
        'selferp_contract_settlement/static/src/scss/account_financial_report.scss',
    ],
    'web.assets_backend': [  # ✅ Standard bundle
        'selferp_contract_settlement/static/src/scss/account_financial_report.scss',
    ],
},
```

**Impact**: Low - SCSS included in both bundles  
**Solution**: Remove enterprise bundle, keep standard

### 5.3 CSS Classes

**File**: `selferp_contract_settlement/static/src/scss/account_financial_report.scss:1`
```scss
.o_account_reports_page {
    // Custom styles
}
```

**File**: `selferp_contract_settlement/models/account_partner_ledger.py:120`
```python
'class': 'o_account_reports_initial_balance',
```

**Impact**: Low - Just CSS classes  
**Solution**: Keep classes, they're just naming conventions

---

## 6. Migration Hooks

### 6.1 Database Migration Scripts

**File**: `selferp_contract_settlement/migrations/16.0.1.0.15/pre-migrate.py:4`
```python
"""
SET search_template = 'account_reports.search_template'
"""
```

**Impact**: Medium - Updates existing data  
**Solution**: Update migration to use new template reference

**File**: `selferp_l10n_ua_ext/hooks.py:27`
```python
"""
SET search_template = 'account_reports.search_template'
"""
```

**Impact**: Medium - Updates existing data  
**Solution**: Update hook to use new template reference

---

## 7. Feature Usage Matrix

| Feature | Module | Usage Count | Critical | Solution |
|---------|--------|-------------|----------|----------|
| account.report model | Multiple | High | Yes | Stub model |
| account.report.column | selferp_plmc* | High | Yes | Stub model |
| line_template | Multiple | Medium | Yes | Create template |
| search_template | selferp_l10n_ua_ext | Medium | Yes | Create template |
| partner_ledger_report | Multiple | Medium | Yes | Create record |
| accountReportsWidget | selferp_l10n_ua_ext | Low | No | Remove/Rewrite |
| Menu hierarchy | selferp_plmc | Low | No | Create menu |
| assets_financial_report | selferp_cs** | Low | No | Remove |

*selferp_plmc = selferp_partner_ledger_multi_currency  
**selferp_cs = selferp_contract_settlement

---

## 8. Compatibility Requirements

### 8.1 Must Implement

These are absolutely required for functionality:

1. **Model**: `account.report`
   - Fields: `name`, `root_report_id`, `column_ids`, `filter_*`
   - Method: `_get_model_info_from_id(line_id)`

2. **Model**: `account.report.column`
   - Fields: `name`, `report_id`, `expression_label`, `figure_type`

3. **Model**: `account.report.line`
   - Fields: `name`, `report_id`, `code`

4. **Model**: `account.report.expression`
   - Fields: `label`, `line_id`, `formula`

5. **Template**: `line_template`
   - Base template for report lines

6. **Template**: `search_template`
   - Search/filter template

7. **Menu**: `account_reports_partners_reports_menu`
   - Menu item for partner reports

8. **Record**: `partner_ledger_report`
   - Base partner ledger report

### 8.2 Should Implement

These are important but have workarounds:

1. **Template**: `search_template_extra_options`
2. **Template**: `line_template_partner_ledger_report`
3. **View**: `account_report_form`
4. **Menu**: `account_reports_management_menu`

### 8.3 Can Skip

These are optional or can be removed:

1. **JavaScript**: `accountReportsWidget`
2. **Asset Bundle**: `assets_financial_report`
3. **Some CSS classes** (keep for consistency but not required)

---

## 9. Risk Assessment by Module

### selferp_partner_ledger_multi_currency
- **Risk**: High
- **Complexity**: High
- **Dependencies on enterprise**: Heavy (account.report model, custom handler)
- **Migration effort**: 3-4 hours

### selferp_contract_settlement
- **Risk**: High
- **Complexity**: High
- **Dependencies on enterprise**: Heavy (account.report, partner ledger)
- **Migration effort**: 3-4 hours

### selferp_l10n_ua_ext
- **Risk**: Medium
- **Complexity**: Medium
- **Dependencies on enterprise**: Medium (templates, JS widget)
- **Migration effort**: 2-3 hours

### selferp_l10n_ua_sale_print_form
- **Risk**: Low
- **Complexity**: Low
- **Dependencies on enterprise**: Minimal (web_enterprise only)
- **Migration effort**: 30 minutes

---

## 10. Code Patterns to Replace

### Pattern 1: Model Reference
```python
# BEFORE
report = self.env.ref('account_reports.partner_ledger_report')

# AFTER
report = self.env.ref('selferp_account_reports_compat.partner_ledger_report')
```

### Pattern 2: Template Inheritance
```xml
<!-- BEFORE -->
<template id="my_template" inherit_id="account_reports.line_template">

<!-- AFTER -->
<template id="my_template" inherit_id="selferp_account_reports_compat.line_template">
```

### Pattern 3: Menu Parent
```xml
<!-- BEFORE -->
<menuitem parent="account_reports.account_reports_partners_reports_menu" .../>

<!-- AFTER -->
<menuitem parent="selferp_account_reports_compat.account_reports_partners_reports_menu" .../>
```

### Pattern 4: Record Update
```xml
<!-- BEFORE -->
<record id="account_reports.partner_ledger_report" model="account.report">

<!-- AFTER -->
<record id="partner_ledger_report" model="account.report">
<!-- OR update reference to own record -->
```

### Pattern 5: Asset Bundle
```python
# BEFORE
'assets': {
    'account_reports.assets_financial_report': [...],
}

# AFTER
'assets': {
    # Remove enterprise bundle or use standard
    'web.assets_backend': [...],
}
```

---

## 11. Files Requiring Changes

### High Priority (Must Change)

1. ✅ `selferp_contract_settlement/__manifest__.py`
2. ✅ `selferp_l10n_ua_ext/__manifest__.py`
3. ✅ `selferp_partner_ledger_multi_currency/__manifest__.py`
4. ✅ `selferp_l10n_ua_sale_print_form/__manifest__.py`
5. ✅ `selferp_partner_ledger_multi_currency/views/account_menuitem.xml`

### Medium Priority (Adapt)

6. ⚠️ `selferp_contract_settlement/data/partner_ledger.xml`
7. ⚠️ `selferp_l10n_ua_ext/data/partner_ledger.xml`
8. ⚠️ `selferp_l10n_ua_ext/views/report_templates.xml`
9. ⚠️ `selferp_l10n_ua_ext/views/account_report_views.xml`

### Low Priority (Evaluate)

10. 🔍 `selferp_l10n_ua_ext/static/src/js/account_reports.js`
11. 🔍 `selferp_contract_settlement/tests/test_account_partner_ledger.py`
12. 🔍 `selferp_contract_settlement/migrations/16.0.1.0.15/pre-migrate.py`
13. 🔍 `selferp_l10n_ua_ext/hooks.py`

---

## 12. Testing Focus Areas

Based on code investigation, test these areas thoroughly:

1. **Partner Ledger Report Generation**
   - Multi-currency display
   - Account filtering
   - Date filtering
   - Partner filtering

2. **Contract Settlement Features**
   - Contract creation
   - Partner ledger integration
   - Settlement calculations

3. **Ukrainian Localization**
   - Custom report templates
   - Editable reports
   - Export functionality

4. **Menu Navigation**
   - All menus accessible
   - Reports launch correctly

5. **Data Integrity**
   - Existing reports still accessible
   - Historical data displays correctly

---

## 13. Conclusion

### Summary Statistics

- **Total Files to Modify**: 13
- **Models to Create**: 4
- **Templates to Create**: 4
- **Menus to Create**: 2
- **Records to Create**: 1
- **Enterprise References**: ~50
- **Estimated LOC Changes**: ~500
- **New LOC (compat module)**: ~300

### Feasibility

✅ **Migration is feasible** with compatibility layer approach

### Key Success Factors

1. Accurate implementation of `account.report` model
2. Proper template inheritance chain
3. Thorough testing of report generation
4. Careful handling of multi-currency logic

---

**Investigation Completed**: 2025-10-15  
**Total Enterprise Dependencies Found**: 50+ references  
**Replacement Strategy**: Hybrid with compatibility layer  
**Confidence Level**: High (85%)

