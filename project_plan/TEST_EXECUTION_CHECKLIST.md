# Test Execution Checklist - Quick Reference

**Project**: Selferp Migration UAT  
**Tester**: _______________  
**Date**: _______________  
**Environment**: odoo16_test

---

## Pre-Test Setup ✓

- [ ] All 6 modules installed and showing "Installed" status
- [ ] Test company configured  
- [ ] Multi-currency enabled (USD, EUR, UAH)
- [ ] Created test partners (A, B, C)
- [ ] Created test contracts (2 minimum)
- [ ] Created test invoices (6 minimum: 2 per partner)
- [ ] Recorded test payments (3 paid invoices)
- [ ] Browser: Chrome/Firefox (latest version)
- [ ] No ad blockers or extensions interfering
- [ ] Good internet connection

**Setup Complete**: [ ] Yes  **Time**: _____ minutes

---

## Critical Tests (Must Pass) 🔴

### Module Installation
- [ ] TC-SETUP-01: All 6 modules show "Installed"
- [ ] TC-SETUP-02: All menus accessible without errors

### Basic Partner Ledger
- [ ] TC-PL-01: Generate basic partner ledger report
- [ ] TC-PL-02: Filter by partner works
- [ ] TC-PL-03: Filter by date range works
- [ ] TC-PL-06: Export to PDF successful

### Multi-Currency
- [ ] TC-MC-01: Multi-currency ledger displays all currencies
- [ ] TC-MC-02: Balance calculations correct per currency

### Contracts
- [ ] TC-CS-01: Create contract successfully
- [ ] TC-CS-02: Link invoice to contract

### Integration
- [ ] TC-INT-01: Full sales flow with contract works end-to-end
- [ ] TC-INT-04: NO enterprise dependencies present

**Critical Tests Passed**: ___/10  **MUST BE 10/10 TO PROCEED**

---

## High Priority Tests (Should Pass) 🟡

### Reporting
- [ ] TC-PL-04: Filter by account type
- [ ] TC-PL-05: Filter by journals
- [ ] TC-MC-03: Exchange rates display correctly
- [ ] TC-MC-04: Currency filter works

### Contracts  
- [ ] TC-CS-03: Contract settlement report generates
- [ ] TC-CS-05: Sale order with contract works

### Ukrainian Localization
- [ ] TC-UA-01: Ukrainian partner configuration
- [ ] TC-UA-02: Fiscal positions work
- [ ] TC-UA-04: Ukrainian print forms work

### Integration
- [ ] TC-INT-02: Multi-entity scenario works
- [ ] TC-INT-03: All reports show consistent balances

### Error Handling
- [ ] TC-NEG-01: Invalid dates handled gracefully
- [ ] TC-NEG-05: Access control enforced

**High Priority Passed**: ___/13

---

## Medium Priority Tests (Nice to Have) 🟢

### Additional Features
- [ ] TC-PL-07: Export to Excel (may not be available)
- [ ] TC-CS-04: Contract visible in partner ledger
- [ ] TC-CS-06: Purchase order with contract
- [ ] TC-UA-03: Ukrainian report templates

### Error Handling
- [ ] TC-NEG-02: Empty reports handled
- [ ] TC-NEG-03: Missing exchange rates handled
- [ ] TC-NEG-04: Cannot delete partners with data

### Performance
- [ ] TC-PERF-01: Large datasets perform acceptably

**Medium Priority Passed**: ___/8

---

## Quick Smoke Test (5 Minutes) ⚡

Use this for quick validation:

1. [ ] Login successful
2. [ ] Apps menu shows all 6 modules installed
3. [ ] Accounting → Reporting → Partner Ledger opens
4. [ ] Generate report - shows data without errors
5. [ ] Export to PDF - downloads successfully
6. [ ] No JavaScript errors in console (F12)
7. [ ] No Python errors in Odoo log

**Smoke Test**: [ ] PASS [ ] FAIL

---

## Test Results Summary

### By Priority
- **Critical** (🔴): ___/10 passed (Required: 10/10)
- **High** (🟡): ___/13 passed (Target: 11/13)
- **Medium** (🟢): ___/8 passed (Target: 6/8)

### Overall
- **Total Executed**: ___/39
- **Total Passed**: ___
- **Pass Rate**: ___%

### Decision
- [ ] ✅ **APPROVED FOR PRODUCTION** (Critical: 10/10, High: ≥11, Medium: ≥6)
- [ ] ⚠️ **APPROVED WITH RESERVATIONS** (Critical: 10/10, some high/medium failures)
- [ ] ❌ **NOT APPROVED** (Any critical failures)

---

## Issues Found

| # | Severity | Description | Test Case |
|---|----------|-------------|-----------|
| 1 | | | |
| 2 | | | |
| 3 | | | |

**Critical Issues**: ___  
**High Issues**: ___  
**Medium Issues**: ___  
**Low Issues**: ___

---

## Known Acceptable Limitations ✓

These are EXPECTED and should NOT be marked as failures:

- ✓ Some QWeb template customizations disabled (TC-CS-04 may be limited)
- ✓ Bank reconciliation widget not available (enterprise feature)
- ✓ Enterprise JavaScript filtering not available (basic filters work)
- ✓ Excel export may not be available (PDF works)
- ✓ "Open Contract" link may not appear in ledger (template disabled)

---

## Sign-Off

**Tester**: _______________ Date: _______ Result: [ ] Pass [ ] Fail

**Comments**:
________________________________________________________________________
________________________________________________________________________
________________________________________________________________________

---

## Quick Command Reference

### Check Installed Modules
```
Apps → Remove filters → Search "selferp"
```

### Generate Partner Ledger
```
Accounting → Reporting → Partner Reports → Partner Ledger
```

### Create Test Invoice
```
Accounting → Customers → Invoices → Create
```

### Create Test Contract
```
Accounting → Contracts → Create
(or wherever contracts menu is located)
```

### Check Odoo Logs
```bash
# On server
tail -f /var/log/odoo/odoo-server.log
# Or check Odoo settings → Technical → Logging
```

### Check Browser Console
```
Press F12 → Console tab
Look for red error messages
```

---

## Test Data Quick Reference

### Test Partners
- **Partner A**: USD currency, 2 invoices ($1,000 paid, $500 open), Contract TEST-001
- **Partner B**: EUR currency, 2 invoices (€800 paid, €300 open), Contract TEST-002  
- **Partner C**: UAH currency, 2 invoices (both paid), Ukrainian localization

### Expected Balances
- Partner A: $500 receivable
- Partner B: €300 receivable
- Partner C: ₴0 (all paid)

### Test Contracts
- **TEST-001**: Partner A, USD, Active
- **TEST-002**: Partner B, EUR, Active

---

**Print this checklist and fill it out during testing!**

**For detailed test steps, see**: `TEST_CASES.md`

