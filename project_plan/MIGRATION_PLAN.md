# Migration Plan: Enterprise to Community Accounting Modules

## Executive Summary

This plan outlines the migration of `selferp_partner_ledger_multi_currency-16.0.1.1.1` modules from Odoo Enterprise accounting dependencies (`account_accountant`, `account_reports`, `web_enterprise`) to the community module `om_account_accountant-16.0.1.0.0`.

**Risk Level**: Medium to High  
**Estimated Effort**: 8-12 hours  
**Modules Affected**: 4 modules

---

## 1. Current State Analysis

### 1.1 Module Dependencies Map

#### Module: `selferp_partner_ledger_multi_currency`
- **Enterprise Dependencies**:
  - `web_enterprise`
- **Internal Dependencies**:
  - `selferp_contract_settlement`

#### Module: `selferp_contract_settlement`
- **Enterprise Dependencies**:
  - `account_accountant` ✅ (can be replaced)
  - `account_reports` ⚠️ (needs adaptation)
  - `web_enterprise` ⚠️ (needs evaluation)
- **Community Dependencies**:
  - `contacts`, `sale`, `purchase`
- **Internal Dependencies**:
  - `selferp_l10n_ua_sale_print_form`

#### Module: `selferp_l10n_ua_ext`
- **Enterprise Dependencies**:
  - `account_accountant` ✅ (can be replaced)
  - `account_reports` ⚠️ (needs adaptation)
  - `web_enterprise` ⚠️ (needs evaluation)
- **Community Dependencies**:
  - `l10n_ua`, `purchase`, `sale`, `stock`

#### Module: `selferp_l10n_ua_sale_print_form`
- **Enterprise Dependencies**:
  - `web_enterprise` ⚠️ (needs evaluation)
- **Community Dependencies**:
  - `sale`
- **Internal Dependencies**:
  - `selferp_l10n_ua_ext`

### 1.2 Code Investigation Summary

#### Enterprise Features Used

**account_reports module usage:**
1. **Model Inheritance**: `account.report` model is inherited in multiple modules
2. **Menu Hierarchy**: Uses `account_reports.account_reports_partners_reports_menu`
3. **Template Inheritance**: 
   - `account_reports.line_template`
   - `account_reports.search_template`
   - `account_reports.search_template_extra_options`
4. **Record References**: `account_reports.partner_ledger_report`
5. **Assets Bundle**: `account_reports.assets_financial_report`
6. **JavaScript Components**: `account_reports.account_report` widget
7. **CSS Classes**: `o_account_reports_*` classes

**account_accountant module usage:**
- Listed in dependencies but minimal code usage
- Provides base accounting features

**web_enterprise module usage:**
- Listed in dependencies across all modules
- No direct code imports found
- Likely used for UI enhancements (may be optional)

#### Python Code Analysis

**Critical Findings**:
1. ✅ **No Python imports** from `account_accountant`
2. ⚠️ **One test import**: `from odoo.addons.account_reports.tests.common import TestAccountReportsCommon`
3. ✅ **No imports** from `web_enterprise`
4. ⚠️ **Heavy use** of `account.report` model and related models

**Models Affected**:
- `account.report` (inherited)
- `account.report.column` (data records)
- `account.report.partner_ledger.multi_currency.handler` (custom handler)

---

## 2. Community Module Capabilities

### 2.1 om_account_accountant Features

The community module `om_account_accountant` provides:

✅ **Available**:
- Partner Ledger reports (wizard-based)
- General Ledger
- Trial Balance
- Balance Sheet
- Profit & Loss
- Tax Reports
- Aged Partner reports
- Journal Audit
- Basic financial reporting

❌ **NOT Available**:
- `account.report` model (enterprise-specific)
- Dynamic reporting framework
- JavaScript reporting widgets
- `account_reports.assets_financial_report` bundle

### 2.2 Gap Analysis

