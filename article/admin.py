from django.contrib import admin
from . import models
import json


# Register the model for the functionalities
@admin.register(models.AltmanZScoreArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register the model for the functionalities
@admin.register(models.BiggestIndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['industry', 'last_updated']

# Register the model for the functionalities
@admin.register(models.BiggestSectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['sector', 'last_updated']

# Register the model for the functionalities
@admin.register(models.Economic)
class EconomicAdmin(admin.ModelAdmin):
    list_display = ['id']

# Register the model for the functionalities
@admin.register(models.EconomyArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','language', 'last_updated']

# Register the model for the functionalities
@admin.register(models.EconomyFinanceArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','language', 'last_updated']
    
@admin.register(models.Functionalities)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']

# Register your models for the income statement article
@admin.register(models.BalanceSheetArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.CashFlowArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.EnterpriseBreakdownArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.ExtendedDupontArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register the model for the functionalities
@admin.register(models.GovernmentArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','language', 'last_updated']

# Register the model for the functionalities
@admin.register(models.IndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','industry', 'last_updated']

# Register the model for the functionalities
@admin.register(models.CompagnyIndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','industry', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.IncomeStatementArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register the model for the functionalities
@admin.register(models.JobsArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','language', 'last_updated']

# Register your models for the income statement article
@admin.register(models.LiquidityRatiostArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register the model for the functionalities
@admin.register(models.NewsArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title']

# Register the model for the functionalities
@admin.register(models.SectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','sector', 'last_updated']

# Register the model for the functionalities
@admin.register(models.CompagnySectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['country','sector', 'symbol', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)
    

# Register your models for the income statement article
@admin.register(models.Stock)
class PostAdmin(admin.ModelAdmin):
    list_display = ['compagny_name', 'symbol']
    search_fields = ['symbol', 'compagny_name']

# Register your models for the income statement article
@admin.register(models.StockMeta)
class PostAdmin(admin.ModelAdmin):
    search_fields = ['symbol__symbol', 'compagny_name', 'industry', 'sector', 'country']
    list_display = ('get_symbol', 'compagny_name', 'industry', 'sector', 'country')

# Register the model for the functionalities
@admin.register(models.TopCountryIndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['industry', 'last_updated']

# Register the model for the functionalities
@admin.register(models.TopCompagnyCountryIndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['industry', 'country', 'last_updated']

# Register the model for the functionalities
@admin.register(models.TopCountrySectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['sector', 'last_updated']

# Register the model for the functionalities
@admin.register(models.TopCompagnyCountrySectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['sector', 'country', 'last_updated']

# Register the model for the functionalities
@admin.register(models.TopGrowthCompagnyIndustryArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['industry', 'country', 'last_updated']
    

# Register the model for the functionalities
@admin.register(models.TopGrowthCompagnySectorArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['sector', 'country', 'last_updated']

# Register your models for the income statement article
@admin.register(models.EfficiencyStatementArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.PerformanceArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.ProfitabilityRatiosArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.SolvencyRatiosArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.ValuationRatiosArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.RiskValueArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)

# Register your models for the income statement article
@admin.register(models.WaccModelArticle)
class PostAdmin(admin.ModelAdmin):
    list_display = ['symbol','language', 'last_updated']
    list_select_related = ('symbol',)
    raw_id_fields = ('symbol',)