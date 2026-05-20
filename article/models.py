from django.db import models
from django.urls import reverse
from django.db.models import JSONField
from taggit.managers import TaggableManager

# class for all the economics data
class Economic(models.Model):
    # economy
    gross_domestic_product_data_annual = JSONField(default=dict, null=True)
    gross_domestic_product_growth_data_annual = JSONField(default=dict, null=True)
    gross_domestic_product_forecast_data_annual = JSONField(default=dict, null=True)
    consumer_confidence_index_data_annual = JSONField(default=dict, null=True)
    business_confidence_index_data_annual = JSONField(default=dict, null=True)
    composite_leading_indicator_data_annual = JSONField(default=dict, null=True)
    consumer_price_index_data_annual = JSONField(default=dict, null=True)
    producer_price_index_data_annual = JSONField(default=dict, null=True)
    house_prices_data_annual = JSONField(default=dict, null=True)
    rent_prices_data_annual = JSONField(default=dict, null=True)
    share_prices_data_annual = JSONField(default=dict, null=True)
    # finance
    long_term_interest_rate_data_annual = JSONField(default=dict, null=True)
    short_term_interest_rate_data_annual = JSONField(default=dict, null=True)
    narrow_and_broad_money_data_annual = JSONField(default=dict, null=True)
    purchasing_power_parity_data_annual = JSONField(default=dict, null=True)
    exchange_rates_data_annual = JSONField(default=dict, null=True)
    # environment
    renewable_energy_data_annual = JSONField(default=dict, null=True)
    environmental_tax_data_annual = JSONField(default=dict, null=True)
    greenhouse_emissions_data_annual = JSONField(default=dict, null=True)
    crude_oil_production_data_annual = JSONField(default=dict, null=True)
    crude_oil_prices_data_annual = JSONField(default=dict, null=True)
    # gouvernement
    government_statistics_data_annual = JSONField(default=dict, null=True)
    central_government_spending_data_annual = JSONField(default=dict, null=True)
    trust_in_government_spending_data_annual = JSONField(default=dict, null=True)
    # jobs
    unemployment_rate_data_annual = JSONField(default=dict, null=True)
    labour_productivity_data_annual = JSONField(default=dict, null=True)
    income_inequality_data_annual = JSONField(default=dict, null=True)
    # society
    population_statistics_data_annual = JSONField(default=dict, null=True)
    poverty_rate_data_annual = JSONField(default=dict, null=True)