| Feature | Enterprise | Community | Solution |
|---------|-----------|-----------|----------|
| Partner Ledger | `account.report` model | Wizard-based | ✅ Available (different approach) |
| Report Templates | QWeb with inheritance | QWeb PDF | ⚠️ Need to adapt templates |
| JavaScript Widgets | `accountReportsWidget` | Not available | ⚠️ Remove or replace |
| Menu Structure | Under `account_reports` | Custom menus | ⚠️ Restructure menus |
| Multi-currency | Custom handler | Basic support | ⚠️ May need custom development |

---

## 3. Migration Strategy

### 3.1 Approach Options

#### Option A: Full Replacement (Recommended for Long-term)
- Replace enterprise report models with community wizards
- Rewrite custom handlers to work with community structure
- Adapt all templates and views
- **Effort**: High (8-12 hours)
- **Risk**: Medium
- **Benefit**: No enterprise dependencies, fully community-compatible

#### Option B: Stub/Bridge Module (Quick Fix)
- Create stub models for `account.report` and related
- Keep most code unchanged
- Bridge between community and existing code
- **Effort**: Low (2-4 hours)
- **Risk**: High (maintenance burden)
- **Benefit**: Quick migration, minimal code changes

#### Option C: Hybrid Approach (Recommended for This Case)
- Use community modules where possible
- Create minimal compatibility layer for `account.report` model
- Adapt templates to work with both systems
- **Effort**: Medium (5-8 hours)
- **Risk**: Low-Medium
- **Benefit**: Balanced approach, easier migration path

### 3.2 Recommended: Option C - Hybrid Approach

---

## 4. Detailed Migration Steps

### Phase 1: Preparation & Analysis (1-2 hours)

#### Step 1.1: Backup Current State
```bash
cd /media/sabry3/sabry_backup/reda_said
tar -czf selferp_backup_$(date +%Y%m%d_%H%M%S).tar.gz selferp_partner_ledger_multi_currency-16.0.1.1.1/
```

#### Step 1.2: Create Test Database
```bash
# Create a test database to validate changes
# Document current functionality for regression testing
```

#### Step 1.3: Inventory All Enterprise References
```bash
cd selferp_partner_ledger_multi_currency-16.0.1.1.1
grep -r "account_accountant" --include="*.py" --include="*.xml"
grep -r "account_reports" --include="*.py" --include="*.xml"
grep -r "web_enterprise" --include="*.py" --include="*.xml"
```

### Phase 2: Dependency Updates (30 minutes)

#### Step 2.1: Update Module Manifests

**File**: `selferp_contract_settlement/__manifest__.py`
```python
# BEFORE:
'depends': [
    'account_accountant',
    'account_reports',
    'contacts',
    'sale',
    'purchase',
    'web_enterprise',
    'selferp_l10n_ua_sale_print_form',
],

# AFTER:
'depends': [
    'om_account_accountant',  # Changed
    'accounting_pdf_reports',  # Added - provides partner ledger
    'contacts',
    'sale',
    'purchase',
    # 'web_enterprise',  # Removed - evaluate if truly needed
    'selferp_l10n_ua_sale_print_form',
],
```

**File**: `selferp_l10n_ua_ext/__manifest__.py`
```python
# BEFORE:
'depends': [
    'account_accountant',
    'account_reports',
    'l10n_ua',
    'purchase',
    'sale',
    'stock',
    'web_enterprise',
],

# AFTER:
'depends': [
    'om_account_accountant',  # Changed
    'accounting_pdf_reports',  # Added
    'l10n_ua',
    'purchase',
    'sale',
    'stock',
    # 'web_enterprise',  # Removed - evaluate if truly needed
],
```

**File**: `selferp_partner_ledger_multi_currency/__manifest__.py`
```python
# BEFORE:
'depends': [
    'web_enterprise',
    'selferp_contract_settlement',
],

# AFTER:
'depends': [
    # 'web_enterprise',  # Removed - evaluate if truly needed
    'selferp_contract_settlement',
],
```

**File**: `selferp_l10n_ua_sale_print_form/__manifest__.py`
```python
# BEFORE:
'depends': [
    'sale',
    'web_enterprise',
    'selferp_l10n_ua_ext',
],

# AFTER:
'depends': [
    'sale',
    # 'web_enterprise',  # Removed - evaluate if truly needed
    'selferp_l10n_ua_ext',
],
```

