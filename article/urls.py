from django.urls import path
from . import views

app_name = 'article'

urlpatterns = [

    path('', views.home_page, name='home_page'),
    ###################
    # list article urls
    ###################
    # economics
    path('all_economy_articles/', views.all_economy_articles, name='all_economy_articles'),
    path('all_economics_finance_articles/', views.all_economics_finance_articles, name='all_economics_finance_articles'),
    path('all_government_articles/', views.all_government_articles, name='all_government_articles'),
    path('all_jobs_articles/', views.all_jobs_articles, name='all_jobs_articles'),
    # financial statement
    path('all_balance_sheet_articles/', views.all_balance_sheet_articles, name='all_balance_sheet_articles'),
    path('all_cash_flow_statement_articles/', views.all_cash_flow_statement_articles, name='all_cash_flow_statement_articles'),
    path('all_income_statement_articles/', views.all_income_statement_articles, name='all_income_statement_articles'),
    # models
    path('all_altman_articles/', views.all_altman_articles, name='all_altman_articles'),
    # news
    path('all_news_articles/', views.all_news_articles, name='all_news_articles'),
    # path('all_dupont_articles/', views.all_dupont_articles, name='all_dupont_articles'),
    path('all_EV_breakdown_articles/', views.all_EV_breakdown_articles, name='all_EV_breakdown_articles'),
    path('all_extended_dupont_articles/', views.all_extended_dupont_articles, name='all_extended_dupont_articles'),
    # performance
    path('all_performance_articles/', views.all_performance_articles, name='all_performance_articles'),
    # ratios
    path('all_efficiency_articles/', views.all_efficiency_ratios_articles, name='all_efficiency_ratios_articles'),
    path('all_liquidity_ratios_articles/', views.all_liquidity_ratios_articles, name='all_liquidity_ratios_articles'),
    path('all_profitability_ratios_articles/', views.all_profitability_ratios_articles, name='all_profitability_ratios_articles'),
    path('all_solvency_ratios_articles/', views.all_solvency_ratios_articles, name='all_solvency_ratios_articles'),
    path('all_valuation_ratios_articles/', views.all_valuation_ratios_articles, name='all_valuation_ratios_articles'),
    # risk
    path('all_risk_articles/', views.all_risk_articles, name='all_risk_articles'),
    # sector
    path('all_sector_articles/', views.all_sector_articles, name='all_sector_articles'),
    path('all_compagny_sector_articles/', views.all_compagny_sector_articles, name='all_compagny_sector_articles'),
    # industry
    path('all_industry_articles/', views.all_industry_articles, name='all_industry_articles'),
    path('all_compagny_industry_articles/', views.all_compagny_industry_articles, name='all_compagny_industry_articles'),
    # top
    path('all_biggest_country_industry_articles/', views.all_biggest_country_industry_articles, name='all_biggest_country_industry_articles'),
    path('all_biggest_country_sector_articles/', views.all_biggest_country_sector_articles, name='all_biggest_country_sector_articles'),
    path('all_top_country_industry_articles/', views.all_top_country_industry_articles, name='all_top_country_industry_articles'),
    path('all_top_compagny_country_industry_articles/', views.all_top_compagny_country_industry_articles, name='all_top_compagny_country_industry_articles'),
    path('all_top_country_sector_articles/', views.all_top_country_sector_articles, name='all_top_country_sector_articles'),
    path('all_top_compagny_country_sector_articles/', views.all_top_compagny_country_sector_articles, name='all_top_compagny_country_sector_articles'),
    path('all_top_growth_industry_articles/', views.all_top_growth_industry_articles, name='all_top_growth_industry_articles'),
    path('all_top_growth_sector_articles/', views.all_top_growth_sector_articles, name='all_top_growth_sector_articles'),
    #####################
    # detail article urls
    #####################
    # economics
    path('Economics/<slug:slug>/', views.detail_economy_articles, name='detail_economy_articles'),
    path('Economics-Finance/<slug:slug>/', views.detail_economics_finance_articles, name='detail_economics_finance_articles'),
    path('Government/<slug:slug>/', views.detail_government_articles, name='detail_government_articles'),
    path('Jobs/<slug:slug>/', views.detail_jobs_articles, name='detail_jobs_articles'),
    # financial statement
    path('Balance-Sheet/<slug:slug>/', views.detail_balance_sheet_articles, name='detail_balance_sheet_articles'),
    path('Cash-Flow-Statement/<slug:slug>/', views.detail_cash_flow_statement_articles, name='detail_cash_flow_statement_articles'),
    path('Income-Statement/<slug:slug>/', views.detail_income_statement_articles, name='detail_income_statement_articles'),
    # models
    path('Altman-Z-Score-model/<slug:slug>/', views.detail_altman_articles, name='detail_altman_articles'),
    # news
    path('News/<slug:slug>/', views.detail_news_articles, name='detail_news_articles'),
    # path('Dupont-model/<slug:slug>/', views.detail_dupont_articles, name='detail_dupont_articles'),
    path('Enterprise-Value-Breakdown-model/<slug:slug>/', views.detail_EV_breakdown_articles, name='detail_EV_breakdown_articles'),
    path('Extended-Dupont-model/<slug:slug>/', views.detail_extended_dupont_articles, name='detail_extended_dupont_articles'),
    # performance
    path('Performance-analysis/<slug:slug>/', views.detail_performance_articles, name='detail_performance_articles'),
    # ratios
    path('Efficiency-ratios/<slug:slug>/', views.detail_efficiency_ratios_articles, name='detail_efficiency_ratios_articles'),
    path('Liquidity-ratios/<slug:slug>/', views.detail_liquidity_ratios_articles, name='detail_liquidity_ratios_articles'),
    path('Profitability-ratios/<slug:slug>/', views.detail_profitability_ratios_articles, name='detail_profitability_ratios_articles'),
    path('Solvency-ratios/<slug:slug>/', views.detail_solvency_ratios_articles, name='detail_solvency_ratios_articles'),
    path('Valuation-ratios/<slug:slug>/', views.detail_valuation_ratios_articles, name='detail_valuation_ratios_articles'),
    # risk
    path('Risk-model/<slug:slug>/', views.detail_risk_articles, name='detail_risk_articles'),
    # sector
    path('sector/<slug:slug>/', views.detail_sector_articles, name='detail_sector_articles'),
    path('compagnie-sector/<slug:slug>/', views.detail_compagny_sector_articles, name='detail_compagny_sector_articles'),
    # industry
    path('industry/<slug:slug>/', views.detail_industry_articles, name='detail_industry_articles'),
    path('compagnie-industry/<slug:slug>/', views.detail_compagny_industry_articles, name='detail_compagny_industry_articles'),
    # top
    path('detail-biggest-countries-industry/<slug:slug>/', views.detail_biggest_country_industry_articles, name='detail_biggest_country_industry_articles'),
    path('detail-biggest-countries-sector/<slug:slug>/', views.detail_biggest_country_sector_articles, name='detail_biggest_country_sector_articles'),
    path('detail-top-countries-industry/<slug:slug>/', views.detail_top_country_industry_articles, name='detail_top_country_industry_articles'),
    path('detail-top-compagny-countries-industry/<slug:slug>/', views.detail_top_compagny_country_industry_articles, name='detail_top_compagny_country_industry_articles'),
    path('detail-top-countries-sector/<slug:slug>/', views.detail_top_country_sector_articles, name='detail_top_country_sector_articles'),
    path('detail-top-compagny-countries-sector/<slug:slug>/', views.detail_top_compagny_country_sector_articles, name='detail_top_compagny_country_sector_articles'),
    path('detail-top-growth-compagnies-industry/<slug:slug>/', views.detail_top_growth_industry_articles, name='detail_top_growth_industry_articles'),
    path('detail-top-growth-compagnies-sector/<slug:slug>/', views.detail_top_growth_sector_articles, name='detail_top_growth_sector_articles'),
]