# model for income statement article
class Stock(models.Model):
    symbol = models.CharField(max_length=250, null=True, unique=True)
    compagny_name = models.CharField(max_length=250, null=True)
    exchange = models.CharField(max_length=250, null=True)
    exchange_code = models.CharField(max_length=250, null=True)
    # financials data
    historical_price_yearly_data = JSONField(default=dict, null=True)
    historical_price_monthly_data = JSONField(default=dict, null=True)
    historical_price_weekly_data = JSONField(default=dict, null=True)
    historical_price_daily_data = JSONField(default=dict, null=True)
    # financial statement
    balance_sheet_data_annual = JSONField(default=dict, null=True)
    balance_sheet_data_quarterly = JSONField(default=dict, null=True)
    income_statement_data_annual = JSONField(default=dict, null=True)
    income_statement_data_quarterly = JSONField(default=dict, null=True)
    cash_flow_statement_data_annual = JSONField(default=dict, null=True)
    cash_flow_statement_data_quarterly = JSONField(default=dict, null=True)
    # ratios
    solvency_ratio_data_annual = JSONField(default=dict, null=True)
    solvency_ratio_data_quarterly = JSONField(default=dict, null=True)
    efficiency_ratio_data_annual = JSONField(default=dict, null=True)
    efficiency_ratio_data_quarterly = JSONField(default=dict, null=True)
    liquidity_ratio_data_annual = JSONField(default=dict, null=True)
    liquidity_ratio_data_quarterly = JSONField(default=dict, null=True)
    profitability_ratio_data_annual = JSONField(default=dict, null=True)
    profitability_ratio_data_quarterly = JSONField(default=dict, null=True)
    valuation_ratio_data_annual = JSONField(default=dict, null=True)
    valuation_ratio_data_quarterly = JSONField(default=dict, null=True)
    # models
    extended_dupont_data_annual = JSONField(default=dict, null=True)
    extended_dupont_data_quarterly = JSONField(default=dict, null=True)
    enterprise_value_breakdown_data_annual = JSONField(default=dict, null=True)
    enterprise_value_breakdown_data_quarterly = JSONField(default=dict, null=True)
    wacc_data_annual = JSONField(default=dict, null=True)
    wacc_data_quarterly = JSONField(default=dict, null=True)
    altman_z_score_data_annual = JSONField(default=dict, null=True)
    altman_z_score_data_quarterly = JSONField(default=dict, null=True)
    # Risk
    value_at_risk_data_annual = JSONField(default=dict, null=True)
    value_at_risk_data_quarterly = JSONField(default=dict, null=True)
    conditional_value_at_risk_data_annual = JSONField(default=dict, null=True)
    conditional_value_at_risk_data_quarterly = JSONField(default=dict, null=True)
    entropic_value_at_risk_data_annual = JSONField(default=dict, null=True)
    entropic_value_at_risk_data_quarterly = JSONField(default=dict, null=True)
    maximum_drawdown_data_annual = JSONField(default=dict, null=True)
    maximum_drawdown_data_quarterly = JSONField(default=dict, null=True)
    ulcer_index_data_annual = JSONField(default=dict, null=True)
    ulcer_index_data_quarterly = JSONField(default=dict, null=True)
    garch_data_annual = JSONField(default=dict, null=True)
    garch_data_quarterly = JSONField(default=dict, null=True)
    garch_forecast_data_annual = JSONField(default=dict, null=True)
    garch_forecast_data_quarterly = JSONField(default=dict, null=True)
    skewness_data_annual = JSONField(default=dict, null=True)
    skewness_data_quarterly = JSONField(default=dict, null=True)
    kurtosis_data_annual = JSONField(default=dict, null=True)
    kurtosis_data_quarterly = JSONField(default=dict, null=True)
    # performance
    beta_data_annual = JSONField(default=dict, null=True)
    beta_data_quarterly = JSONField(default=dict, null=True)
    capital_asset_pricing_model_data_annual = JSONField(default=dict, null=True)
    capital_asset_pricing_model_data_quarterly = JSONField(default=dict, null=True)
    alpha_data_annual = JSONField(default=dict, null=True)
    alpha_data_quarterly = JSONField(default=dict, null=True)
    jensens_alpha_data_annual = JSONField(default=dict, null=True)
    jensens_alpha_data_quarterly = JSONField(default=dict, null=True)
    treynor_ratio_data_annual = JSONField(default=dict, null=True)
    treynor_ratio_data_quarterly = JSONField(default=dict, null=True)
    sharpe_ratio_data_annual = JSONField(default=dict, null=True)
    sharpe_ratio_data_quarterly = JSONField(default=dict, null=True)
    sortino_ratio_data_annual = JSONField(default=dict, null=True)
    sortino_ratio_data_quarterly = JSONField(default=dict, null=True)
    ulcer_performance_index_data_annual = JSONField(default=dict, null=True)
    ulcer_performance_index_data_quarterly = JSONField(default=dict, null=True)
    m2_ratio_data_annual = JSONField(default=dict, null=True)
    m2_ratio_data_quarterly = JSONField(default=dict, null=True)
    tracking_error_data_annual = JSONField(default=dict, null=True)
    tracking_error_data_quarterly = JSONField(default=dict, null=True)
    information_ratio_data_annual = JSONField(default=dict, null=True)
    information_ratio_data_quarterly = JSONField(default=dict, null=True)
    compound_growth_rate_data_annual = JSONField(default=dict, null=True)
    compound_growth_rate_data_quarterly = JSONField(default=dict, null=True)


    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['symbol']
    
    def __str__(self):
        return self.symbol
    
class StockMeta(models.Model):
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    compagny_name = models.CharField(max_length=250, null=True)
    exchange = models.CharField(max_length=250, null=True)
    exchange_code = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    country = models.CharField(max_length=250, null=True)

    def get_symbol(self):
        return self.symbol.symbol

    get_symbol.short_description = 'Symbol'
    get_symbol.admin_order_field = 'symbol__symbol'

    
class AltmanZScoreArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=AltmanZScoreArticle.Status.PUBLISHED)
    
# model for income statement article
class AltmanZScoreArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_working_capital_to_total_assets = models.TextField(null=True, blank=True)
    completion_retained_earnings_to_total_assets = models.TextField(null=True, blank=True)
    completion_ebit_to_total_assets = models.TextField(null=True, blank=True)
    completion_market_value_to_total_liabilities = models.TextField(null=True, blank=True)
    completion_sales_to_total_assets = models.TextField(null=True, blank=True)
    completion_altman_z_score = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    altman_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/model/altman', blank=True, default="Null")
    published = AltmanZScoreArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_altman_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]


    def __str__(self):
        return self.symbol.symbol
    
class BalanceSheetArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=BalanceSheetArticle.Status.PUBLISHED)   

