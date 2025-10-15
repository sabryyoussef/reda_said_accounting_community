# Test Cases - Selferp Modules Migration

## Document Information

**Project**: Enterprise to Community Migration  
**Version**: 16.0.1.1.1  
**Test Environment**: odoo16_test  
**Date Created**: 2025-10-15  
**Status**: Ready for UAT

---

## Table of Contents

1. [Test Case Overview](#test-case-overview)
2. [Test Environment Setup](#test-environment-setup)
3. [Partner Ledger Reports](#partner-ledger-reports)
4. [Multi-Currency Features](#multi-currency-features)
5. [Contract Settlement](#contract-settlement)
6. [Ukrainian Localization](#ukrainian-localization)
7. [Integration Tests](#integration-tests)
8. [Negative Tests](#negative-tests)
9. [Performance Tests](#performance-tests)
10. [Test Results Template](#test-results-template)

---

## Test Case Overview

### Purpose
Validate that all migrated modules function correctly in the community edition environment without enterprise dependencies.

### Scope
- ✅ Partner Ledger Report generation
- ✅ Multi-currency calculations
- ✅ Contract management and settlement
- ✅ Ukrainian localization features
- ✅ Integration between modules
- ✅ Report exports (PDF, Excel)

### Out of Scope
- ❌ Enterprise-specific bank reconciliation widget
- ❌ Advanced QWeb template customizations (commented out)
- ❌ Enterprise JavaScript filtering components

### Prerequisites
- All 6 modules installed successfully
- Test company configured
- Sample data available (partners, invoices, contracts)
- Multiple currencies configured
- Ukrainian localization enabled

---

## Test Environment Setup

### TC-SETUP-01: Verify Module Installation

**Priority**: Critical  
**Category**: Setup  
**Estimated Time**: 5 minutes

**Preconditions**:
- Odoo 16 installed
- Database initialized

**Test Steps**:
1. Navigate to Apps menu
2. Remove any filters
3. Search for "selferp"
4. Verify all modules are listed

**Expected Results**:
```
✓ selferp_account_reports_compat - Installed
✓ selferp_contract_settlement - Installed
✓ selferp_l10n_ua_ext - Installed
✓ selferp_l10n_ua_sale_print_form - Installed
✓ selferp_partner_ledger_multi_currency - Installed
✓ om_account_accountant - Installed
```

**Pass Criteria**: All 6 modules show "Installed" status

---

### TC-SETUP-02: Verify Menu Structure

**Priority**: High  
**Category**: Setup  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Navigate to Accounting menu
2. Go to Reporting submenu
3. Check for Partner Reports section

**Expected Results**:
- ✓ Partner Ledger menu item exists
- ✓ Partner Ledger Multi Currency menu item exists
- ✓ No "Menu not found" errors
- ✓ Menus are clickable

**Pass Criteria**: All expected menus accessible without errors

---

### TC-SETUP-03: Create Test Data

**Priority**: Critical  
**Category**: Setup  
**Estimated Time**: 15 minutes

**Test Steps**:
1. Create 3 test partners:
   - Partner A (USD currency)
   - Partner B (EUR currency)
   - Partner C (UAH currency - Ukrainian Hryvnia)
2. Create 2 test contracts:
   - Contract 1 for Partner A
   - Contract 2 for Partner B
3. Create test invoices:
   - 2 invoices for Partner A (1 paid, 1 open)
   - 2 invoices for Partner B (1 paid, 1 open)
   - 2 invoices for Partner C (both paid)
4. Create test payments for paid invoices

**Expected Results**:
- ✓ All partners created successfully
- ✓ All contracts created successfully
- ✓ All invoices created successfully
- ✓ All payments recorded successfully

**Pass Criteria**: Test data created without errors, data visible in respective views

---

## Partner Ledger Reports

### TC-PL-01: Generate Basic Partner Ledger Report

**Priority**: Critical  
**Category**: Reporting  
**Estimated Time**: 5 minutes

**Preconditions**:
- Test data created (TC-SETUP-03)

**Test Steps**:
1. Navigate to Accounting → Reporting → Partner Reports → Partner Ledger
2. Select date range: Current fiscal year
3. Leave all filters at default
4. Click "Generate Report" or refresh

**Expected Results**:
- ✓ Report generates without errors
- ✓ All partners with transactions are listed
- ✓ Debit and Credit columns display correctly
- ✓ Balance column shows correct calculations
- ✓ No Python errors in log
- ✓ No JavaScript console errors

**Pass Criteria**: Report displays with correct partner data and calculations

**Test Data**:
```
Partner A: 
  - Invoice 1: $1,000 (paid)
  - Invoice 2: $500 (open)
  - Expected Balance: $500 receivable

Partner B:
  - Invoice 1: €800 (paid)
  - Invoice 2: €300 (open)
  - Expected Balance: €300 receivable
```

---

### TC-PL-02: Filter Partner Ledger by Partner

**Priority**: High  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Preconditions**:
- TC-PL-01 passed

**Test Steps**:
1. Open Partner Ledger report
2. Click on Partner filter
3. Select only "Partner A"
4. Generate report

**Expected Results**:
- ✓ Report shows only Partner A transactions
- ✓ Partner B and C are not displayed
- ✓ Totals match Partner A's balance
- ✓ Filter indicator shows "1 partner selected"

**Pass Criteria**: Report correctly filters to show only selected partner

---

### TC-PL-03: Filter Partner Ledger by Date Range

**Priority**: High  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Partner Ledger report
2. Set date range: Last Month
3. Generate report
4. Change date range: Current Month
5. Generate report again

**Expected Results**:
- ✓ Report updates based on date filter
- ✓ Only transactions within date range shown
- ✓ Date filter displays correctly
- ✓ Totals recalculate for new date range

**Pass Criteria**: Date filtering works correctly, no transactions outside date range

---

### TC-PL-04: Filter by Account Type

**Priority**: Medium  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Partner Ledger report
2. Click Account Type filter
3. Select "Receivable"
4. Generate report
5. Change to "Payable"
6. Generate report

**Expected Results**:
- ✓ Receivable filter shows only AR accounts
- ✓ Payable filter shows only AP accounts
- ✓ Totals match filtered account type
- ✓ Filter switches without errors

**Pass Criteria**: Account type filter works correctly

---

### TC-PL-05: Filter by Journals

**Priority**: Medium  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Partner Ledger report
2. Click Journals filter
3. Select specific journal (e.g., "Customer Invoices")
4. Generate report

**Expected Results**:
- ✓ Only entries from selected journal shown
- ✓ Journal code displayed in JRNL column
- ✓ Other journals excluded
- ✓ Totals accurate for filtered journal

**Pass Criteria**: Journal filter correctly limits displayed transactions

---

### TC-PL-06: Export Partner Ledger to PDF

**Priority**: High  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Generate Partner Ledger report
2. Click Print/Export button
3. Select "Export to PDF"
4. Wait for PDF generation
5. Open downloaded PDF

**Expected Results**:
- ✓ PDF generates without errors
- ✓ PDF contains all visible report data
- ✓ Formatting is readable
- ✓ Company header displays
- ✓ All columns present in PDF
- ✓ Totals match screen report

**Pass Criteria**: PDF exports successfully with accurate data

---

### TC-PL-07: Export Partner Ledger to Excel

**Priority**: Medium  
**Category**: Reporting  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Generate Partner Ledger report
2. Click Print/Export button
3. Select "Export to Excel" (if available)
4. Open downloaded Excel file

**Expected Results**:
- ✓ Excel file downloads successfully
- ✓ Data is in tabular format
- ✓ All columns included
- ✓ Formulas work correctly (if any)
- ✓ Data matches screen report

**Pass Criteria**: Excel export works correctly (or gracefully indicates not available)

**Note**: Excel export may not be available in community edition - verify behavior

---

## Multi-Currency Features

### TC-MC-01: View Multi-Currency Partner Ledger

**Priority**: Critical  
**Category**: Multi-Currency  
**Estimated Time**: 5 minutes

**Preconditions**:
- Multi-currency transactions exist
- TC-SETUP-03 completed

**Test Steps**:
1. Navigate to Partner Ledger Multi Currency report
2. Select all partners
3. Generate report

**Expected Results**:
- ✓ Report displays transactions in original currencies
- ✓ USD, EUR, and UAH amounts shown separately
- ✓ Currency symbols/codes displayed correctly
- ✓ Exchange rates applied where needed
- ✓ Running balance per currency maintained

**Pass Criteria**: Multi-currency amounts display correctly in their original currencies

**Test Data**:
```
Expected Display:
Partner A:
  - Debit: $1,000 | Credit: $1,000 | Balance: $500
Partner B:
  - Debit: €800 | Credit: €800 | Balance: €300
Partner C:
  - Debit: ₴10,000 | Credit: ₴10,000 | Balance: ₴0
```

---

### TC-MC-02: Multi-Currency Balance Calculation

**Priority**: Critical  
**Category**: Multi-Currency  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Create invoice for $100 USD
2. Create payment for €80 EUR (using exchange rate)
3. Open Partner Ledger Multi Currency
4. Verify balance calculation

**Expected Results**:
- ✓ Both currencies shown separately
- ✓ Exchange rate applied correctly
- ✓ Balance in each currency accurate
- ✓ No currency mixing errors

**Pass Criteria**: Balances calculated correctly per currency

---

### TC-MC-03: Currency Exchange Rate Display

**Priority**: Medium  
**Category**: Multi-Currency  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open transaction with foreign currency
2. Check exchange rate information
3. Verify conversion to company currency

**Expected Results**:
- ✓ Exchange rate displayed (if applicable)
- ✓ Company currency equivalent shown
- ✓ Rate source/date visible
- ✓ Conversion mathematically correct

**Pass Criteria**: Exchange rates display and calculate correctly

---

### TC-MC-04: Filter by Currency

**Priority**: Medium  
**Category**: Multi-Currency  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Multi-Currency Partner Ledger
2. Apply currency filter (USD only)
3. Generate report
4. Change to EUR
5. Generate report

**Expected Results**:
- ✓ USD filter shows only USD transactions
- ✓ EUR filter shows only EUR transactions
- ✓ Amounts in correct currency
- ✓ Totals match filtered currency

**Pass Criteria**: Currency filtering works correctly

---

## Contract Settlement

### TC-CS-01: Create Contract

**Priority**: Critical  
**Category**: Contracts  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Navigate to Contracts menu
2. Click Create
3. Fill in contract details:
   - Partner: Partner A
   - Contract Number: TEST-001
   - Start Date: Today
   - End Date: +1 year
4. Save contract

**Expected Results**:
- ✓ Contract created successfully
- ✓ Contract number saved
- ✓ Partner linked correctly
- ✓ Dates validated
- ✓ Status shows as Draft or Active

**Pass Criteria**: Contract creation completes without errors

---

### TC-CS-02: Link Invoice to Contract

**Priority**: Critical  
**Category**: Contracts  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Create new customer invoice
2. Select Partner A
3. Look for Contract field
4. Select Contract TEST-001
5. Add invoice line items
6. Validate and post invoice

**Expected Results**:
- ✓ Contract field visible on invoice
- ✓ Contract TEST-001 selectable
- ✓ Invoice saves with contract link
- ✓ Contract reference shown on invoice

**Pass Criteria**: Invoice successfully linked to contract

---

### TC-CS-03: View Contract Settlement Report

**Priority**: High  
**Category**: Contracts  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Navigate to Contract Settlement Report
2. Select Contract TEST-001
3. Select date range covering invoices
4. Generate report

**Expected Results**:
- ✓ Report shows contract details
- ✓ All invoices linked to contract listed
- ✓ Amounts totaled correctly
- ✓ Payment status shown
- ✓ Outstanding balance calculated

**Pass Criteria**: Contract settlement report displays accurate financial summary

---

### TC-CS-04: Contract in Partner Ledger

**Priority**: Medium  
**Category**: Contracts  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Partner Ledger report
2. Find Partner A transactions
3. Look for contract reference in line items

**Expected Results**:
- ✓ Contract number visible (if template enabled)
- ✓ Transaction links to contract
- ✓ Contract filter available (if enabled)

**Pass Criteria**: Contract information visible in partner ledger

**Note**: Some contract features may be limited due to commented templates

---

### TC-CS-05: Sale Order with Contract

**Priority**: Medium  
**Category**: Contracts  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Create Sale Order
2. Select Partner A
3. Link to Contract TEST-001
4. Add order lines
5. Confirm sale order
6. Create invoice from sale order

**Expected Results**:
- ✓ Contract linkable from sale order
- ✓ Contract carries over to invoice
- ✓ Invoice references contract
- ✓ Settlement tracking updated

**Pass Criteria**: Contract propagates through sales workflow

---

### TC-CS-06: Purchase Order with Contract

**Priority**: Medium  
**Category**: Contracts  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Create Purchase Order
2. Select vendor partner
3. Link to existing contract
4. Add purchase lines
5. Confirm purchase order
6. Create vendor bill

**Expected Results**:
- ✓ Contract linkable from purchase order
- ✓ Contract carries over to vendor bill
- ✓ Bill references contract
- ✓ Payable tracking includes contract

**Pass Criteria**: Contract works with purchase workflow

---

## Ukrainian Localization

### TC-UA-01: Ukrainian Partner Configuration

**Priority**: High  
**Category**: Localization  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Create/Edit Partner C
2. Set Country: Ukraine
3. Set Currency: UAH
4. Configure Ukrainian-specific fields (if any)
5. Save partner

**Expected Results**:
- ✓ Ukraine country selectable
- ✓ UAH currency available
- ✓ Ukrainian fields present
- ✓ Partner saves correctly

**Pass Criteria**: Ukrainian partner configuration works

---

### TC-UA-02: Ukrainian Fiscal Position

**Priority**: Medium  
**Category**: Localization  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Navigate to Accounting → Configuration → Fiscal Positions
2. Check for Ukrainian fiscal positions
3. Create invoice for Ukrainian partner
4. Verify fiscal position auto-applied

**Expected Results**:
- ✓ Ukrainian fiscal positions available
- ✓ Automatic fiscal position detection works
- ✓ Tax calculations correct for Ukraine
- ✓ Fiscal position shown on invoice

**Pass Criteria**: Fiscal positions work correctly for Ukrainian partners

---

### TC-UA-03: Ukrainian Report Templates

**Priority**: Medium  
**Category**: Localization  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Generate Partner Ledger for Ukrainian partner
2. Check for Ukrainian-specific formatting
3. Verify search template extras (if enabled)
4. Check account type filters for Ukraine

**Expected Results**:
- ✓ Ukrainian customizations present (where enabled)
- ✓ UAH currency formatted correctly
- ✓ Partner ledger search template works
- ✓ Extra filter options available

**Pass Criteria**: Ukrainian localization features functional

**Note**: Some template features may be limited due to compatibility mode

---

### TC-UA-04: Ukrainian Sales Print Form

**Priority**: Medium  
**Category**: Localization  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Create sale order for Ukrainian customer
2. Print sale order
3. Check for Ukrainian-specific formatting
4. Verify language and layout

**Expected Results**:
- ✓ Ukrainian print template loads
- ✓ Layout appropriate for Ukraine
- ✓ Currency and amounts formatted correctly
- ✓ PDF generates successfully

**Pass Criteria**: Ukrainian sales forms print correctly

---

## Integration Tests

### TC-INT-01: End-to-End Sales Flow with Multi-Currency Contract

**Priority**: Critical  
**Category**: Integration  
**Estimated Time**: 15 minutes

**Test Steps**:
1. Create contract for Partner B (EUR)
2. Create sale order linked to contract
3. Add products worth €500
4. Confirm sale order
5. Create invoice from sale order
6. Register payment in EUR
7. View Partner Ledger Multi-Currency
8. View Contract Settlement Report

**Expected Results**:
- ✓ Contract created in EUR
- ✓ Sale order links to contract
- ✓ Invoice shows contract and EUR amount
- ✓ Payment recorded in EUR
- ✓ Partner Ledger shows EUR balance = 0
- ✓ Contract settlement shows paid status
- ✓ All amounts in EUR throughout

**Pass Criteria**: Complete flow works without errors, data consistent across all reports

---

### TC-INT-02: Multi-Partner, Multi-Currency, Multi-Contract Scenario

**Priority**: High  
**Category**: Integration  
**Estimated Time**: 20 minutes

**Test Steps**:
1. Create 3 contracts:
   - Contract USD-001 for Partner A
   - Contract EUR-001 for Partner B
   - Contract UAH-001 for Partner C
2. Create 2 invoices per contract
3. Pay 50% of invoices
4. Generate Partner Ledger Multi-Currency
5. Generate Contract Settlement for each
6. Filter reports by various criteria

**Expected Results**:
- ✓ All 3 contracts created
- ✓ 6 invoices created correctly
- ✓ Payments allocated correctly
- ✓ Partner Ledger shows 3 partners with balances
- ✓ Each currency shown separately
- ✓ Contract settlements accurate
- ✓ Filters work across all data

**Pass Criteria**: Complex multi-entity scenario processes correctly

---

### TC-INT-03: Reporting Consistency Check

**Priority**: High  
**Category**: Integration  
**Estimated Time**: 10 minutes

**Test Steps**:
1. Generate Partner Ledger (standard)
2. Note Partner A balance
3. Generate Partner Ledger Multi-Currency
4. Note Partner A balance
5. Open Partner A's account directly
6. Check balance in partner form
7. Run Aged Receivables report
8. Compare all balances

**Expected Results**:
- ✓ All reports show same balance for Partner A
- ✓ No discrepancies between reports
- ✓ Multi-currency matches single currency (for same currency)
- ✓ Partner form balance matches reports

**Pass Criteria**: All balance reports are consistent

---

### TC-INT-04: Module Dependencies

**Priority**: Critical  
**Category**: Integration  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Check module dependency graph
2. Verify no enterprise modules loaded
3. Check for any missing dependency warnings
4. Review installed module list

**Expected Results**:
- ✓ No account_reports (enterprise) listed
- ✓ No account_accountant (enterprise) listed
- ✓ om_account_accountant (community) installed
- ✓ selferp_account_reports_compat installed
- ✓ No dependency errors
- ✓ All selferp modules depend on community modules only

**Pass Criteria**: No enterprise dependencies present

---

## Negative Tests

### TC-NEG-01: Invalid Date Range

**Priority**: Medium  
**Category**: Error Handling  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Open Partner Ledger
2. Set Start Date > End Date
3. Try to generate report

**Expected Results**:
- ✓ User-friendly error message
- ✓ Report doesn't generate with invalid dates
- ✓ No system crash
- ✓ Ability to correct and retry

**Pass Criteria**: Graceful error handling for invalid dates

---

### TC-NEG-02: Empty Report

**Priority**: Low  
**Category**: Error Handling  
**Estimated Time**: 2 minutes

**Test Steps**:
1. Filter Partner Ledger to partner with no transactions
2. Generate report

**Expected Results**:
- ✓ Report generates (no error)
- ✓ Shows "No data available" message
- ✓ No broken layout
- ✓ Filters still functional

**Pass Criteria**: Empty reports handled gracefully

---

### TC-NEG-03: Missing Currency Exchange Rate

**Priority**: Medium  
**Category**: Error Handling  
**Estimated Time**: 5 minutes

**Test Steps**:
1. Ensure no exchange rate for exotic currency
2. Try to create invoice in that currency
3. Check error handling

**Expected Results**:
- ✓ Clear error message about missing rate
- ✓ Suggestion to configure rate
- ✓ Transaction doesn't complete with bad data
- ✓ System remains stable

**Pass Criteria**: Missing exchange rates handled properly

---

### TC-NEG-04: Delete Partner with Transactions

**Priority**: Medium  
**Category**: Error Handling  
**Estimated Time**: 3 minutes

**Test Steps**:
1. Try to delete partner with invoices
2. Try to delete partner with contracts
3. Observe system behavior

**Expected Results**:
- ✓ System prevents deletion
- ✓ Error message explains why
- ✓ Suggests archiving instead
- ✓ Data integrity maintained

**Pass Criteria**: Cannot delete partners with dependent data

---

### TC-NEG-05: Access Control

**Priority**: High  
**Category**: Security  
**Estimated Time**: 10 minutes

**Test Steps**:
1. Create user with limited accounting rights
2. Login as limited user
3. Try to access Partner Ledger
4. Try to create contracts
5. Try to modify configurations

**Expected Results**:
- ✓ Limited user can view assigned reports
- ✓ Cannot access restricted features
- ✓ Clear "access denied" messages
- ✓ No security bypasses
- ✓ Security rules from ir.model.access.csv enforced

**Pass Criteria**: Access control working correctly

---

## Performance Tests

### TC-PERF-01: Large Dataset Report Generation

**Priority**: Medium  
**Category**: Performance  
**Estimated Time**: 10 minutes

**Test Steps**:
1. Create 100+ partners
2. Create 1000+ invoice lines
3. Generate Partner Ledger
4. Measure response time

**Expected Results**:
- ✓ Report generates in < 30 seconds
- ✓ No timeout errors
- ✓ No memory issues
- ✓ Pagination works (if applicable)

**Pass Criteria**: Large reports generate within acceptable time

---

### TC-PERF-02: Concurrent User Access

**Priority**: Low  
**Category**: Performance  
**Estimated Time**: 15 minutes

**Test Steps**:
1. Have 5 users simultaneously generate Partner Ledger
2. Monitor system performance
3. Check for conflicts or errors

**Expected Results**:
- ✓ All users get their reports
- ✓ No data mixing between users
- ✓ Response time acceptable
- ✓ No database locks

**Pass Criteria**: System handles concurrent access well

---

### TC-PERF-03: Memory Usage

**Priority**: Low  
**Category**: Performance  
**Estimated Time**: 10 minutes

**Test Steps**:
1. Monitor system memory before tests
2. Generate multiple large reports
3. Export to PDF multiple times
4. Monitor memory usage
5. Check for memory leaks

**Expected Results**:
- ✓ Memory usage reasonable
- ✓ Memory released after operations
- ✓ No continuous memory growth
- ✓ System remains responsive

**Pass Criteria**: No significant memory leaks detected

---

## Test Results Template

### Test Execution Log

| Test ID | Test Name | Date | Tester | Result | Duration | Notes |
|---------|-----------|------|--------|--------|----------|-------|
| TC-SETUP-01 | Verify Module Installation | | | | | |
| TC-SETUP-02 | Verify Menu Structure | | | | | |
| TC-SETUP-03 | Create Test Data | | | | | |
| TC-PL-01 | Generate Basic Partner Ledger | | | | | |
| TC-PL-02 | Filter by Partner | | | | | |
| TC-PL-03 | Filter by Date Range | | | | | |
| TC-PL-04 | Filter by Account Type | | | | | |
| TC-PL-05 | Filter by Journals | | | | | |
| TC-PL-06 | Export to PDF | | | | | |
| TC-PL-07 | Export to Excel | | | | | |
| TC-MC-01 | Multi-Currency Partner Ledger | | | | | |
| TC-MC-02 | Multi-Currency Balance | | | | | |
| TC-MC-03 | Exchange Rate Display | | | | | |
| TC-MC-04 | Filter by Currency | | | | | |
| TC-CS-01 | Create Contract | | | | | |
| TC-CS-02 | Link Invoice to Contract | | | | | |
| TC-CS-03 | Contract Settlement Report | | | | | |
| TC-CS-04 | Contract in Partner Ledger | | | | | |
| TC-CS-05 | Sale Order with Contract | | | | | |
| TC-CS-06 | Purchase Order with Contract | | | | | |
| TC-UA-01 | Ukrainian Partner Config | | | | | |
| TC-UA-02 | Ukrainian Fiscal Position | | | | | |
| TC-UA-03 | Ukrainian Report Templates | | | | | |
| TC-UA-04 | Ukrainian Sales Print Form | | | | | |
| TC-INT-01 | End-to-End Sales Flow | | | | | |
| TC-INT-02 | Multi-Entity Scenario | | | | | |
| TC-INT-03 | Reporting Consistency | | | | | |
| TC-INT-04 | Module Dependencies | | | | | |
| TC-NEG-01 | Invalid Date Range | | | | | |
| TC-NEG-02 | Empty Report | | | | | |
| TC-NEG-03 | Missing Exchange Rate | | | | | |
| TC-NEG-04 | Delete Partner | | | | | |
| TC-NEG-05 | Access Control | | | | | |
| TC-PERF-01 | Large Dataset | | | | | |
| TC-PERF-02 | Concurrent Users | | | | | |
| TC-PERF-03 | Memory Usage | | | | | |

### Result Legend
- ✅ **PASS**: Test passed completely
- ⚠️ **PASS WITH NOTES**: Test passed but with minor issues (document in notes)
- ❌ **FAIL**: Test failed (document failure in notes)
- ⏭️ **SKIP**: Test skipped (document reason)
- 🔄 **RETEST**: Test needs to be re-executed

---

## Test Summary Report Template

**Project**: Selferp Migration to Community  
**Test Date**: _______________  
**Tested By**: _______________  
**Environment**: odoo16_test  

### Summary Statistics

- **Total Test Cases**: 39
- **Executed**: _____
- **Passed**: _____
- **Failed**: _____
- **Skipped**: _____
- **Pass Rate**: _____%

### Critical Issues Found

| Issue ID | Severity | Description | Test Case | Status |
|----------|----------|-------------|-----------|--------|
| | | | | |

### Known Limitations Verified

- ✓ QWeb template customizations disabled (TC-CS-04 limited)
- ✓ Bank reconciliation widget not available (expected)
- ✓ Enterprise JavaScript components disabled (expected)

### Recommendations

1. _______________________________________________
2. _______________________________________________
3. _______________________________________________

### Sign-Off

**QA Lead**: _______________ Date: _______  
**Project Manager**: _______________ Date: _______  
**Business Owner**: _______________ Date: _______

---

## Notes for Testers

### Important Considerations

1. **Community vs Enterprise**: Some features from enterprise may not be available - this is expected
2. **Template Limitations**: Some QWeb customizations are disabled - basic functionality should still work
3. **JavaScript Features**: Advanced filtering UI may not be available - use standard filters
4. **Bank Reconciliation**: Enterprise widget features not available in community edition

### What to Watch For

- ✓ No enterprise dependency errors
- ✓ Reports generate without crashes
- ✓ Multi-currency calculations accurate
- ✓ Contracts link properly to transactions
- ✓ Ukrainian localization features work
- ✓ Data consistency across reports

### Reporting Issues

When reporting issues, include:
- Test case ID
- Steps to reproduce
- Expected vs actual result
- Screenshots if applicable
- Error messages from log
- Browser console errors (F12)

### Getting Help

- Check `/media/sabry3/sabry_backup/reda_said/MIGRATION_COMPLETE.md` for known limitations
- Review `/media/sabry3/sabry_backup/reda_said/project_plan/MIGRATION_PLAN.md` for technical details
- Odoo server logs: Check Odoo log file for Python errors
- Browser console: Press F12 to see JavaScript errors

---

**Document Version**: 1.0  
**Last Updated**: 2025-10-15  
**Status**: Ready for UAT

