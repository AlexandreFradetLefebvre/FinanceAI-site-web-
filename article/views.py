import pandas as pd
import plotly.express as px
import json
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render
from django.http import Http404
from django.utils import timezone
from .models import AltmanZScoreArticle, BalanceSheetArticle, BiggestIndustryArticle, BiggestSectorArticle, CashFlowArticle, CompagnySectorArticle, CompagnyIndustryArticle, Economic, EconomyArticle, EconomyFinanceArticle, DupontArticle, EfficiencyStatementArticle, EnterpriseBreakdownArticle, ExtendedDupontArticle, GovernmentArticle, IndustryArticle, IncomeStatementArticle, JobsArticle, LiquidityRatiostArticle, NewsArticle, PerformanceArticle, ProfitabilityRatiosArticle, SectorArticle, Stock, SolvencyRatiosArticle, TopCountryIndustryArticle, TopCompagnyCountryIndustryArticle, TopCountrySectorArticle, TopCompagnyCountrySectorArticle, TopGrowthCompagnyIndustryArticle, TopGrowthCompagnySectorArticle, ValuationRatiosArticle, RiskValueArticle, WaccModelArticle
from .article_functions.share_functions import *
from .article_functions.article_analysis.altman_z_score_analysis import altman_z_score_analysis
from .article_functions.article_analysis.efficiency_ratios_analysis import efficiency_ratios_analysis
from .article_functions.article_analysis.liquidity_ratios_analysis import liquidity_ratios_analysis
from .article_functions.article_analysis.profitability_ratios_analysis import profitability_ratios_analysis
from .article_functions.article_analysis.solvency_ratios_analysis import solvency_ratios_analysis
from .article_functions.article_analysis.valuation_ratios_analysis import valuation_ratios_analysis
from .article_functions.article_analysis.enterprise_breakdown_analysis import enterprise_breakdown_analysis
from .article_functions.article_analysis.risk_analysis import risk_analysis
from .article_functions.article_analysis.performance_analysis import performance_analysis
from .article_functions.article_analysis.balance_sheet_analysis import balance_sheet_analysis
from .article_functions.article_analysis.extended_dupont_analysis import extended_dupont_analysis
from .article_functions.article_analysis.cash_flow_analysis import cash_flow_analysis
from .article_functions.article_analysis.income_statement_analysis import income_statement_analysis
from .article_functions.article_analysis.economy import economy_analysis
from .article_functions.article_analysis.economy_finance import economy_finance_analysis
from .article_functions.article_analysis.government_analysis import government_analysis
from .article_functions.article_analysis.jobs_analysis import jobs_analysis
from .article_functions.article_analysis.compagny_industry import compagny_industry_analysis
from .article_functions.country import *