# model for income statement article
class BalanceSheetArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="20 min read")
    completion_cash_and_cash_equivalents = models.TextField(null=True, blank=True)
    completion_short_term_investments = models.TextField(null=True, blank=True)
    completion_cash_and_short_term_investments = models.TextField(null=True, blank=True)
    completion_accounts_receivable = models.TextField(null=True, blank=True)
    completion_inventory = models.TextField(null=True, blank=True)
    completion_other_current_assets = models.TextField(null=True, blank=True)
    completion_total_current_assets = models.TextField(null=True, blank=True)
    completion_property_plant_and_equipment = models.TextField(null=True, blank=True)
    completion_goodwill = models.TextField(null=True, blank=True)
    completion_intangible_assets = models.TextField(null=True, blank=True)
    completion_long_term_investments = models.TextField(null=True, blank=True)
    completion_tax_assets = models.TextField(null=True, blank=True)
    completion_other_fixed_assets = models.TextField(null=True, blank=True)
    completion_fixed_assets = models.TextField(null=True, blank=True)
    completion_other_assets = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_accounts_payable = models.TextField(null=True, blank=True)
    completion_short_term_debt = models.TextField(null=True, blank=True)
    completion_tax_payables = models.TextField(null=True, blank=True)
    completion_deferred_revenue = models.TextField(null=True, blank=True)
    completion_other_current_liabilities = models.TextField(null=True, blank=True)
    completion_total_current_liabilities = models.TextField(null=True, blank=True)
    completion_long_term_debt = models.TextField(null=True, blank=True)
    completion_deferred_revenue_non_current = models.TextField(null=True, blank=True)
    completion_deferred_tax_liabilities = models.TextField(null=True, blank=True)
    completion_other_non_current_liabilities = models.TextField(null=True, blank=True)
    completion_total_non_current_liabilities = models.TextField(null=True, blank=True)
    completion_other_liabilities = models.TextField(null=True, blank=True)
    completion_capital_lease_obligations = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_preferred_stock = models.TextField(null=True, blank=True)
    completion_common_stock = models.TextField(null=True, blank=True)
    completion_retained_earnings = models.TextField(null=True, blank=True)
    completion_accumulated_other_comprehensive_income = models.TextField(null=True, blank=True)
    completion_other_total_shareholder_equity = models.TextField(null=True, blank=True)
    completion_total_shareholder_equity = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_total_liabilities_and_shareholder_equity = models.TextField(null=True, blank=True)
    completion_minority_interest = models.TextField(null=True, blank=True)
    completion_total_liabilities_and_equity = models.TextField(null=True, blank=True)
    completion_total_investments = models.TextField(null=True, blank=True)
    completion_total_debt = models.TextField(null=True, blank=True)
    completion_net_debt = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    balance_sheet_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/financial_statement/balance_sheet', blank=True, default="Null")
    published = BalanceSheetArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_balance_sheet_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class BiggestIndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=BiggestIndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class BiggestIndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    industry = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = BiggestIndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_biggest_country_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.industry
    
class BiggestSectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=BiggestSectorArticle.Status.PUBLISHED)
    
# model for income statement article
class BiggestSectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    sector = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = BiggestSectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_biggest_country_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.sector
    
class CashFlowArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=CashFlowArticle.Status.PUBLISHED)
    
# model for income statement article
class CashFlowArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="15 min read")
    completion_net_income = models.TextField(null=True, blank=True)
    completion_depreciation_and_amortization = models.TextField(null=True, blank=True)
    completion_deferred_income_tax = models.TextField(null=True, blank=True)
    completion_stock_based_compensation = models.TextField(null=True, blank=True)
    completion_change_in_working_capital = models.TextField(null=True, blank=True)
    completion_accounts_receivables = models.TextField(null=True, blank=True)
    completion_inventory = models.TextField(null=True, blank=True)
    completion_accounts_payables = models.TextField(null=True, blank=True)
    completion_other_working_capital = models.TextField(null=True, blank=True)
    completion_other_non_cash_items = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_property_plant_and_equipment = models.TextField(null=True, blank=True)
    completion_acquisitions = models.TextField(null=True, blank=True)
    completion_purchases_of_investments = models.TextField(null=True, blank=True)
    completion_sales_of_investments = models.TextField(null=True, blank=True)
    completion_other_investing_activities = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_debt_repayment = models.TextField(null=True, blank=True)
    completion_common_stock_issued = models.TextField(null=True, blank=True)
    completion_common_stock_purchased = models.TextField(null=True, blank=True)
    completion_dividends_paid = models.TextField(null=True, blank=True)
    completion_other_financing_activities = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_forex_changes_on_cash = models.TextField(null=True, blank=True)
    completion_net_change_in_cash = models.TextField(null=True, blank=True)
    completion_cash_end_of_period = models.TextField(null=True, blank=True)
    completion_cash_beginning_of_period = models.TextField(null=True, blank=True)
    completion_operating_cash_flow = models.TextField(null=True, blank=True)
    completion_capital_expenditure = models.TextField(null=True, blank=True)
    completion_free_cash_flow = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    cash_flow_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/financial_statement/cash_flow', blank=True, default="Null")
    published = CashFlowArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_cash_flow_statement_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol

class DupontArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=DupontArticle.Status.PUBLISHED)
    
# model for income statement article
class DupontArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_asset_turnover = models.TextField(null=True, blank=True)
    completion_equity_multiplier = models.TextField(null=True, blank=True)
    completion_roe = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = DupontArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_extended_dupont_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol

class EconomyArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=EconomyArticle.Status.PUBLISHED)
    
# model for income statement article
class EconomyArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="5 min read")
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    introduction = models.TextField(null=True, blank=True)
    completion_gross_domestic_product = models.TextField(null=True, blank=True)
    completion_gross_domestic_product_growth = models.TextField(null=True, blank=True)
    completion_gross_domestic_product_forecast = models.TextField(null=True, blank=True)
    completion_consumer_confidence_index = models.TextField(null=True, blank=True)
    completion_business_confidence_index = models.TextField(null=True, blank=True)
    completion_composite_leading_indicator = models.TextField(null=True, blank=True)
    completion_consumer_price_index = models.TextField(null=True, blank=True)
    completion_producer_price_index = models.TextField(null=True, blank=True)
    completion_house_prices = models.TextField(null=True, blank=True)
    completion_rent_prices = models.TextField(null=True, blank=True)
    completion_share_prices = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    image = models.ImageField(upload_to='images/economy/economy', blank=True, default="Null")
    objects = models.Manager() # The default manager.
    published = EconomyArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_economy_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country

class EconomyFinanceArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=EconomyFinanceArticle.Status.PUBLISHED)
    
# model for income statement article
class EconomyFinanceArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="5 min read")
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    introduction = models.TextField(null=True, blank=True)
    completion_long_term_interest_rate = models.TextField(null=True, blank=True)
    completion_short_term_interest_rate = models.TextField(null=True, blank=True)
    completion_narrow_money_m1 = models.TextField(null=True, blank=True)
    completion_narrow_money_m3 = models.TextField(null=True, blank=True)
    completion_purchasing_power_parity = models.TextField(null=True, blank=True)
    completion_exchange_rates = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True, blank=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    image = models.ImageField(upload_to='images/economy/finance', blank=True, default="Null")
    objects = models.Manager() # The default manager.
    published = EconomyFinanceArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_economics_finance_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
    
class EfficiencyStatementArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=EfficiencyStatementArticle.Status.PUBLISHED)
    
# model for income statement article
class EfficiencyStatementArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="10 min read")
    completion_days_inventory_outstanding = models.TextField(null=True, blank=True)
    completion_days_sales_outstanding = models.TextField(null=True, blank=True)
    completion_operating_cycle = models.TextField(null=True, blank=True)
    completion_days_accounts_payable_outstanding = models.TextField(null=True, blank=True)
    completion_cash_conversion_cycle = models.TextField(null=True, blank=True)
    completion_cash_conversion_efficiency = models.TextField(null=True, blank=True)
    completion_receivables_turnover = models.TextField(null=True, blank=True)
    completion_inventory_turnover = models.TextField(null=True, blank=True)
    completion_accounts_payable_turnover = models.TextField(null=True, blank=True)
    completion_sga_revenue = models.TextField(null=True, blank=True)
    completion_fixed_asset_turnover = models.TextField(null=True, blank=True)
    completion_asset_turnover = models.TextField(null=True, blank=True)
    completion_operating_ratio = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    efficiency_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/ratios/efficiency', blank=True, default="Null")
    published = EfficiencyStatementArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_efficiency_ratios_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol

class EnterpriseBreakdownArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=EnterpriseBreakdownArticle.Status.PUBLISHED)

# model for income statement article
class EnterpriseBreakdownArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_share_price = models.TextField(null=True, blank=True)
    completion_market_capitalization = models.TextField(null=True, blank=True)
    completion_total_debt = models.TextField(null=True, blank=True)
    completion_minority_interest = models.TextField(null=True, blank=True)
    completion_preferred_equity = models.TextField(null=True, blank=True)
    completion_cash_and_cash_equivalents = models.TextField(null=True, blank=True)
    completion_enterprise_value = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    ev_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/model/ev', blank=True, default="Null")
    published = EnterpriseBreakdownArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_EV_breakdown_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol

class ExtendedDupontArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=ExtendedDupontArticle.Status.PUBLISHED)
    