### Phase 3: Create Compatibility Layer (2-3 hours)

#### Step 3.1: Create Stub Models Module

Create a new bridge module: `selferp_account_reports_compat`

**File**: `selferp_account_reports_compat/__init__.py`
```python
from . import models
```

**File**: `selferp_account_reports_compat/__manifest__.py`
```python
{
    'name': 'Account Reports Compatibility Layer',
    'version': '16.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Compatibility layer for account_reports enterprise module',
    'description': """
        Provides stub models and compatibility for modules that depend on
        account_reports enterprise module, allowing them to work with
        community accounting modules.
    """,
    'depends': [
        'om_account_accountant',
        'accounting_pdf_reports',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/account_report_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
```

**File**: `selferp_account_reports_compat/models/__init__.py`
```python
from . import account_report
from . import account_report_column
```

**File**: `selferp_account_reports_compat/models/account_report.py`
```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api

class AccountReport(models.Model):
    """
    Compatibility model for account.report (enterprise)
    This provides basic structure to maintain compatibility
    with modules expecting account_reports enterprise module
    """
    _name = 'account.report'
    _description = 'Account Report'
    _order = 'sequence, id'

    name = fields.Char(string='Report Name', required=True, translate=True)
    sequence = fields.Integer(default=10)
    root_report_id = fields.Many2one('account.report', string='Root Report')
    column_ids = fields.One2many('account.report.column', 'report_id', string='Columns')
    line_ids = fields.One2many('account.report.line', 'report_id', string='Lines')
    filter_partner = fields.Boolean(string='Filter Partners', default=False)
    filter_date = fields.Boolean(string='Filter Date', default=True)
    filter_account_type = fields.Boolean(string='Filter Account Type', default=False)
    search_template = fields.Char(string='Search Template')
    main_template = fields.Char(string='Main Template')
    
    def _get_model_info_from_id(self, line_id):
        """
        Compatibility method for parsing line IDs
        Returns tuple (model_name, record_id)
        """
        if isinstance(line_id, str):
            parts = line_id.split('_')
            if len(parts) >= 2:
                return (parts[0], int(parts[1]))
        return (None, None)


class AccountReportColumn(models.Model):
    """Compatibility model for account.report.column"""
    _name = 'account.report.column'
    _description = 'Account Report Column'
    _order = 'sequence, id'

    name = fields.Char(string='Column Name', required=True, translate=True)
    sequence = fields.Integer(default=10)
    report_id = fields.Many2one('account.report', string='Report', required=True, ondelete='cascade')
    expression_label = fields.Char(string='Expression Label')
    figure_type = fields.Selection([
        ('none', 'None'),
        ('monetary', 'Monetary'),
        ('integer', 'Integer'),
        ('float', 'Float'),
        ('percentage', 'Percentage'),
    ], string='Figure Type', default='monetary')


class AccountReportLine(models.Model):
    """Compatibility model for account.report.line"""
    _name = 'account.report.line'
    _description = 'Account Report Line'
    _order = 'sequence, id'

    name = fields.Char(string='Line Name', required=True, translate=True)
    sequence = fields.Integer(default=10)
    report_id = fields.Many2one('account.report', string='Report', required=True, ondelete='cascade')
    code = fields.Char(string='Code')
    expression_ids = fields.One2many('account.report.expression', 'line_id', string='Expressions')


class AccountReportExpression(models.Model):
    """Compatibility model for account.report.expression"""
    _name = 'account.report.expression'
    _description = 'Account Report Expression'

    label = fields.Char(string='Label', required=True)
    line_id = fields.Many2one('account.report.line', string='Line', required=True, ondelete='cascade')
    formula = fields.Char(string='Formula')
    engine = fields.Selection([
        ('domain', 'Domain'),
        ('external', 'External'),
        ('custom', 'Custom'),
    ], string='Engine', default='domain')
```