#########################################################################################
# Altman Z Score
#########################################################################################
def all_altman_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    altman_articles = AltmanZScoreArticle.published.all()

    for key, value in filters.items():
        if value:
            altman_articles = altman_articles.filter(**{key: value})

    industries = AltmanZScoreArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = AltmanZScoreArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(altman_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        altman_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        altman_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        altman_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'altman_articles': altman_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/altman_z_score/all_altman_articles.html", context)

def detail_altman_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = AltmanZScoreArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.altman_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            data_index_list = [
                "Working Capital to Total Assets", "Retained Earnings to Total Assets", 
                "EBIT to Total Assets", "Market Value to Total Liabilities", 
                "Sales to Total Assets", "Altman Z-Score"
                ]
            
            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart

        except AltmanZScoreArticle.DoesNotExist:
            raise Http404
        except AltmanZScoreArticle.MultipleObjectsReturned:
            article = AltmanZScoreArticle.objects.filter(slug=slug).first()
        except:
            raise Http404

        return render(request, "articles/articles/altman_z_score/altman_z_score_article.html", context)
    
#########################################################################################
# Balance Sheet analysis
#########################################################################################
def all_balance_sheet_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    balance_sheet_articles = BalanceSheetArticle.published.all()

    for key, value in filters.items():
        if value:
            balance_sheet_articles = balance_sheet_articles.filter(**{key: value})

    industries = BalanceSheetArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = BalanceSheetArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(balance_sheet_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        balance_sheet_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        balance_sheet_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        balance_sheet_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'balance_sheet_articles': balance_sheet_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/balance_sheet/all_balance_sheet_articles.html", context)

def detail_balance_sheet_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = BalanceSheetArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.balance_sheet_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            data_index_list = [
                "Cash and Cash Equivalents", "Short Term Investments", "Cash and Short Term Investments", 
                "Accounts Receivable", "Inventory", "Other Current Assets", "Total Current Assets", 
                "Property, Plant and Equipment", "Goodwill", "Intangible Assets", "Long Term Investments", 
                "Tax Assets", "Other Fixed Assets", "Fixed Assets", "Other Assets", "Total Assets", 
                "Accounts Payable", "Short Term Debt", "Tax Payables", "Deferred Revenue", 
                "Other Current Liabilities", "Total Current Liabilities", "Long Term Debt", 
                "Deferred Revenue Non Current", "Deferred Tax Liabilities", "Other Non Current Liabilities", 
                "Total Non Current Liabilities", "Other Liabilities", "Capital Lease Obligations", 
                "Total Liabilities", "Preferred Stock", "Common Stock", "Retained Earnings", 
                "Accumulated Other Comprehensive Income", "Other Total Shareholder Equity", 
                "Total Shareholder Equity", "Total Equity", "Total Liabilities and Shareholder Equity", 
                "Minority Interest", "Total Liabilities and Equity", "Total Investments", "Total Debt", 
                "Net Debt"
                ]
            
            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
            
        except BalanceSheetArticle.DoesNotExist:
            raise Http404
        except BalanceSheetArticle.MultipleObjectsReturned:
            article = BalanceSheetArticle.objects.filter(slug=slug).first()
        except:
            raise Http404
        
        context['article'] = article

        return render(request, "articles/articles/balance_sheet/balance_sheet_article.html", context)
    
#########################################################################################
# Cash Flow analysis
#########################################################################################
def all_cash_flow_statement_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    cash_flow_articles = CashFlowArticle.published.all()

    for key, value in filters.items():
        if value:
            cash_flow_articles = cash_flow_articles.filter(**{key: value})

    industries = CashFlowArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = CashFlowArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(cash_flow_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        cash_flow_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        cash_flow_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        cash_flow_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'cash_flow_articles': cash_flow_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/cash_flow/all_cash_flow_statement_articles.html", context)

def detail_cash_flow_statement_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}

            article = CashFlowArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.cash_flow_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)
            
            data_index_list = [
                "Net Income", "Depreciation and Amortization", "Deferred Income Tax", 
                "Stock Based Compensation", "Change in Working Capital", "Accounts Receivables", 
                "Inventory", "Accounts Payables", "Other Working Capital", "Other Non Cash Items", 
                "Cash Flow from Operations", "Property, Plant and Equipment", "Acquisitions", 
                "Purchases of Investments", "Sales of Investments", "Other Investing Activities", 
                "Cash Flow from Investing", "Debt Repayment", "Common Stock Issued", 
                "Common Stock Purchased", "Dividends Paid", "Other Financing Activities", 
                "Cash Flow from Financing", "Forex Changes on Cash", "Net Change in Cash", 
                "Cash End of Period", "Cash Beginning of Period", "Operating Cash Flow", 
                "Capital Expenditure", "Free Cash Flow"
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart

        except CashFlowArticle.DoesNotExist:
            raise Http404
        except CashFlowArticle.MultipleObjectsReturned:
            article = CashFlowArticle.objects.filter(slug=slug).first()
        except:
            raise Http404
        
        return render(request, "articles/articles/cash_flow/cash_flow_statement_article.html", context)

#########################################################################################
# Economy
#########################################################################################
def all_economy_articles(request):

    query = request.GET.get('q')
    if query:
        economy_articles = EconomyArticle.published.filter(country__icontains=query)
    else:
        # get all the altman z score articles
        economy_articles = EconomyArticle.published.all()

    # Pagination with 6 posts per page
    paginator = Paginator(economy_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        economy_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        economy_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        economy_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {'economy_articles': economy_articles}

    return render(request, "articles/articles/economy/all_economy_articles.html", context)

def detail_economy_articles(request, slug=None):
    article = None
    context = {}
    if slug is not None:
        try:
            article = EconomyArticle.objects.get(slug=slug)
            context['article'] = article

            data_chart_dict = {
                'Gross domestic product': 'gross_domestic_product_data_annual',
                'Gross domestic product growth': 'gross_domestic_product_growth_data_annual',
                'Gross domestic product forecast': 'gross_domestic_product_forecast_data_annual',
                'Consumer confidence index': 'consumer_confidence_index_data_annual',
                'Business confidence index': 'business_confidence_index_data_annual',
                'Composite leading indicator': 'composite_leading_indicator_data_annual',
                'Consumer price index': 'consumer_price_index_data_annual',
                'Producer price index' :'producer_price_index_data_annual',
                'House prices': 'house_prices_data_annual',
                'Rent prices': 'rent_prices_data_annual',
                'Share prices index': 'share_prices_data_annual',
            }

            for key, value in data_chart_dict.items():
            
                # make query to get the data
                economics_data = Economic.objects.values(value)

                data_dict = economics_data[0][value]

                # transform the query into a dataframe
                df = pd.DataFrame().from_dict(data_dict)

                try:
                    df = df.set_index('index')
                    df = df.loc[:, [article.country]]
                    df = df.astype(float)
                    context[f'{value}_chart'] = create_economic_chart(data_name=key, df=df, country=article.country)

                except Exception:
                    context[f'{value}_chart'] = None

        except EconomyArticle.DoesNotExist:
            raise Http404
        except EconomyArticle.MultipleObjectsReturned:
            article = EconomyArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/economy/economy_article.html", context)
    
#########################################################################################
# Finance Economics
#########################################################################################
def all_economics_finance_articles(request):

    query = request.GET.get('q')
    if query:
        finance_economy_articles = EconomyFinanceArticle.published.filter(country__icontains=query)
    else:
        # get all the altman z score articles
        finance_economy_articles = EconomyFinanceArticle.published.all()

    # Pagination with 6 posts per page
    paginator = Paginator(finance_economy_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        finance_economy_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        finance_economy_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        finance_economy_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {'finance_economy_articles': finance_economy_articles}

    return render(request, "articles/articles/economics_finance/all_finance_economy_articles.html", context)

def detail_economics_finance_articles(request, slug=None):
    article = None
    context = {}
    if slug is not None:
        try:
            article = EconomyFinanceArticle.objects.get(slug=slug)
            context['article'] = article

            data_chart_dict = {
                'Long term interest rate': 'long_term_interest_rate_data_annual',
                'Short term interest rate': 'short_term_interest_rate_data_annual',
                'Narrow and broad money M1': 'narrow_and_broad_money_data_annual',
                'Narrow and broad money M3': 'narrow_and_broad_money_data_annual',
                'Purchasing power parity': 'purchasing_power_parity_data_annual',
                'Exchange rates': 'exchange_rates_data_annual',
            }

            for key, value in data_chart_dict.items():
            
                # make query to get the data
                economics_data = Economic.objects.values(value)

                data_dict = economics_data[0][value]

                # transform the query into a dataframe
                df = pd.DataFrame().from_dict(data_dict)

                try:
                    if key == 'Narrow and broad money M1':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Narrow Money (M1)')"]]
                        df = df.astype(float)
                        context[f'{value}_m1_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Narrow Money (M1)')")

                    elif key == 'Narrow and broad money M3':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Broad Money (M3)')"]]
                        df = df.astype(float)
                        context[f'{value}_m3_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Broad Money (M3)')")

                    else:
                        df = df.set_index('index')
                        df = df.loc[:, [article.country]]
                        df = df.astype(float)
                        context[f'{value}_chart'] = create_economic_chart(data_name=key, df=df, country=article.country)

                except Exception as e:
                    print(e)
                    context[f'{value}_chart'] = None

        except Exception as e:
            print(e)
        except EconomyFinanceArticle.DoesNotExist:
            raise Http404
        except EconomyFinanceArticle.MultipleObjectsReturned:
            article = EconomyFinanceArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/economics_finance/detail_economy_finance_article.html", context)
    
#########################################################################################
# Efficiency Ratios
#########################################################################################
def all_efficiency_ratios_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    efficiency_articles = EfficiencyStatementArticle.published.all()

    for key, value in filters.items():
        if value:
            efficiency_articles = efficiency_articles.filter(**{key: value})

    industries = EfficiencyStatementArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = EfficiencyStatementArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(efficiency_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        efficiency_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        efficiency_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        efficiency_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'efficiency_articles': efficiency_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/efficiency_ratios/all_efficiency_articles.html", context)

def detail_efficiency_ratios_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = EfficiencyStatementArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.efficiency_data_annual)
            df = pd.DataFrame(data)
            
            data_index_list = [
                'Days of Inventory Outstanding', 'Days of Sales Outstanding',
                'Operating Cycle', 'Days of Accounts Payable Outstanding',
                'Cash Conversion Cycle', 'Cash Conversion Efficiency',
                'Receivables Turnover', 'Inventory Turnover Ratio',
                'Accounts Payable Turnover Ratio', 'SGA-to-Revenue Ratio',
                'Fixed Asset Turnover', 'Asset Turnover Ratio', 'Operating Ratio'
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
     
        except EfficiencyStatementArticle.DoesNotExist:
            raise Http404
        except EfficiencyStatementArticle.MultipleObjectsReturned:
            article = EfficiencyStatementArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/efficiency_ratios/efficiency_ratios_article.html", context)
    
#########################################################################################
# Enterprise Breakdown Model
#########################################################################################
def all_EV_breakdown_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    EV_breakdown_articles = EnterpriseBreakdownArticle.published.all()

    for key, value in filters.items():
        if value:
            EV_breakdown_articles = EV_breakdown_articles.filter(**{key: value})

    industries = EnterpriseBreakdownArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = EnterpriseBreakdownArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(EV_breakdown_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        EV_breakdown_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        EV_breakdown_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        EV_breakdown_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'EV_breakdown_articles': EV_breakdown_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/enterprise_breakdown/all_EV_breakdown_articles.html", context)

def detail_EV_breakdown_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = EnterpriseBreakdownArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.ev_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            data_index_list = [
                "Share Price", "Market Capitalization", 
                "Total Debt", "Minority Interest", 
                "Preferred Equity", "Cash and Cash Equivalents",
                "Enterprise Value"
                ]
            
            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart

        except EnterpriseBreakdownArticle.DoesNotExist:
            raise Http404
        except EnterpriseBreakdownArticle.MultipleObjectsReturned:
            article = EnterpriseBreakdownArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/enterprise_breakdown/enterprise_breakdown_article.html", context)
    
#########################################################################################
# Extended Dupont Model
#########################################################################################
def all_extended_dupont_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    extended_dupont_articles = ExtendedDupontArticle.published.all()

    for key, value in filters.items():
        if value:
            extended_dupont_articles = extended_dupont_articles.filter(**{key: value})

    industries = ExtendedDupontArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = ExtendedDupontArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(extended_dupont_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        extended_dupont_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        extended_dupont_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        extended_dupont_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'extended_dupont_articles': extended_dupont_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/extended_dupont/all_extended_dupont_articles.html", context)

def detail_extended_dupont_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = ExtendedDupontArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.dupont_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            data_index_list = [
                'Interest Burden Ratio', 'Tax Burden Ratio',
                'Operating Profit Margin', 'Asset Turnover', 
                'Equity Multiplier', 'Return on Equity'
                ]
            
            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart    

        except ExtendedDupontArticle.DoesNotExist:
            raise Http404
        except ExtendedDupontArticle.MultipleObjectsReturned:
            article = ExtendedDupontArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/extended_dupont/extended_dupont_article.html", context)
    
#########################################################################################
# Government
#########################################################################################
def all_government_articles(request):

    query = request.GET.get('q')
    if query:
        government_articles = GovernmentArticle.published.filter(country__icontains=query)
    else:
        # get all the altman z score articles
        government_articles = GovernmentArticle.published.all()

    # Pagination with 6 posts per page
    paginator = Paginator(government_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        government_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        government_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        government_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {'government_articles': government_articles}

    return render(request, "articles/articles/government/all_government_articles.html", context)

def detail_government_articles(request, slug=None):
    article = None
    context = {}
    if slug is not None:
        try:
            article = GovernmentArticle.objects.get(slug=slug)
            context['article'] = article

            data_chart_dict = {
                "Deficit as percent of GDP": "government_statistics_data_annual",
                "Revenue as percent of GDP": "government_statistics_data_annual",
                "Spending as percent of GDP": "government_statistics_data_annual",
                "Debt as percent of GDP": "government_statistics_data_annual",
                "Financial Wealth as percent of GDP": "government_statistics_data_annual",
                "Production Costs as percent of GDP": "government_statistics_data_annual",
                "Trust in Government": "trust_in_government_spending_data_annual",
            }

            for key, value in data_chart_dict.items():
            
                # make query to get the data
                economics_data = Economic.objects.values(value)

                data_dict = economics_data[0][value]

                # transform the query into a dataframe
                df = pd.DataFrame().from_dict(data_dict)

                try:
                    if key == 'Deficit as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Deficit')"]]
                        df = df.astype(float)
                        context[f'{value}_deficit_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Deficit')")

                    elif key == 'Revenue as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Revenue')"]]
                        df = df.astype(float)
                        context[f'{value}_revenue_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Revenue')")

                    elif key == 'Spending as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Spending')"]]
                        df = df.astype(float)
                        context[f'{value}_spending_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Spending')")

                    elif key == 'Debt as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Debt')"]]
                        df = df.astype(float)
                        context[f'{value}_debt_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Debt')")

                    elif key == 'Financial Wealth as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Financial Wealth')"]]
                        df = df.astype(float)
                        context[f'{value}_wealth_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Financial Wealth')")

                    elif key == 'Production Costs as percent of GDP':
                        df = df.set_index("('index', '')")
                        df = df.loc[:, [f"('{article.country}', 'Production Costs')"]]
                        df = df.astype(float)
                        context[f'{value}_production_gdp_chart'] = create_economic_chart(data_name=key, df=df, country=f"('{article.country}', 'Production Costs')")

                    else:
                        df = df.set_index('index')
                        df = df.loc[:, [article.country]]
                        df = df.astype(float)
                        context[f'{value}_chart'] = create_economic_chart(data_name=key, df=df, country=article.country)

                except Exception as e:
                    print(e)
                    context[f'{value}_chart'] = None

        except GovernmentArticle.DoesNotExist:
            raise Http404
        except GovernmentArticle.MultipleObjectsReturned:
            article = GovernmentArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/government/detail_government_article.html", context)

#########################################################################################
# Industry Analysis
#########################################################################################
def all_industry_articles(request):

    filters = {
        'industry__exact': request.GET.get('q_industry'),
        'country__icontains': request.GET.get('q_country')
    }

    industry_articles = IndustryArticle.published.all()

    for key, value in filters.items():
        if value:
            industry_articles = industry_articles.filter(**{key: value})

    industries = IndustryArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')

    # Pagination with 6 posts per page
    paginator = Paginator(industry_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        industry_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        industry_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        industry_articles = paginator.page(1)

    context = {
        'industry_articles': industry_articles,
        'industries': industries
    }

    return render(request, "articles/articles/industry/all_industry_articles.html", context)

def detail_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = IndustryArticle.objects.get(slug=slug)

            data_json = article.sector_data_annual

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)

            # Convertir le dictionnaire en DataFrame
            df = pd.DataFrame(data)

            # Définir l'index du DataFrame
            df.set_index("index", inplace=True)
            df = df.astype(float)

            # create all the chart for the web page
            revenue_chart = create_df_chart(
                data_name='Revenue', 
                df=df
                )
            
            # create all the chart for the web page
            gross_profit_chart = create_df_chart(
                data_name='Gross Profit', 
                df=df
                )
            
            # create all the chart for the web page
            net_income_chart = create_df_chart(
                data_name='Net Income', 
                df=df
                )
            
            # create all the chart for the web page
            ebitda_chart = create_df_chart(
                data_name='EBITDA', 
                df=df
                )
            
            # create all the chart for the web page
            total_assets_chart = create_df_chart(
                data_name='Total Assets', 
                df=df
                )
            
            # create all the chart for the web page
            total_liabilities_chart = create_df_chart(
                data_name='Total Liabilities', 
                df=df
                )
            
            # create all the chart for the web page
            total_equity_chart = create_df_chart(
                data_name='Total Equity', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_chart = create_df_chart(
                data_name='Cash Flow from Operations', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_chart = create_df_chart(
                data_name='Cash Flow from Investing', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_chart = create_df_chart(
                data_name='Cash Flow from Financing', 
                df=df
                )
            
            # create all the chart for the web page
            net_profit_margin_chart = create_df_chart(
                data_name='Net Profit Margin', 
                df=df
                )
            
            # create all the chart for the web page
            ROA_chart = create_df_chart(
                data_name='Return on Assets', 
                df=df
                )
            
            # create all the chart for the web page
            ROE_chart = create_df_chart(
                data_name='Return on Equity', 
                df=df
                )
            
            # create all the chart for the web page
            current_ratio_chart = create_df_chart(
                data_name='Current Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            quick_ratio_chart = create_df_chart(
                data_name='Quick Ratio', 
                df=df
                )
            
             # create all the chart for the web page
            debt_equity_chart = create_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            debt_service_coverage_chart = create_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            price_earnings_chart = create_df_chart(
                data_name='Price-to-Earnings', 
                df=df
                )
            
        except IndustryArticle.DoesNotExist:
            raise Http404
        except IndustryArticle.MultipleObjectsReturned:
            article = IndustryArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/industry/industry_article.html", context)
    
#########################################################################################
# Income Statement analysis
#########################################################################################
def all_income_statement_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    income_statement_articles = IncomeStatementArticle.published.all()

    for key, value in filters.items():
        if value:
            income_statement_articles = income_statement_articles.filter(**{key: value})

    industries = IncomeStatementArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = IncomeStatementArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(income_statement_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        income_statement_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        income_statement_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        income_statement_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'income_statement_articles': income_statement_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/income_statement/all_income_statement_articles.html", context)

def detail_income_statement_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}

            article = IncomeStatementArticle.objects.get(slug=slug)
            context['article'] = article
            
            # Convertir le JSON en dictionnaire
            data = json.loads(article.income_statement_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            data_index_list = [
                "Revenue", "Cost of Goods Sold", "Gross Profit", "Gross Profit Ratio", 
                "Research and Development Expenses", "General and Administrative Expenses", 
                "Selling and Marketing Expenses", "Selling, General and Administrative Expenses", 
                "Other Expenses", "Operating Expenses", "Cost and Expenses", "Interest Income", 
                "Interest Expense", "Depreciation and Amortization", "EBITDA", "EBITDA Ratio", 
                "Operating Income", "Operating Income Ratio", "Total Other Income", "Income Before Tax", 
                "Income Before Tax Ratio", "Income Tax Expense", "Net Income", "Net Income Ratio", "EPS", 
                "EPS Diluted", "Weighted Average Shares", "Weighted Average Shares Diluted"
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart

        except IncomeStatementArticle.DoesNotExist:
            raise Http404
        except IncomeStatementArticle.MultipleObjectsReturned:
            article = IncomeStatementArticle.objects.filter(slug=slug).first()
        except:
            raise Http404
        
        return render(request, "articles/articles/income_statement/income_statement_article.html", context)
    
#########################################################################################
# Jobs
#########################################################################################
def all_jobs_articles(request):

    query = request.GET.get('q')
    if query:
        jobs_articles = JobsArticle.published.filter(country__icontains=query)
    else:
        # get all the altman z score articles
        jobs_articles = JobsArticle.published.all()

    # Pagination with 6 posts per page
    paginator = Paginator(jobs_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        jobs_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        jobs_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        jobs_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {'jobs_articles': jobs_articles}

    return render(request, "articles/articles/jobs/all_jobs_articles.html", context)

def detail_jobs_articles(request, slug=None):
    article = None
    context = {}
    if slug is not None:
        try:
            article = JobsArticle.objects.get(slug=slug)
            context['article'] = article

            data_chart_dict = {
                "Unemployment Rates": "unemployment_rate_data_annual",
                "Labour Productivity": "labour_productivity_data_annual",
                "Income Inequality": "income_inequality_data_annual",
            }

            for key, value in data_chart_dict.items():
            
                # make query to get the data
                economics_data = Economic.objects.values(value)

                data_dict = economics_data[0][value]

                # transform the query into a dataframe
                df = pd.DataFrame().from_dict(data_dict)

                try:
                    df = df.set_index('index')
                    df = df.loc[:, [article.country]]
                    df = df.astype(float)
                    context[f'{value}_chart'] = create_economic_chart(data_name=key, df=df, country=article.country)

                except Exception as e:
                    print(e)
                    context[f'{value}_chart'] = None

        except JobsArticle.DoesNotExist:
            raise Http404
        except JobsArticle.MultipleObjectsReturned:
            article = JobsArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/jobs/detail_jobs_article.html", context)
    
#########################################################################################
# Liquidity Ratios
#########################################################################################
def all_liquidity_ratios_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }


    # get all the altman z score articles
    liquidity_articles = LiquidityRatiostArticle.published.all()

    for key, value in filters.items():
        if value:
            liquidity_articles = liquidity_articles.filter(**{key: value})

    industries = EfficiencyStatementArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = EfficiencyStatementArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(liquidity_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        liquidity_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        liquidity_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        liquidity_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'liquidity_articles': liquidity_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/liquidity_ratios/all_liquidity_articles.html", context)

def detail_liquidity_ratios_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = LiquidityRatiostArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.liquidity_data_annual)
            df = pd.DataFrame(data)

            data_index_list = [
                'Current Ratio', 'Quick Ratio', 'Cash Ratio', 'Working Capital',
                'Operating Cash Flow Ratio', 'Operating Cash Flow to Sales Ratio',
                'Short Term Coverage Ratio'
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
            
            
        except LiquidityRatiostArticle.DoesNotExist:
            raise Http404
        except LiquidityRatiostArticle.MultipleObjectsReturned:
            article = LiquidityRatiostArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404
       
        return render(request, "articles/articles/liquidity_ratios/liquidity_ratios_article.html", context)   
    
#########################################################################################
# New
#########################################################################################
def all_news_articles(request):

    filters = {
        'title__icontains': request.GET.get('q_title'),
        'tags__name__icontains': request.GET.get('q_tags'),
    }

    # get all the altman z score articles
    news_articles = NewsArticle.published.all()

    for key, value in filters.items():
        if value:
            news_articles = news_articles.filter(**{key: value})

    # Pagination with 6 posts per page
    paginator = Paginator(news_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        news_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        news_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        news_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'news_articles': news_articles,
        }

    return render(request, "articles/articles/news/all_news_articles.html", context)

def detail_news_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = NewsArticle.objects.get(slug=slug)
            context['article'] = article

        except NewsArticle.DoesNotExist:
            raise Http404
        except NewsArticle.MultipleObjectsReturned:
            article = NewsArticle.objects.filter(slug=slug).first()
        except:
            raise Http404

        return render(request, "articles/articles/news/news_article.html", context)

#########################################################################################
# Performance analysis
#########################################################################################
def all_performance_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    performance_articles = PerformanceArticle.published.all()

    for key, value in filters.items():
        if value:
            performance_articles = performance_articles.filter(**{key: value})

    industries = PerformanceArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = PerformanceArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')


    # stock all the articles in a dict
    context = {
        'performance_articles': performance_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/performance/all_performance_articles.html", context)

def detail_performance_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = PerformanceArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.performance_data_annual)
            df = pd.DataFrame(data)
            
            
            data_index_list = [
                'Gross Margin', 'Operating Margin', 'Net Profit Margin',
                'Interest Coverage Ratio', 'Income Before Tax Profit Margin',
                'Effective Tax Rate', 'Return on Assets', 'Return on Equity',
                'Return on Invested Capital', 'Return on Capital Employed',
                'Return on Tangible Assets', 'Income Quality Ratio',
                'Net Income per EBT', 'Free Cash Flow to Operating Cash Flow Ratio',
                'EBT to EBIT Ratio', 'EBIT to Revenue'
            ]


            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
            

        except PerformanceArticle.DoesNotExist:
            raise Http404
        except PerformanceArticle.MultipleObjectsReturned:
            article = PerformanceArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/performance/performance_article.html", context)

#########################################################################################
# Profitability Ratios
#########################################################################################
def all_profitability_ratios_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    profitability_articles = ProfitabilityRatiosArticle.published.all()

    for key, value in filters.items():
        if value:
            profitability_articles = profitability_articles.filter(**{key: value})

    industries = ProfitabilityRatiosArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = ProfitabilityRatiosArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(profitability_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        profitability_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        profitability_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        profitability_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'profitability_articles': profitability_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/profitability_ratios/all_profitability_articles.html", context)

def detail_profitability_ratios_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = ProfitabilityRatiosArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.profitability_data_annual)
            df = pd.DataFrame(data)

            data_index_list = [
                'Gross Margin', 'Operating Margin', 'Net Profit Margin',
                'Interest Coverage Ratio', 'Income Before Tax Profit Margin',
                'Effective Tax Rate', 'Return on Assets', 'Return on Equity',
                'Return on Invested Capital', 'Return on Capital Employed',
                'Return on Tangible Assets', 'Income Quality Ratio',
                'Net Income per EBT', 'Free Cash Flow to Operating Cash Flow Ratio',
                'EBT to EBIT Ratio', 'EBIT to Revenue'
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart

        except ProfitabilityRatiosArticle.DoesNotExist:
            raise Http404
        except ProfitabilityRatiosArticle.MultipleObjectsReturned:
            article = ProfitabilityRatiosArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404
        
        return render(request, "articles/articles/profitability_ratios/profitability_ratios_article.html", context)

#########################################################################################
# Risk Ratios
#########################################################################################
def all_risk_articles(request):

    # get all the altman z score articles
    risk_articles = RiskValueArticle.published.all()

    # stock all the articles in a dict
    context = {'risk_articles': risk_articles}

    return render(request, "articles/articles/all_risk_articles.html", context)

def detail_risk_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = RiskValueArticle.objects.get(slug=slug)
            
            fields = ['value_at_risk_data_annual', 'conditional_value_at_risk_data_annual', 
                      'entropic_value_at_risk_data_annual', 'maximum_drawdown_data_annual', 
                      'ulcer_index_data_annual', 'garch_data_annual', 
                      'garch_forecast_data_annual', 'skewness_data_annual', 
                      'kurtosis_data_annual'
                      ]
            stock_data = Stock.objects.filter(symbol=article.symbol).values(*fields)

            stock_data_list = list(stock_data)

            if stock_data_list:
                stock_data_dict = stock_data_list[0]
            else:
                stock_data_dict = {}
            
            context = {}
            context['article'] = article

            for data in fields:
                table_data = stock_data_dict.get(data, {})
                df = pd.DataFrame(table_data)

                if 'index' in df.columns:
                    df.set_index('index', inplace=True)

                if 'level_1' in df.columns:
                    df.set_index('level_1', inplace=True)
                
                if 'level_0' in df.columns:
                    df = df.drop(columns=["level_0"])

                chart_data = create_risk_chart(data_name=fields, df=df.astype(float), symbol="AAPL")

                context[f"{data}_chart"] = chart_data
            

        except WaccModelArticle.DoesNotExist:
            raise Http404
        except WaccModelArticle.MultipleObjectsReturned:
            article = WaccModelArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/risk/risk_article.html", context)
    
#########################################################################################
# Solvency Ratios
#########################################################################################
def all_solvency_ratios_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    solvency_articles = SolvencyRatiosArticle.published.all()

    for key, value in filters.items():
        if value:
            solvency_articles = solvency_articles.filter(**{key: value})

    industries = SolvencyRatiosArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = SolvencyRatiosArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(solvency_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        solvency_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        solvency_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        solvency_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'solvency_articles': solvency_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/solvency_ratios/all_solvency_articles.html", context)

def detail_solvency_ratios_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = SolvencyRatiosArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.solvency_data_annual)
            df = pd.DataFrame(data)

            data_index_list = [
                'Debt-to-Assets Ratio', 'Debt-to-Equity Ratio',
                'Debt Service Coverage Ratio', 'Equity Multiplier',
                'Free Cash Flow Yield', 'Net-Debt to EBITDA Ratio',
                'Cash Flow Coverage Ratio', 'CAPEX Coverage Ratio',
                'Dividend CAPEX Coverage Ratio'
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
            
        except SolvencyRatiosArticle.DoesNotExist:
            raise Http404
        except SolvencyRatiosArticle.MultipleObjectsReturned:
            article = SolvencyRatiosArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404

        return render(request, "articles/articles/solvency_ratios/solvency_ratios_article.html", context)
    
#########################################################################################
# Sector Analysis
#########################################################################################
def all_sector_articles(request):

    filters = {
        'sector__exact': request.GET.get('q_sector'),
        'country__icontains': request.GET.get('q_country')
    }

    # get all the altman z score articles
    sector_articles = SectorArticle.published.all()

    for key, value in filters.items():
        if value:
            sector_articles = sector_articles.filter(**{key: value})

    sectors = SectorArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(sector_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        sector_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        sector_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        sector_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'sector_articles': sector_articles,
        'sectors': sectors
        }

    return render(request, "articles/articles/sector/all_sector_articles.html", context)

def detail_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = SectorArticle.objects.get(slug=slug)

            data_json = article.sector_data_annual

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)

            # Convertir le dictionnaire en DataFrame
            df = pd.DataFrame(data)

            # Définir l'index du DataFrame
            df.set_index("index", inplace=True)
            df = df.astype(float)

            # create all the chart for the web page
            revenue_chart = create_df_chart(
                data_name='Revenue', 
                df=df
                )
            
            # create all the chart for the web page
            gross_profit_chart = create_df_chart(
                data_name='Gross Profit', 
                df=df
                )
            
            # create all the chart for the web page
            net_income_chart = create_df_chart(
                data_name='Net Income', 
                df=df
                )
            
            # create all the chart for the web page
            ebitda_chart = create_df_chart(
                data_name='EBITDA', 
                df=df
                )
            
            # create all the chart for the web page
            total_assets_chart = create_df_chart(
                data_name='Total Assets', 
                df=df
                )
            
            # create all the chart for the web page
            total_liabilities_chart = create_df_chart(
                data_name='Total Liabilities', 
                df=df
                )
            
            # create all the chart for the web page
            total_equity_chart = create_df_chart(
                data_name='Total Equity', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_chart = create_df_chart(
                data_name='Cash Flow from Operations', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_chart = create_df_chart(
                data_name='Cash Flow from Investing', 
                df=df
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_chart = create_df_chart(
                data_name='Cash Flow from Financing', 
                df=df
                )
            
            # create all the chart for the web page
            net_profit_margin_chart = create_df_chart(
                data_name='Net Profit Margin', 
                df=df
                )
            
            # create all the chart for the web page
            ROA_chart = create_df_chart(
                data_name='Return on Assets', 
                df=df
                )
            
            # create all the chart for the web page
            ROE_chart = create_df_chart(
                data_name='Return on Equity', 
                df=df
                )
            
            # create all the chart for the web page
            current_ratio_chart = create_df_chart(
                data_name='Current Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            quick_ratio_chart = create_df_chart(
                data_name='Quick Ratio', 
                df=df
                )
            
             # create all the chart for the web page
            debt_equity_chart = create_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            debt_service_coverage_chart = create_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=df
                )
            
            # create all the chart for the web page
            price_earnings_chart = create_df_chart(
                data_name='Price-to-Earnings', 
                df=df
                )
            
        except SectorArticle.DoesNotExist:
            raise Http404
        except SectorArticle.MultipleObjectsReturned:
            article = SectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/sector/sector_article.html", context)
    
#########################################################################################
# Compagny Sector Analysis
#########################################################################################
def all_compagny_sector_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'sector__icontains': request.GET.get('q_sector'),
        'country__icontains': request.GET.get('q_country'),
    }

    # get all the altman z score articles
    compagny_sector_articles = CompagnySectorArticle.published.all()

    for key, value in filters.items():
        if value:
            compagny_sector_articles = compagny_sector_articles.filter(**{key: value})

    sectors = CompagnySectorArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(compagny_sector_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        compagny_sector_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        compagny_sector_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        compagny_sector_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'compagny_sector_articles': compagny_sector_articles,
        'sectors': sectors
        }

    return render(request, "articles/articles/compagny_sector/all_compagny_sector_articles.html", context)

def detail_compagny_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = CompagnySectorArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)

            # Convertir le dictionnaire en DataFrame
            df = pd.DataFrame(data)
    
            # Définir l'index du DataFrame
            df.set_index("index", inplace=True)
            df = df.astype(float)
            print(df)

            # create all the chart for the web page
            revenue_chart = create_df_compagny_sector_chart(
                data_name='Revenue', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            gross_profit_chart = create_df_compagny_sector_chart(
                data_name='Gross Profit', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            net_income_chart = create_df_compagny_sector_chart(
                data_name='Net Income', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ebitda_chart = create_df_compagny_sector_chart(
                data_name='EBITDA', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_assets_chart = create_df_compagny_sector_chart(
                data_name='Total Assets', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_liabilities_chart = create_df_compagny_sector_chart(
                data_name='Total Liabilities', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_equity_chart = create_df_compagny_sector_chart(
                data_name='Total Equity', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_chart = create_df_compagny_sector_chart(
                data_name='Cash Flow from Operations', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_chart = create_df_compagny_sector_chart(
                data_name='Cash Flow from Investing', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_chart = create_df_compagny_sector_chart(
                data_name='Cash Flow from Financing', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            net_profit_margin_chart = create_df_compagny_sector_chart(
                data_name='Net Profit Margin', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ROA_chart = create_df_compagny_sector_chart(
                data_name='Return on Assets', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ROE_chart = create_df_compagny_sector_chart(
                data_name='Return on Equity', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            current_ratio_chart = create_df_compagny_sector_chart(
                data_name='Current Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            quick_ratio_chart = create_df_compagny_sector_chart(
                data_name='Quick Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
             # create all the chart for the web page
            debt_equity_chart = create_df_compagny_sector_chart(
                data_name='Debt-to-Equity Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            debt_service_coverage_chart = create_df_compagny_sector_chart(
                data_name='Debt Service Coverage Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            price_earnings_chart = create_df_compagny_sector_chart(
                data_name='Price-to-Earnings', 
                df=df,
                ticker=article.symbol.symbol
                )
            
        except Exception as e:
            print(e)
        except CompagnySectorArticle.DoesNotExist:
            raise Http404
        except CompagnySectorArticle.MultipleObjectsReturned:
            article = CompagnySectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/compagny_sector/compagny_sector_article.html", context)
    
#########################################################################################
# Compagny Sector Analysis
#########################################################################################
def all_biggest_country_sector_articles(request):

    # get all the altman z score articles
    biggest_countries_sector_articles = BiggestSectorArticle.published.all()

    # stock all the articles in a dict
    context = {'biggest_countries_sector_articles': biggest_countries_sector_articles}

    return render(request, "articles/articles/all_biggest_country_sector_articles.html", context)

def detail_biggest_country_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = BiggestSectorArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            print(price_earnings_df)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except BiggestSectorArticle.DoesNotExist:
            raise Http404
        except BiggestSectorArticle.MultipleObjectsReturned:
            article = BiggestSectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/biggest_country_sector/biggest_country_sector_article.html", context)
    
#########################################################################################
# Top Countries Industry Analysis
#########################################################################################
def all_top_country_industry_articles(request):

    # get all the altman z score articles
    top_countries_industry_articles = TopCountryIndustryArticle.published.all()

    # stock all the articles in a dict
    context = {'top_countries_industry_articles': top_countries_industry_articles}

    return render(request, "articles/articles/all_top_country_industry_articles.html", context)

def detail_top_country_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopCountryIndustryArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            print(price_earnings_df)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopCountryIndustryArticle.DoesNotExist:
            raise Http404
        except TopCountryIndustryArticle.MultipleObjectsReturned:
            article = TopCountryIndustryArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_country_industry/top_country_industry_article.html", context)
    
#########################################################################################
# Top Compagny per country Industry Analysis
#########################################################################################
def all_top_compagny_country_industry_articles(request):

    # get all the altman z score articles
    top_compagny_countries_industry_articles = TopCompagnyCountryIndustryArticle.published.all()

    # stock all the articles in a dict
    context = {'top_compagny_countries_industry_articles': top_compagny_countries_industry_articles}

    return render(request, "articles/articles/all_top_compagny_country_industry_articles.html", context)

def detail_top_compagny_country_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopCompagnyCountryIndustryArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_df.columns = revenue_df.columns.str.replace(" Revenue", "", regex=False)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_df.columns = gross_profit_df.columns.str.replace(" Gross Profit", "", regex=False)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_df.columns = net_income_df.columns.str.replace(" Net Income", "", regex=False)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_df.columns = ebitda_df.columns.str.replace(" EBITDA", "", regex=False)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_df.columns = total_assets_df.columns.str.replace(" Total Assets", "", regex=False)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_df.columns = total_liabilities_df.columns.str.replace(" Total Liabilities", "", regex=False)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_df.columns = total_equity_df.columns.str.replace(" Total Equity", "", regex=False)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_df.columns = cash_flow_from_operations_df.columns.str.replace(" Cash Flow from Operations", "", regex=False)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_df.columns = cash_flow_from_investing_df.columns.str.replace(" Cash Flow from Investing", "", regex=False)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_df.columns = cash_flow_from_financing_df.columns.str.replace(" Cash Flow from Financing", "", regex=False)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_df.columns = net_profit_margin_df.columns.str.replace(" Net Profit Margin", "", regex=False)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_df.columns = ROA_df.columns.str.replace(" Return on Assets", "", regex=False)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_df.columns = ROE_df.columns.str.replace(" Return on Equity", "", regex=False)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_df.columns = current_ratio_df.columns.str.replace(" Current Ratio", "", regex=False)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_df.columns = quick_ratio_df.columns.str.replace(" Quick Ratio", "", regex=False)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_df.columns = debt_equity_df.columns.str.replace(" Debt-to-Equity Ratio", "", regex=False)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_df.columns = debt_service_df.columns.str.replace(" Debt Service Coverage Ratio", "", regex=False)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            price_earnings_df.columns = price_earnings_df.columns.str.replace(" Price-to-Earnings", "", regex=False)
            print(price_earnings_df)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopCompagnyCountryIndustryArticle.DoesNotExist:
            raise Http404
        except TopCompagnyCountryIndustryArticle.MultipleObjectsReturned:
            article = TopCompagnyCountryIndustryArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_country_industry/top_country_industry_article.html", context)

#########################################################################################
# Top Countries Sector Analysis
#########################################################################################
def all_top_country_sector_articles(request):

    # get all the altman z score articles
    top_countries_sector_articles = TopCountrySectorArticle.published.all()

    # stock all the articles in a dict
    context = {'top_countries_sector_articles': top_countries_sector_articles}

    return render(request, "articles/articles/all_top_country_sector_articles.html", context)

def detail_top_country_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopCountrySectorArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            print(price_earnings_df)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopCountrySectorArticle.DoesNotExist:
            raise Http404
        except TopCountrySectorArticle.MultipleObjectsReturned:
            article = TopCountrySectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_country_sector/top_country_sector_article.html", context)
    
#########################################################################################
# Top Compagny per country Sector Analysis
#########################################################################################
def all_top_compagny_country_sector_articles(request):

    # get all the altman z score articles
    top_compagny_countries_sector_articles = TopCompagnyCountrySectorArticle.published.all()

    # stock all the articles in a dict
    context = {'top_compagny_countries_sector_articles': top_compagny_countries_sector_articles}

    return render(request, "articles/articles/all_top_compagny_country_sector_articles.html", context)

def detail_top_compagny_country_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopCompagnyCountrySectorArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_df.columns = revenue_df.columns.str.replace(" Revenue", "", regex=False)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_df.columns = gross_profit_df.columns.str.replace(" Gross Profit", "", regex=False)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_df.columns = net_income_df.columns.str.replace(" Net Income", "", regex=False)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_df.columns = ebitda_df.columns.str.replace(" EBITDA", "", regex=False)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_df.columns = total_assets_df.columns.str.replace(" Total Assets", "", regex=False)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_df.columns = total_liabilities_df.columns.str.replace(" Total Liabilities", "", regex=False)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_df.columns = total_equity_df.columns.str.replace(" Total Equity", "", regex=False)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_df.columns = cash_flow_from_operations_df.columns.str.replace(" Cash Flow from Operations", "", regex=False)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_df.columns = cash_flow_from_investing_df.columns.str.replace(" Cash Flow from Investing", "", regex=False)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_df.columns = cash_flow_from_financing_df.columns.str.replace(" Cash Flow from Financing", "", regex=False)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_df.columns = net_profit_margin_df.columns.str.replace(" Net Profit Margin", "", regex=False)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_df.columns = ROA_df.columns.str.replace(" Return on Assets", "", regex=False)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_df.columns = ROE_df.columns.str.replace(" Return on Equity", "", regex=False)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_df.columns = current_ratio_df.columns.str.replace(" Current Ratio", "", regex=False)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_df.columns = quick_ratio_df.columns.str.replace(" Quick Ratio", "", regex=False)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_df.columns = debt_equity_df.columns.str.replace(" Debt-to-Equity Ratio", "", regex=False)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_df.columns = debt_service_df.columns.str.replace(" Debt Service Coverage Ratio", "", regex=False)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            price_earnings_df.columns = price_earnings_df.columns.str.replace(" Price-to-Earnings", "", regex=False)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopCompagnyCountrySectorArticle.DoesNotExist:
            raise Http404
        except TopCompagnyCountrySectorArticle.MultipleObjectsReturned:
            article = TopCompagnyCountrySectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_compagny_country_sector/top_compagny_country_sector_article.html", context)
    
#########################################################################################
# Top Compagny per country industry Analysis
#########################################################################################
def all_top_growth_industry_articles(request):

    # get all the altman z score articles
    top_growth_compagny_industry_articles = TopGrowthCompagnyIndustryArticle.published.all()

    # stock all the articles in a dict
    context = {'top_growth_compagny_industry_articles': top_growth_compagny_industry_articles}

    return render(request, "articles/articles/all_top_growth_compagny_industry_articles.html", context)

def detail_top_growth_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopGrowthCompagnyIndustryArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_df.columns = revenue_df.columns.str.replace(" Revenue", "", regex=False)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_df.columns = gross_profit_df.columns.str.replace(" Gross Profit", "", regex=False)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_df.columns = net_income_df.columns.str.replace(" Net Income", "", regex=False)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_df.columns = ebitda_df.columns.str.replace(" EBITDA", "", regex=False)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_df.columns = total_assets_df.columns.str.replace(" Total Assets", "", regex=False)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_df.columns = total_liabilities_df.columns.str.replace(" Total Liabilities", "", regex=False)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_df.columns = total_equity_df.columns.str.replace(" Total Equity", "", regex=False)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_df.columns = cash_flow_from_operations_df.columns.str.replace(" Cash Flow from Operations", "", regex=False)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_df.columns = cash_flow_from_investing_df.columns.str.replace(" Cash Flow from Investing", "", regex=False)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_df.columns = cash_flow_from_financing_df.columns.str.replace(" Cash Flow from Financing", "", regex=False)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_df.columns = net_profit_margin_df.columns.str.replace(" Net Profit Margin", "", regex=False)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_df.columns = ROA_df.columns.str.replace(" Return on Assets", "", regex=False)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_df.columns = ROE_df.columns.str.replace(" Return on Equity", "", regex=False)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_df.columns = current_ratio_df.columns.str.replace(" Current Ratio", "", regex=False)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_df.columns = quick_ratio_df.columns.str.replace(" Quick Ratio", "", regex=False)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_df.columns = debt_equity_df.columns.str.replace(" Debt-to-Equity Ratio", "", regex=False)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_df.columns = debt_service_df.columns.str.replace(" Debt Service Coverage Ratio", "", regex=False)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            price_earnings_df.columns = price_earnings_df.columns.str.replace(" Price-to-Earnings", "", regex=False)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopGrowthCompagnyIndustryArticle.DoesNotExist:
            raise Http404
        except TopGrowthCompagnyIndustryArticle.MultipleObjectsReturned:
            article = TopGrowthCompagnyIndustryArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_growth_compagny_industry/top_growth_compagny_industry_article.html", context)
    
#########################################################################################
# Top Compagny per country Sector Analysis
#########################################################################################
def all_top_growth_sector_articles(request):

    # get all the altman z score articles
    top_growth_compagny_sector_articles = TopGrowthCompagnySectorArticle.published.all()

    # stock all the articles in a dict
    context = {'top_growth_compagny_sector_articles': top_growth_compagny_sector_articles}

    return render(request, "articles/articles/all_top_growth_compagny_sector_articles.html", context)

def detail_top_growth_sector_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = TopGrowthCompagnySectorArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)

            try:
                df.set_index('index', inplace=True)
            except Exception:
                pass

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_df.columns = revenue_df.columns.str.replace(" Revenue", "", regex=False)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_df.columns = gross_profit_df.columns.str.replace(" Gross Profit", "", regex=False)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_df.columns = net_income_df.columns.str.replace(" Net Income", "", regex=False)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_df.columns = ebitda_df.columns.str.replace(" EBITDA", "", regex=False)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_df.columns = total_assets_df.columns.str.replace(" Total Assets", "", regex=False)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_df.columns = total_liabilities_df.columns.str.replace(" Total Liabilities", "", regex=False)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_df.columns = total_equity_df.columns.str.replace(" Total Equity", "", regex=False)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_df.columns = cash_flow_from_operations_df.columns.str.replace(" Cash Flow from Operations", "", regex=False)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_df.columns = cash_flow_from_investing_df.columns.str.replace(" Cash Flow from Investing", "", regex=False)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_df.columns = cash_flow_from_financing_df.columns.str.replace(" Cash Flow from Financing", "", regex=False)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_df.columns = net_profit_margin_df.columns.str.replace(" Net Profit Margin", "", regex=False)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_df.columns = ROA_df.columns.str.replace(" Return on Assets", "", regex=False)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_df.columns = ROE_df.columns.str.replace(" Return on Equity", "", regex=False)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_df.columns = current_ratio_df.columns.str.replace(" Current Ratio", "", regex=False)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_df.columns = quick_ratio_df.columns.str.replace(" Quick Ratio", "", regex=False)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_df.columns = debt_equity_df.columns.str.replace(" Debt-to-Equity Ratio", "", regex=False)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_df.columns = debt_service_df.columns.str.replace(" Debt Service Coverage Ratio", "", regex=False)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            price_earnings_df.columns = price_earnings_df.columns.str.replace(" Price-to-Earnings", "", regex=False)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except TopGrowthCompagnySectorArticle.DoesNotExist:
            raise Http404
        except TopGrowthCompagnySectorArticle.MultipleObjectsReturned:
            article = TopGrowthCompagnySectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/top_growth_compagny_sector/top_growth_compagny_sector_article.html", context)
    
#########################################################################################
# Compagny Industry Analysis
#########################################################################################
def all_biggest_country_industry_articles(request):

    # get all the altman z score articles
    biggest_countries_industry_articles = BiggestIndustryArticle.published.all()

    # stock all the articles in a dict
    context = {'biggest_countries_industry_articles': biggest_countries_industry_articles}

    return render(request, "articles/articles/all_biggest_country_industry_articles.html", context)

def detail_biggest_country_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = BiggestIndustryArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.sector_data_annual)
            df = pd.DataFrame(data)
            df.set_index('index', inplace=True)
            df = df.sort_index()

            # create all the chart for the web page
            revenue_df = df.filter(like='Revenue').astype(float)
            revenue_chart = create_biggest_df_chart(
                data_name='Revenue', 
                df=revenue_df,
                )
            
            # create all the chart for the web page
            gross_profit_df = df.filter(like='Gross Profit').astype(float)
            gross_profit_chart = create_biggest_df_chart(
                data_name='Gross Profit', 
                df=gross_profit_df,
                )
            
            # create all the chart for the web page
            net_income_df = df.filter(like='Net Income').astype(float)
            net_income_chart = create_biggest_df_chart(
                data_name='Net Income', 
                df=net_income_df,
                )
            
            # create all the chart for the web page
            ebitda_df = df.filter(like='EBITDA').astype(float)
            ebitda_chart = create_biggest_df_chart(
                data_name='EBITDA', 
                df=ebitda_df,
                )
            
            # create all the chart for the web page
            total_assets_df = df.filter(like='Total Assets').astype(float)
            total_assets_chart = create_biggest_df_chart(
                data_name='Total Assets', 
                df=total_assets_df,
                )
            
            # create all the chart for the web page
            total_liabilities_df = df.filter(like='Total Liabilities').astype(float)
            total_liabilities_chart = create_biggest_df_chart(
                data_name='Total Liabilities', 
                df=total_liabilities_df,
                )
            
            # create all the chart for the web page
            total_equity_df = df.filter(like='Total Equity').astype(float)
            total_equity_chart = create_biggest_df_chart(
                data_name='Total Equity', 
                df=total_equity_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_df = df.filter(like='Cash Flow from Operations').astype(float)
            cash_flow_from_operations_chart = create_biggest_df_chart(
                data_name='Cash Flow from Operations', 
                df=cash_flow_from_operations_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_df = df.filter(like='Cash Flow from Investing').astype(float)
            cash_flow_from_investing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Investing', 
                df=cash_flow_from_investing_df,
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_df = df.filter(like='Cash Flow from Financing').astype(float)
            cash_flow_from_financing_chart = create_biggest_df_chart(
                data_name='Cash Flow from Financing', 
                df=cash_flow_from_financing_df,
                )
            
            # create all the chart for the web page
            net_profit_margin_df = df.filter(like='Net Profit Margin').astype(float)
            net_profit_margin_chart = create_biggest_df_chart(
                data_name='Net Profit Margin', 
                df=net_profit_margin_df,
                )
            
            # create all the chart for the web page
            ROA_df = df.filter(like='Return on Assets').astype(float)
            ROA_chart = create_biggest_df_chart(
                data_name='Return on Assets', 
                df=ROA_df,
                )
            
            # create all the chart for the web page
            ROE_df = df.filter(like='Return on Equity').astype(float)
            ROE_chart = create_biggest_df_chart(
                data_name='Return on Equity', 
                df=ROE_df,
                )
            
            # create all the chart for the web page
            current_ratio_df = df.filter(like='Current Ratio').astype(float)
            current_ratio_chart = create_biggest_df_chart(
                data_name='Current Ratio', 
                df=current_ratio_df,
                )
            
            # create all the chart for the web page
            quick_ratio_df = df.filter(like='Quick Ratio').astype(float)
            quick_ratio_chart = create_biggest_df_chart(
                data_name='Quick Ratio', 
                df=quick_ratio_df,
                )
            
             # create all the chart for the web page
            debt_equity_df = df.filter(like='Debt-to-Equity Ratio').astype(float)
            debt_equity_chart = create_biggest_df_chart(
                data_name='Debt-to-Equity Ratio', 
                df=debt_equity_df,
                )
            
            # create all the chart for the web page
            debt_service_df = df.filter(like='Debt Service Coverage Ratio').astype(float)
            debt_service_coverage_chart = create_biggest_df_chart(
                data_name='Debt Service Coverage Ratio', 
                df=debt_service_df,
                )
            
            # create all the chart for the web page
            price_earnings_df = df.filter(like='Price-to-Earnings').astype(float)
            price_earnings_chart = create_biggest_df_chart(
                data_name='Price-to-Earnings', 
                df=price_earnings_df,
                )
            
        except Exception as e:
            print(e)
        except BiggestSectorArticle.DoesNotExist:
            raise Http404
        except BiggestSectorArticle.MultipleObjectsReturned:
            article = BiggestSectorArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        return render(request, "articles/articles/biggest_country_sector/biggest_country_sector_article.html", context)
    
#########################################################################################
# Compagny Industry Analysis
#########################################################################################
def all_compagny_industry_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__icontains': request.GET.get('q_industry'),
        'country__icontains': request.GET.get('q_country'),
    }

    # get all the altman z score articles
    compagny_industry_articles = CompagnyIndustryArticle.published.all()

    for key, value in filters.items():
        if value:
            compagny_industry_articles = compagny_industry_articles.filter(**{key: value})

    industries = CompagnyIndustryArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')

    # Pagination with 6 posts per page
    paginator = Paginator(compagny_industry_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        compagny_industry_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        compagny_industry_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        compagny_industry_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'compagny_industry_articles': compagny_industry_articles,
        'industries': industries
        }

    return render(request, "articles/articles/compagny_industry/all_compagny_industry_articles.html", context)

def detail_compagny_industry_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            article = CompagnyIndustryArticle.objects.get(slug=slug)

            # Convertir le JSON en dictionnaire
            data = json.loads(article.industry_data_annual)

            # Convertir le dictionnaire en DataFrame
            df = pd.DataFrame(data)
    
            # Définir l'index du DataFrame
            df.set_index("index", inplace=True)
            df = df.sort_index()
            df = df.astype(float)

            print(article.symbol.symbol)

            # create all the chart for the web page
            revenue_chart = create_df_compagny_industry_chart(
                data_name='Revenue', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            gross_profit_chart = create_df_compagny_industry_chart(
                data_name='Gross Profit', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            net_income_chart = create_df_compagny_industry_chart(
                data_name='Net Income', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ebitda_chart = create_df_compagny_industry_chart(
                data_name='EBITDA', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_assets_chart = create_df_compagny_industry_chart(
                data_name='Total Assets', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_liabilities_chart = create_df_compagny_industry_chart(
                data_name='Total Liabilities', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            total_equity_chart = create_df_compagny_industry_chart(
                data_name='Total Equity', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_operations_chart = create_df_compagny_industry_chart(
                data_name='Cash Flow from Operations', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_investing_chart = create_df_compagny_industry_chart(
                data_name='Cash Flow from Investing', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            cash_flow_from_financing_chart = create_df_compagny_industry_chart(
                data_name='Cash Flow from Financing', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            net_profit_margin_chart = create_df_compagny_industry_chart(
                data_name='Net Profit Margin', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ROA_chart = create_df_compagny_industry_chart(
                data_name='Return on Assets', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            ROE_chart = create_df_compagny_industry_chart(
                data_name='Return on Equity', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            current_ratio_chart = create_df_compagny_industry_chart(
                data_name='Current Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            quick_ratio_chart = create_df_compagny_industry_chart(
                data_name='Quick Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
             # create all the chart for the web page
            debt_equity_chart = create_df_compagny_industry_chart(
                data_name='Debt-to-Equity Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            debt_service_coverage_chart = create_df_compagny_industry_chart(
                data_name='Debt Service Coverage Ratio', 
                df=df,
                ticker=article.symbol.symbol
                )
            
            # create all the chart for the web page
            price_earnings_chart = create_df_compagny_industry_chart(
                data_name='Price-to-Earnings', 
                df=df,
                ticker=article.symbol.symbol
                )
            
        except CompagnyIndustryArticle.DoesNotExist:
            raise Http404
        except CompagnyIndustryArticle.MultipleObjectsReturned:
            article = CompagnyIndustryArticle.objects.filter(slug=slug).first()
        except Exception:
            raise Http404
        
        context = {
            "article": article,
            "revenue_chart": revenue_chart,
            "gross_profit_chart": gross_profit_chart,
            "net_income_chart": net_income_chart,
            "ebitda_chart": ebitda_chart,
            "total_assets_chart": total_assets_chart,
            "total_liabilities_chart": total_liabilities_chart,
            "total_equity_chart": total_equity_chart,
            "cash_flow_from_operations_chart": cash_flow_from_operations_chart,
            "cash_flow_from_investing_chart": cash_flow_from_investing_chart,
            "cash_flow_from_financing_chart": cash_flow_from_financing_chart,
            "net_profit_margin_chart": net_profit_margin_chart,
            "ROA_chart": ROA_chart,
            "ROE_chart": ROE_chart,
            "current_ratio_chart": current_ratio_chart,
            "quick_ratio_chart": quick_ratio_chart,
            "debt_equity_chart": debt_equity_chart,
            "debt_service_coverage_chart": debt_service_coverage_chart,
            "price_earnings_chart": price_earnings_chart,
            }
        
        return render(request, "articles/articles/compagny_industry/compagny_industry_article.html", context)

#########################################################################################
# Valuation Ratios
#########################################################################################
def all_valuation_ratios_articles(request):

    filters = {
        'symbol__symbol__icontains': request.GET.get('q_symbol'),
        'compagny_name__icontains': request.GET.get('q_compagny_name'),
        'industry__exact': request.GET.get('q_industry'),
        'sector__exact': request.GET.get('q_sector')
    }

    # get all the altman z score articles
    valuation_articles = ValuationRatiosArticle.published.all()

    for key, value in filters.items():
        if value:
            valuation_articles = valuation_articles.filter(**{key: value})

    industries = ValuationRatiosArticle.objects.values_list('industry', flat=True).distinct().order_by('industry')
    sectors = ValuationRatiosArticle.objects.values_list('sector', flat=True).distinct().order_by('sector')

    # Pagination with 6 posts per page
    paginator = Paginator(valuation_articles, 6)
    page_number = request.GET.get('page', 1)
    try:
        valuation_articles = paginator.page(page_number)
    except EmptyPage:
        # If page_number is out of range deliver last page of results
        valuation_articles = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        valuation_articles = paginator.page(1)

    # stock all the articles in a dict
    context = {
        'valuation_articles': valuation_articles,
        'industries': industries,
        'sectors': sectors
        }

    return render(request, "articles/articles/valuation_ratios/all_valuation_articles.html", context)

def detail_valuation_ratios_articles(request, slug=None):
    article = None
    if slug is not None:
        try:
            context = {}
            article = ValuationRatiosArticle.objects.get(slug=slug)
            context['article'] = article

            # Convertir le JSON en dictionnaire
            data = json.loads(article.valuation_data_annual)
            df = pd.DataFrame(data)
            df = df.set_index(keys='index')

            data_index_list = [
                'Earnings per Share', 'Revenue per Share', 'Price-to-Earnings',
                'Price-to-Earnings-Growth', 'Book Value per Share', 'Price-to-Book',
                'Interest Debt per Share', 'CAPEX per Share', 'Earnings Yield',
                'Dividend Payout Ratio', 'Dividend Yield', 'Weighted Dividend Yield',
                'Price-to-Cash-Flow', 'Price-to-Free-Cash-Flow', 'Market Cap',
                'Enterprise Value', 'EV-to-Sales', 'EV-to-EBIT', 'EV-to-EBITDA',
                'EV-to-Operating-Cash-Flow', 'Tangible Asset Value',
                'Net Current Asset Value'
            ]

            for data_index in data_index_list:
                string_chart = data_index.replace(" ", "_").replace(",", "").replace("-", "_").lower()
                # create all the chart for the web page
                data_chart = df.filter(items=[data_index]).astype(float)
                data_chart.columns = data_chart.columns.str.replace(data_index, "", regex=False)
                data_chart = create_biggest_df_chart(
                    data_name=data_index, 
                    df=data_chart,
                    )
                context[f'{string_chart}_chart'] = data_chart
            
        except ValuationRatiosArticle.DoesNotExist:
            raise Http404
        except ValuationRatiosArticle.MultipleObjectsReturned:
            article = ValuationRatiosArticle.objects.filter(slug=slug).first()
        except Exception as e:
            raise Http404
        
        return render(request, "articles/articles/valuation_ratios/valuation_ratios_article.html", context)

      
#########################################################################################
def home_page(request):



    return render(request, "articles/articles/home.html")