# model for income statement article
class ExtendedDupontArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_interest_burden_ratio = models.TextField(null=True, blank=True)
    completion_tax_burden_ratio = models.TextField(null=True, blank=True)
    completion_operating_profit_margin = models.TextField(null=True, blank=True)
    completion_asset_turnover = models.TextField(null=True, blank=True)
    completion_equity_multiplier = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    dupont_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/model/dupont', blank=True, default="Null")
    published = ExtendedDupontArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_extended_dupont_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class GovernmentArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=GovernmentArticle.Status.PUBLISHED)
    
# model for income statement article
class GovernmentArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="5 min read")
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    introduction = models.TextField(null=True, blank=True)
    completion_deficit_gdp = models.TextField(null=True, blank=True)
    completion_revenue_gdp = models.TextField(null=True, blank=True)
    completion_spending_gdp = models.TextField(null=True, blank=True)
    completion_debt_gdp = models.TextField(null=True, blank=True)
    completion_wealth_gdp = models.TextField(null=True, blank=True)
    completion_production_gdp = models.TextField(null=True, blank=True)
    completion_trust_government = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    image = models.ImageField(upload_to='images/economy/government', blank=True, default="Null")
    objects = models.Manager() # The default manager.
    published = GovernmentArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_government_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
    
class IndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=IndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class IndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(null=True)
    industry = models.CharField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="10 min read")
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/industry/industry', blank=True, default="Null")
    published = IndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country

class CompagnyIndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=CompagnyIndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class CompagnyIndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    compagny_name = models.CharField(max_length=250, null=True)
    country = models.CharField(null=True)
    industry = models.CharField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="12 min read")
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    industry_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/industry/compagny', blank=True, default="Null")
   
    published = CompagnyIndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_compagny_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
    
class IncomeStatementArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=IncomeStatementArticle.Status.PUBLISHED)

# model for income statement article
class IncomeStatementArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="12 min read")
    completion_revenue = models.TextField(null=True, blank=True) 
    completion_cost_of_goods_sold = models.TextField(null=True, blank=True) 
    completion_gross_profit = models.TextField(null=True, blank=True) 
    completion_gross_profit_ratio = models.TextField(null=True, blank=True) 
    completion_research_and_development_expenses = models.TextField(null=True, blank=True) 
    completion_general_and_administrative_expenses = models.TextField(null=True, blank=True) 
    completion_selling_and_marketing_expenses = models.TextField(null=True, blank=True) 
    completion_selling_general_and_administrative_expenses = models.TextField(null=True, blank=True) 
    completion_other_expenses = models.TextField(null=True, blank=True) 
    completion_operating_expenses = models.TextField(null=True, blank=True) 
    completion_cost_and_expenses = models.TextField(null=True, blank=True) 
    completion_interest_income = models.TextField(null=True, blank=True) 
    completion_interest_expense = models.TextField(null=True, blank=True) 
    completion_depreciation_and_amortization = models.TextField(null=True, blank=True) 
    completion_ebitda = models.TextField(null=True, blank=True) 
    completion_ebitda_ratio = models.TextField(null=True, blank=True) 
    completion_operating_income = models.TextField(null=True, blank=True) 
    completion_operating_income_ratio = models.TextField(null=True, blank=True) 
    completion_total_other_income = models.TextField(null=True, blank=True) 
    completion_income_before_tax = models.TextField(null=True, blank=True) 
    completion_income_before_tax_ratio = models.TextField(null=True, blank=True) 
    completion_income_tax_expense = models.TextField(null=True, blank=True) 
    completion_net_income = models.TextField(null=True, blank=True) 
    completion_net_income_ratio = models.TextField(null=True, blank=True) 
    completion_eps = models.TextField(null=True, blank=True) 
    completion_eps_diluted = models.TextField(null=True, blank=True) 
    completion_weighted_average_shares = models.TextField(null=True, blank=True) 
    completion_weighted_average_shares_diluted = models.TextField(null=True, blank=True) 
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    income_statement_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/financial_statement/income', blank=True, default="Null")
    published = IncomeStatementArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_income_statement_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class JobsArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=JobsArticle.Status.PUBLISHED)
    
# model for income statement article
class JobsArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="5 min read")
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    introduction = models.TextField(null=True, blank=True)
    completion_unemployment_rates = models.TextField(null=True, blank=True)
    completion_labour_productivity = models.TextField(null=True, blank=True)
    completion_income_inequality = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    image = models.ImageField(upload_to='images/economy/jobs', blank=True, default="Null")
    objects = models.Manager() # The default manager.
    published = JobsArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_jobs_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
  
# Create your models here.
class Functionalities(models.Model):   
    title = models.CharField(max_length=50)
    search_url_name = models.CharField(max_length=100, blank=True)
    search_slug = models.SlugField(max_length=250)
    article_url_name = models.CharField(max_length=100, blank=True)
    article_slug = models.SlugField(max_length=250, blank=True)
    description = models.TextField()
    functionalities_icon = models.ImageField(upload_to='functionalities/%Y/%m/%d', blank=True)
    
    def __str__(self):
        return self.title
    
class LiquidityRatiostArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=LiquidityRatiostArticle.Status.PUBLISHED)
    
# model for income statement article
class LiquidityRatiostArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_current_ratio = models.TextField(blank=True)
    completion_quick_ratio = models.TextField(blank=True)
    completion_cash_ratio = models.TextField(blank=True)
    completion_working_capital = models.TextField(blank=True)
    completion_operating_cash_flow = models.TextField(blank=True)
    completion_operating_cash_flow_sale = models.TextField(blank=True)
    completion_short_term_coverage = models.TextField(blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    liquidity_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/ratios/liquidity', blank=True, default="Null")
    published = LiquidityRatiostArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_liquidity_ratios_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class NewsArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=NewsArticle.Status.PUBLISHED)
    
# model for income statement article
class NewsArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, null=True, blank=True)
    section_1 = models.TextField(null=True, blank=True)
    text_1 = models.TextField(null=True, blank=True)
    data_1 = JSONField(default=dict, null=True, blank=True)
    section_2 = models.TextField(null=True, blank=True)
    text_2 = models.TextField(null=True, blank=True)
    data_2 = JSONField(default=dict, null=True, blank=True)
    section_3 = models.TextField(null=True, blank=True)
    text_3 = models.TextField(null=True, blank=True)
    data_3 = JSONField(default=dict, null=True, blank=True)
    section_4 = models.TextField(null=True, blank=True)
    text_4 = models.TextField(null=True, blank=True)
    data_4 = JSONField(default=dict, null=True, blank=True)
    section_5 = models.TextField(null=True, blank=True)
    text_5 = models.TextField(null=True, blank=True)
    data_5 = JSONField(default=dict, null=True, blank=True)
    section_6 = models.TextField(null=True, blank=True)
    text_6 = models.TextField(null=True, blank=True)
    data_6 = JSONField(default=dict, null=True, blank=True)
    section_7 = models.TextField(null=True, blank=True)
    text_7 = models.TextField(null=True, blank=True)
    data_7 = JSONField(default=dict, null=True, blank=True)
    section_8 = models.TextField(null=True, blank=True)
    text_8 = models.TextField(null=True, blank=True)
    data_8 = JSONField(default=dict, null=True, blank=True)
    section_9 = models.TextField(null=True, blank=True)
    text_9 = models.TextField(null=True, blank=True)
    data_9 = JSONField(default=dict, null=True, blank=True)
    section_10 = models.TextField(null=True, blank=True)
    text_10 = models.TextField(null=True, blank=True)
    data_10 = JSONField(default=dict, null=True, blank=True)
    section_11 = models.TextField(null=True, blank=True)
    text_11 = models.TextField(null=True, blank=True)
    data_11 = JSONField(default=dict, null=True, blank=True)
    section_12 = models.TextField(null=True, blank=True)
    text_12 = models.TextField(null=True, blank=True)
    data_12 = JSONField(default=dict, null=True, blank=True)
    section_13 = models.TextField(null=True, blank=True)
    text_13 = models.TextField(null=True, blank=True)
    data_13 = JSONField(default=dict, null=True, blank=True)
    section_14 = models.TextField(null=True, blank=True)
    text_14 = models.TextField(null=True, blank=True)
    data_14 = JSONField(default=dict, null=True, blank=True)
    section_15 = models.TextField(null=True, blank=True)
    text_15 = models.TextField(null=True, blank=True)
    data_15 = JSONField(default=dict, null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/news/news', blank=True, default="Null")
    published = NewsArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_news_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.title
    
class PerformanceArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=PerformanceArticle.Status.PUBLISHED)
    
# model for income statement article
class PerformanceArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_beta = models.TextField(blank=True)
    completion_capm = models.TextField(blank=True)
    completion_alpha = models.TextField(blank=True)
    completion_jensens_alpha = models.TextField(blank=True)
    completion_treynor_ratio = models.TextField(blank=True)
    completion_sharpe = models.TextField(blank=True)
    completion_sortino = models.TextField(blank=True)
    completion_ulcer_performance_index = models.TextField(blank=True)
    completion_m2_ratio = models.TextField(blank=True)
    completion_tracking_error = models.TextField(blank=True)
    completion_information_ratio = models.TextField(blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    performance_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/performance/performance', blank=True, default="Null")
    published = PerformanceArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_performance_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol

class ProfitabilityRatiosArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=ProfitabilityRatiosArticle.Status.PUBLISHED)
    