**File**: `selferp_account_reports_compat/security/ir.model.access.csv`
```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_account_report_user,account.report user,model_account_report,account.group_account_user,1,0,0,0
access_account_report_manager,account.report manager,model_account_report,account.group_account_manager,1,1,1,1
access_account_report_column_user,account.report.column user,model_account_report_column,account.group_account_user,1,0,0,0
access_account_report_column_manager,account.report.column manager,model_account_report_column,account.group_account_manager,1,1,1,1
access_account_report_line_user,account.report.line user,model_account_report_line,account.group_account_user,1,0,0,0
access_account_report_line_manager,account.report.line manager,model_account_report_line,account.group_account_manager,1,1,1,1
access_account_report_expression_user,account.report.expression user,model_account_report_expression,account.group_account_user,1,0,0,0
access_account_report_expression_manager,account.report.expression manager,model_account_report_expression,account.group_account_manager,1,1,1,1
```

**File**: `selferp_account_reports_compat/views/menu_views.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Create compatibility menu structure -->
    <menuitem id="account_reports_partners_reports_menu"
              name="Partner Reports"
              parent="accounting_pdf_reports.menu_financial_report"
              sequence="2"/>
              
    <menuitem id="account_reports_management_menu"
              name="Report Management"
              parent="accounting_pdf_reports.menu_financial_report"
              sequence="100"/>
</odoo>
```

**File**: `selferp_account_reports_compat/views/account_report_views.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="view_account_report_form" model="ir.ui.view">
        <field name="name">account.report.form</field>
        <field name="model">account.report</field>
        <field name="arch" type="xml">
            <form string="Account Report">
                <sheet>
                    <group>
                        <group>
                            <field name="name"/>
                            <field name="sequence"/>
                            <field name="root_report_id"/>
                        </group>
                        <group>
                            <field name="filter_partner"/>
                            <field name="filter_date"/>
                            <field name="filter_account_type"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Columns">
                            <field name="column_ids">
                                <tree editable="bottom">
                                    <field name="sequence" widget="handle"/>
                                    <field name="name"/>
                                    <field name="expression_label"/>
                                    <field name="figure_type"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
            </form>
        </field>
    </record>

    <record id="view_account_report_tree" model="ir.ui.view">
        <field name="name">account.report.tree</field>
        <field name="model">account.report</field>
        <field name="arch" type="xml">
            <list string="Account Reports">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
                <field name="root_report_id"/>
            </list>
        </field>
    </record>
</odoo>
```

#### Step 3.2: Update Existing Module Dependencies

Add compatibility layer to dependencies:

**Update all 4 module manifests to include**:
```python
'depends': [
    # ... other dependencies ...
    'selferp_account_reports_compat',  # Add this
],
```

### Phase 4: Template Adaptation (2-3 hours)

#### Step 4.1: Update Template Inheritance

**File**: `selferp_contract_settlement/data/partner_ledger.xml`

Current inheritance that needs checking:
- `account_reports.line_template_partner_ledger_report`

Options:
1. Create equivalent template in compatibility module
2. Replace with community template from `accounting_pdf_reports`
3. Make template standalone (no inheritance)

**Strategy**: Create equivalent templates in compatibility module

**File**: `selferp_account_reports_compat/views/report_templates.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Base line template for compatibility -->
    <template id="line_template">
        <t t-foreach="lines" t-as="line">
            <tr>
                <t t-call="selferp_account_reports_compat.line_template_content"/>
            </tr>
        </t>
    </template>

    <template id="line_template_content">
        <!-- Base content structure -->
    </template>
    
    <template id="line_template_partner_ledger_report">
        <!-- Partner ledger specific template -->
    </template>

    <template id="search_template">
        <div class="o_account_reports_filter">
            <!-- Search template compatibility -->
        </div>
    </template>

    <template id="search_template_extra_options">
        <div class="o_account_reports_extra_options">
            <!-- Extra options compatibility -->
        </div>
    </template>
</odoo>
```

#### Step 4.2: Update Menu References

**File**: `selferp_partner_ledger_multi_currency/views/account_menuitem.xml`

```xml
<!-- BEFORE -->
<menuitem id="account_report_partner_ledger_multi_currency_menu"
          name="Multi Currency Partner Ledger"
          parent="account_reports.account_reports_partners_reports_menu"
          .../>

<!-- AFTER -->
<menuitem id="account_report_partner_ledger_multi_currency_menu"
          name="Multi Currency Partner Ledger"
          parent="selferp_account_reports_compat.account_reports_partners_reports_menu"
          .../>
```

