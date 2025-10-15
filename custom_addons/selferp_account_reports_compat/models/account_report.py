# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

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
    code = fields.Char(string='Code')
    description = fields.Text(string='Description')
    sequence = fields.Integer(default=10)
    root_report_id = fields.Many2one('account.report', string='Root Report')
    column_ids = fields.One2many('account.report.column', 'report_id', string='Columns')
    line_ids = fields.One2many('account.report.line', 'report_id', string='Lines')
    
    # Filter fields used by enterprise reports
    filter_partner = fields.Boolean(string='Filter Partners', default=False)
    filter_date = fields.Boolean(string='Filter Date', default=True)
    filter_date_range = fields.Boolean(string='Filter Date Range', default=False)
    filter_account_type = fields.Boolean(string='Filter Account Type', default=False)
    filter_journals = fields.Boolean(string='Filter Journals', default=False)
    filter_multi_company = fields.Char(string='Filter Multi Company')  # Can be 'selector', 'disabled', etc.
    filter_show_draft = fields.Boolean(string='Show Draft Entries', default=True)
    filter_unreconciled = fields.Boolean(string='Filter Unreconciled', default=False)
    filter_unfold_all = fields.Boolean(string='Unfold All', default=False)
    filter_period_comparison = fields.Boolean(string='Period Comparison', default=False)
    filter_growth_comparison = fields.Boolean(string='Growth Comparison', default=False)
    filter_hierarchy = fields.Char(string='Hierarchy Filter')  # Can be 'never', 'always', etc.
    filter_accounts = fields.Boolean(string='Filter Accounts', default=False)
    filter_analytic = fields.Boolean(string='Filter Analytic', default=False)
    filter_fiscal_position = fields.Boolean(string='Filter Fiscal Position', default=False)
    
    # Additional enterprise fields
    default_opening_date_filter = fields.Char(string='Default Opening Date Filter')
    search_bar = fields.Boolean(string='Search Bar', default=False)
    load_more_limit = fields.Integer(string='Load More Limit', default=80)
    custom_handler_model_id = fields.Many2one('ir.model', string='Custom Handler Model')
    
    # Template fields
    search_template = fields.Char(string='Search Template')
    main_template = fields.Char(string='Main Template')
    line_template = fields.Char(string='Line Template')

    @api.model
    def _get_model_info_from_id(self, line_id):
        """
        Compatibility method for parsing line IDs
        Enterprise uses format like 'partner_123' or 'res_currency_45'
        Returns tuple (model_name, record_id)
        """
        if isinstance(line_id, str):
            # Handle string IDs like 'partner_123' or 'res_currency_45'
            parts = line_id.split('_')
            if len(parts) >= 2:
                try:
                    # Last part should be numeric ID
                    record_id = int(parts[-1])
                    # Everything before last underscore is model name
                    model_name = '_'.join(parts[:-1])
                    return (model_name, record_id)
                except (ValueError, IndexError):
                    pass
        elif isinstance(line_id, int):
            # Direct integer ID - return as is
            return (None, line_id)
        
        return (None, None)


class AccountReportColumn(models.Model):
    """Compatibility model for account.report.column"""
    _name = 'account.report.column'
    _description = 'Account Report Column'
    _order = 'sequence, id'

    name = fields.Char(string='Column Name', required=True, translate=True)
    code = fields.Char(string='Code')
    sequence = fields.Integer(default=10)
    expression_label = fields.Char(string='Expression Label')
    figure_type = fields.Selection([
        ('none', 'None'),
        ('monetary', 'Monetary'),
        ('integer', 'Integer'),
        ('float', 'Float'),
        ('percentage', 'Percentage'),
    ], string='Figure Type', default='monetary')
    blank_if_zero = fields.Boolean(string='Blank if Zero', default=False)
    expression_ids = fields.One2many('account.report.expression', 'column_id', string='Expressions')
    report_id = fields.Many2one('account.report', string='Report', required=True, ondelete='cascade')


class AccountReportLine(models.Model):
    """Compatibility model for account.report.line"""
    _name = 'account.report.line'
    _description = 'Account Report Line'
    _order = 'sequence, id'

    name = fields.Char(string='Line Name', required=True, translate=True)
    code = fields.Char(string='Code')
    sequence = fields.Integer(string='Sequence', default=10)
    expression_ids = fields.One2many('account.report.expression', 'line_id', string='Expressions')
    report_id = fields.Many2one('account.report', string='Report', required=True, ondelete='cascade')


class AccountReportExpression(models.Model):
    """Compatibility model for account.report.expression"""
    _name = 'account.report.expression'
    _description = 'Account Report Expression'

    label = fields.Char(string='Label', required=True)
    name = fields.Char(string='Expression Name')  # Keep for compatibility
    formula = fields.Char(string='Formula')
    engine = fields.Selection([
        ('domain', 'Domain'),
        ('external', 'External'),
        ('custom', 'Custom'),
    ], string='Engine', default='domain')
    column_id = fields.Many2one('account.report.column', string='Column', ondelete='cascade')
    line_id = fields.Many2one('account.report.line', string='Line', ondelete='cascade')
    report_line_id = fields.Many2one('account.report.line', string='Report Line', ondelete='cascade')


class AccountReportExternalValue(models.Model):
    """Compatibility model for account.report.external.value (enterprise)"""
    _name = 'account.report.external.value'
    _description = 'Account Report External Value'

    name = fields.Char(string='Name', required=True)
    value = fields.Float(string='Value')
    date = fields.Date(string='Date')
    target_report_expression_id = fields.Many2one('account.report.expression', string='Target Expression')
    target_report_line_id = fields.Many2one(
        'account.report.line',
        string='Target Report Line',
        related='target_report_expression_id.report_line_id',
        store=True
    )
    foreign_vat_fiscal_position_id = fields.Many2one('account.fiscal.position', string='Fiscal Position')
    carryover_origin_expression_id = fields.Many2one('account.report.expression', string='Carryover Origin')
    carryover_origin_report_line_id = fields.Many2one(
        'account.report.line',
        string='Carryover Origin Line',
        related='carryover_origin_expression_id.report_line_id',
        store=True
    )


class AccountReportCustomHandler(models.AbstractModel):
    """Base custom handler model for reports"""
    _name = 'account.report.custom.handler'
    _description = 'Account Report Custom Handler'

    def _custom_options_initializer(self, report, options, previous_options=None):
        """Initialize custom options - to be overridden by specific handlers"""
        return options


class AccountPartnerLedgerReportHandler(models.AbstractModel):
    """Compatibility model for account.partner.ledger.report.handler (enterprise)"""
    _name = 'account.partner.ledger.report.handler'
    _inherit = 'account.report.custom.handler'
    _description = 'Partner Ledger Report Custom Handler'

    def _custom_options_initializer(self, report, options, previous_options=None):
        """Initialize custom options for partner ledger report"""
        super()._custom_options_initializer(report, options, previous_options=previous_options)
        # Add any custom initialization here if needed
        return options


class BankRecWidget(models.Model):
    """Compatibility model for bank.rec.widget (enterprise)"""
    _name = 'bank.rec.widget'
    _description = 'Bank Reconciliation Widget'

    # Add minimal fields needed for compatibility
    name = fields.Char(string='Name')
    company_id = fields.Many2one('res.company', string='Company')
    st_line_id = fields.Many2one('account.bank.statement.line', string='Statement Line')