# model for income statement article
class ProfitabilityRatiosArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="10 min read")
    completion_gross_margin = models.TextField(blank=True)
    completion_operating_margin = models.TextField(blank=True)
    completion_net_profit_margin = models.TextField(blank=True)
    completion_interest_coverage_ratio = models.TextField(blank=True)
    completion_income_before_tax_profit_margin = models.TextField(blank=True)
    completion_effective_tax_rate = models.TextField(blank=True)
    completion_return_on_assets = models.TextField(blank=True)
    completion_return_on_equity = models.TextField(blank=True)
    completion_return_on_invested_capital = models.TextField(blank=True)
    completion_return_on_capital_employed = models.TextField(blank=True)
    completion_return_on_tangible_assets = models.TextField(blank=True)
    completion_income_quality_ratio = models.TextField(blank=True)
    completion_net_income_per_ebt = models.TextField(blank=True)
    completion_free_cash_flow_to_operating_cash_flow_ratio = models.TextField(blank=True)
    completion_ebt_to_ebit_ratio = models.TextField(blank=True)
    completion_ebit_to_revenue = models.TextField(blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    profitability_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/ratios/profitability', blank=True, default="Null")
    published = ProfitabilityRatiosArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_profitability_ratios_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class SectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=SectorArticle.Status.PUBLISHED)
    
# model for income statement article
class SectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="15 min read")
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/sector/sector', blank=True, default="Null")
    published = SectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
    
class TopCountryIndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopCountryIndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class TopCountryIndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    industry = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopCountryIndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_country_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.industry
    
class TopCompagnyCountryIndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopCompagnyCountryIndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class TopCompagnyCountryIndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    industry = models.CharField(null=True, max_length=250)
    country = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopCompagnyCountryIndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_compagny_country_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.industry

class TopCountrySectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopCountrySectorArticle.Status.PUBLISHED)
    
# model for income statement article
class TopCountrySectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    sector = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopCountrySectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_country_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.sector
    
class TopCompagnyCountrySectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopCompagnyCountrySectorArticle.Status.PUBLISHED)
    
# model for income statement article
class TopCompagnyCountrySectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    sector = models.CharField(null=True, max_length=250)
    country = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopCompagnyCountrySectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_compagny_country_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.sector
    
class TopGrowthIndustryArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopGrowthCompagnyIndustryArticle.Status.PUBLISHED)
    
# model for income statement article
class TopGrowthCompagnyIndustryArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    industry = models.CharField(null=True, max_length=250)
    country = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopGrowthIndustryArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_growth_industry_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.industry
    
class TopGrowthSectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=TopGrowthCompagnySectorArticle.Status.PUBLISHED)
    
# model for income statement article
class TopGrowthCompagnySectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    sector = models.CharField(null=True, max_length=250)
    country = models.CharField(null=True, max_length=250)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=250, null=True)
    slug = models.SlugField(unique=True, null=True, max_length=250)
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True, max_length=250)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = TopGrowthSectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_top_growth_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.sector
    
class SolvencyRatiosArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=SolvencyRatiosArticle.Status.PUBLISHED)
    
class CompagnySectorArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=CompagnySectorArticle.Status.PUBLISHED)
    
# model for income statement article
class CompagnySectorArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    country = models.CharField(null=True)
    sector = models.CharField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="12 min read")
    introduction = models.TextField(null=True, blank=True)
    completion_revenue = models.TextField(null=True, blank=True)
    completion_gross_profit = models.TextField(null=True, blank=True)
    completion_net_income = models.TextField(null=True, blank=True)
    completion_ebitda = models.TextField(null=True, blank=True)
    completion_total_assets = models.TextField(null=True, blank=True)
    completion_total_liabilities = models.TextField(null=True, blank=True)
    completion_total_equity = models.TextField(null=True, blank=True)
    completion_cash_flow_from_operations = models.TextField(null=True, blank=True)
    completion_cash_flow_from_investing = models.TextField(null=True, blank=True)
    completion_cash_flow_from_financing = models.TextField(null=True, blank=True)
    completion_net_profit_margin = models.TextField(null=True, blank=True)
    completion_return_on_assets = models.TextField(null=True, blank=True)
    completion_return_on_equity = models.TextField(null=True, blank=True)
    completion_current_ratio = models.TextField(null=True, blank=True)
    completion_quick_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_price_to_earnings = models.TextField(null=True, blank=True)
    completion_conclusion = models.TextField(null=True, blank=True)
    sector_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/sector/compagny', blank=True, default="Null")
    published = CompagnySectorArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_compagny_sector_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.country
    
class SolvencyRatiosArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=SolvencyRatiosArticle.Status.PUBLISHED)
    