#### Step 4.3: Update Data Records

**File**: `selferp_l10n_ua_ext/data/partner_ledger.xml`

```xml
<!-- BEFORE -->
<record id="account_reports.partner_ledger_report" model="account.report">
    ...
</record>

<!-- AFTER -->
<!-- Check if this record needs to be created or updated in compat module -->
<record id="partner_ledger_report" model="account.report">
    ...
</record>
```

### Phase 5: JavaScript & Assets (1-2 hours)

#### Step 5.1: Evaluate JavaScript Dependencies

**File**: `selferp_l10n_ua_ext/static/src/js/account_reports.js`

Current code:
```javascript
const { accountReportsWidget, M2MFilters } = require('account_reports.account_report');
```

**Options**:
1. Remove if not critical functionality
2. Rewrite using standard Odoo widgets
3. Create simplified version in compatibility module

**Decision**: Evaluate what functionality this provides and decide based on criticality

#### Step 5.2: Update Asset Bundles

**File**: `selferp_contract_settlement/__manifest__.py`

```python
# BEFORE
'assets': {
    'account_reports.assets_financial_report': [
        'selferp_contract_settlement/static/src/scss/account_financial_report.scss',
    ],
    'web.assets_backend': [
        'selferp_contract_settlement/static/src/scss/account_financial_report.scss',
    ],
},

# AFTER
'assets': {
    # Remove account_reports.assets_financial_report bundle
    # Keep only standard bundles
    'web.assets_backend': [
        'selferp_contract_settlement/static/src/scss/account_financial_report.scss',
    ],
},
```

### Phase 6: Testing & Validation (2-3 hours)

#### Step 6.1: Update Tests

**File**: `selferp_contract_settlement/tests/test_account_partner_ledger.py`

```python
# BEFORE
from odoo.addons.account_reports.tests.common import TestAccountReportsCommon

class TestAccountPartnerLedger(TestAccountReportsCommon):
    ...

# AFTER
from odoo.tests.common import TransactionCase

class TestAccountPartnerLedger(TransactionCase):
    # Rewrite test setup without enterprise dependencies
    ...
```

#### Step 6.2: Create Test Checklist

- [ ] Module installation without errors
- [ ] All menus visible
- [ ] Partner ledger report generation
- [ ] Multi-currency functionality
- [ ] Contract settlement features
- [ ] Ukrainian localization features
- [ ] No missing view errors
- [ ] No missing model errors
- [ ] No JavaScript errors in browser console

#### Step 6.3: Validation Commands

```bash
# Install in test database
./odoo-bin -d test_db -i selferp_contract_settlement,selferp_l10n_ua_ext,selferp_partner_ledger_multi_currency --stop-after-init

# Check for errors
tail -f /var/log/odoo/odoo.log | grep -i error

# Run tests
./odoo-bin -d test_db --test-enable --test-tags selferp_contract_settlement --stop-after-init
```

---

## 5. Risk Mitigation

### 5.1 Identified Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Missing enterprise features | High | Medium | Create compatibility layer |
| JavaScript widget failures | Medium | High | Fallback to server-side rendering |
| Report format changes | Low | Medium | Adapt templates carefully |
| Data migration issues | High | Low | No data model changes expected |
| Performance degradation | Medium | Low | Monitor report generation times |

### 5.2 Rollback Plan