# model for income statement article
class SolvencyRatiosArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="8 min read")
    completion_debt_assets_ratio = models.TextField(null=True, blank=True)
    completion_debt_equity_ratio = models.TextField(null=True, blank=True)
    completion_debt_service_coverage_ratio = models.TextField(null=True, blank=True)
    completion_equity_multiplier_ratio = models.TextField(null=True, blank=True)
    completion_FCFY = models.TextField(null=True, blank=True)
    completion_net_debt_ebitda_ratio = models.TextField(null=True, blank=True)
    completion_cash_flow_coverage_ratio = models.TextField(null=True, blank=True)
    completion_capex_coverage_ratio = models.TextField(null=True, blank=True)
    completion_dividend_capex_coverage_ratio = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    solvency_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/ratios/solvency', blank=True, default="Null")
    published = SolvencyRatiosArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_solvency_ratios_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class ValuationRatiosArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=ValuationRatiosArticle.Status.PUBLISHED)
    
# model for income statement article
class ValuationRatiosArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    country = models.CharField(max_length=250, null=True)
    industry = models.CharField(max_length=250, null=True)
    sector = models.CharField(max_length=250, null=True)
    compagny_name = models.CharField(max_length=250, null=True)
    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    tags = TaggableManager()
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    read_time = models.CharField(max_length=250, default="12 min read")
    completion_earnings_per_share = models.TextField(blank=True)
    completion_revenue_per_share = models.TextField(blank=True)
    completion_price_to_earnings = models.TextField(blank=True)
    completion_price_to_earnings_growth = models.TextField(blank=True)
    completion_book_value_per_share = models.TextField(blank=True)
    completion_price_to_book = models.TextField(blank=True)
    completion_interest_debt_per_share = models.TextField(blank=True)
    completion_capex_per_share = models.TextField(blank=True)
    completion_earnings_yield = models.TextField(blank=True)
    completion_dividend_payout_ratio = models.TextField(blank=True)
    completion_dividend_yield = models.TextField(blank=True)
    completion_weighted_dividend_yield = models.TextField(blank=True)
    completion_price_to_cash_flow = models.TextField(blank=True)
    completion_price_to_free_cash_flow = models.TextField(blank=True)
    completion_market_cap = models.TextField(blank=True)
    completion_enterprise_value = models.TextField(blank=True)
    completion_ev_to_sales = models.TextField(blank=True)
    completion_ev_to_ebit = models.TextField(blank=True)
    completion_ev_to_ebitda = models.TextField(blank=True)
    completion_ev_to_operating_cash_flow = models.TextField(blank=True)
    completion_tangible_asset_value = models.TextField(blank=True)
    completion_net_current_asset_value = models.TextField(blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    valuation_data_annual = JSONField(default=dict, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    image = models.ImageField(upload_to='images/ratios/valuation', blank=True, default="Null")
    published = ValuationRatiosArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_valuation_ratios_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class RiskValueArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=RiskValueArticle.Status.PUBLISHED)
    
# model for income statement article
class RiskValueArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    completion_value_at_risk = models.TextField(blank=True)
    completion_conditional_value_at_risk = models.TextField(blank=True)
    completion_entropic_value_at_risk = models.TextField(blank=True)
    completion_maximum_drawdown = models.TextField(blank=True)
    completion_ulcer_index = models.TextField(blank=True)
    completion_garch = models.TextField(blank=True)
    completion_garch_forecast = models.TextField(blank=True)
    completion_skewness = models.TextField(blank=True)
    completion_kurtosis = models.TextField(blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = RiskValueArticlePublishedManager() # Our custom manager.

    def get_absolute_url(self):
        return reverse("article:detail_risk_articles", kwargs={"slug": self.slug})

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol
    
class WaccModelArticlePublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=WaccModelArticle.Status.PUBLISHED)
    
# model for income statement article
class WaccModelArticle(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'

    symbol = models.ForeignKey(Stock, on_delete=models.CASCADE)
    data_date = models.DateTimeField(null=True)
    title = models.CharField(max_length=250, null=True)
    language = models.CharField(max_length=50, null=True)
    slug = models.SlugField(unique=True, null=True)
    completion_market_value_equity = models.TextField(null=True, blank=True)
    completion_market_value_debt = models.TextField(null=True, blank=True)
    completion_cost_of_equity = models.TextField(null=True, blank=True)
    completion_cost_of_debt = models.TextField(null=True, blank=True)
    completion_corporate_tax_rate = models.TextField(null=True, blank=True)
    completion_wacc = models.TextField(null=True, blank=True)
    recommendation = models.TextField(null=True, blank=True)
    introduction = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT)
    objects = models.Manager() # The default manager.
    published = WaccModelArticlePublishedManager() # Our custom manager.

    # tell Django that it should sort the result by the title field
    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['-last_updated']),
            ]

    def __str__(self):
        return self.symbol.symbol