1. Keep backup of original modules
2. Document all changes in git commits
3. Test in isolated database first
4. Keep enterprise modules available (don't uninstall immediately)
5. Parallel run for 1-2 weeks

---

## 6. Implementation Checklist

### Pre-Migration
- [ ] Backup all modules
- [ ] Create test database
- [ ] Document current functionality
- [ ] Inventory all enterprise feature usage
- [ ] Review with stakeholders

### Migration
- [ ] Create compatibility module `selferp_account_reports_compat`
- [ ] Update all 4 module manifests
- [ ] Create stub models (account.report, etc.)
- [ ] Create compatibility templates
- [ ] Update menu references
- [ ] Update data records
- [ ] Handle JavaScript dependencies
- [ ] Update asset bundles
- [ ] Update tests

### Post-Migration
- [ ] Install in test database
- [ ] Run all tests
- [ ] Manual testing of all features
- [ ] Performance testing
- [ ] User acceptance testing
- [ ] Documentation updates
- [ ] Deploy to production
- [ ] Monitor for issues

---

## 7. Post-Migration Considerations

### 7.1 web_enterprise Dependency

The `web_enterprise` module is listed in all 4 modules but no Python imports were found. This suggests it may be:

1. **Optional UI enhancements**: Can likely be removed
2. **Implicit dependencies**: May be required by other modules in the stack
3. **Future features**: Planned but not yet implemented

**Recommendation**: 
- Remove from manifest initially
- Test thoroughly
- If issues arise, investigate specific features needed
- Consider creating minimal replacement if specific features are required

### 7.2 Long-term Maintenance

1. **Keep compatibility module updated**: As community modules evolve
2. **Monitor Odoo releases**: For API changes
3. **Consider contributing**: Submit improvements back to om_account_accountant
4. **Document customizations**: For future maintainers

### 7.3 Performance Optimization

1. **Monitor report generation**: Community modules use different architecture
2. **Optimize database queries**: May need tuning
3. **Cache strategies**: Implement if performance degrades
4. **Index optimization**: Add if needed for large datasets

---

## 8. Timeline

| Phase | Duration | Dependencies |
|-------|----------|--------------|
| Preparation | 1-2 hours | None |
| Dependency Updates | 30 min | Preparation complete |
| Compatibility Layer | 2-3 hours | Dependency updates done |
| Template Adaptation | 2-3 hours | Compatibility layer ready |
| JavaScript & Assets | 1-2 hours | Template adaptation done |
| Testing & Validation | 2-3 hours | All code changes done |
| **Total** | **8-13 hours** | - |

---

## 9. Success Criteria

✅ **Migration is successful if**:

1. All 4 modules install without errors
2. No dependencies on enterprise modules remain
3. Partner ledger reports generate correctly
4. Multi-currency functionality works
5. All existing features remain functional
6. No JavaScript console errors
7. Performance is acceptable
8. Tests pass (or are updated and pass)

---

## 10. Next Steps

1. **Review this plan** with technical team
2. **Get approval** from stakeholders
3. **Schedule migration** window
4. **Begin implementation** following Phase 1
5. **Document progress** as you proceed
6. **Test thoroughly** before production deployment

---

## Appendix A: File Modification Summary

### Files to Modify

1. `selferp_contract_settlement/__manifest__.py`
2. `selferp_l10n_ua_ext/__manifest__.py`
3. `selferp_partner_ledger_multi_currency/__manifest__.py`
4. `selferp_l10n_ua_sale_print_form/__manifest__.py`
5. `selferp_partner_ledger_multi_currency/views/account_menuitem.xml`
6. `selferp_contract_settlement/data/partner_ledger.xml`
7. `selferp_l10n_ua_ext/data/partner_ledger.xml`
8. `selferp_l10n_ua_ext/static/src/js/account_reports.js`
9. `selferp_contract_settlement/tests/test_account_partner_ledger.py`

### Files to Create

1. `selferp_account_reports_compat/` (entire module)
   - `__init__.py`
   - `__manifest__.py`
   - `models/__init__.py`
   - `models/account_report.py`
   - `security/ir.model.access.csv`
   - `views/menu_views.xml`
   - `views/account_report_views.xml`
   - `views/report_templates.xml`

---

## Appendix B: Reference Links

- [om_account_accountant GitHub](https://github.com/odoo-mates/odooapps)
- [Odoo Community Documentation](https://www.odoo.com/documentation/16.0/)
- [Account Reports Enterprise](https://www.odoo.com/documentation/16.0/applications/finance/accounting/reporting.html)

---

**Plan Version**: 1.0  
**Created**: 2025-10-15  
**Last Updated**: 2025-10-15  
**Author**: AI Migration Assistant  
**Status**: Ready for Review

