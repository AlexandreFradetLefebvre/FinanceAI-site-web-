from django.shortcuts import render
from django.http import Http404
import yfinance as yf
import pandas as pd
import plotly.express as px
from ..models import Stock, StockMeta
from .country import CountryInfo
from .article_analysis.sector import sector_analysis
from .article_analysis.industry import industry_analysis
from .article_analysis.compagny_sector import compagny_sector_analysis
from .article_analysis.compagny_industry import compagny_industry_analysis
from .article_analysis.biggest_sector import biggest_sector_analysis
from .article_analysis.biggest_industry import biggest_industry_analysis
from .article_analysis.top_sector import top_sector_analysis
from .article_analysis.top_industry import top_industry_analysis
from .article_analysis.top_compagny_industry import top_compagny_industry_analysis
from .article_analysis.top_compagny_sector import top_compagny_sector_analysis
from .article_analysis.top_growth_compagny_sector import top_growth_compagny_sector_analysis
from .article_analysis.top_growth_compagny_industry import top_growth_compagny_industry_analysis
import numpy as np
import heapq
from datetime import datetime
import json

# create chart
def create_chart(data_name, df):
    if df.empty:
        return None
    
    columns = df.columns.tolist()
    values = [float(val) for val in df.loc[[data_name]].values.tolist()[0]]
    title = data_name

    fig = px.line(
        x=columns,
        y=values,
        title=title,
    )

    fig.update_layout(
        xaxis_title='Years',
        yaxis_title='Values'
    )

    return fig.to_html()

def create_economic_chart(data_name, df, country):
    if df.empty:
        return None

    fig = px.line(
        df,
        x=df.index,
        y=[f"{country}"]
    )

    fig.update_layout(
        xaxis_title='Years',
        yaxis_title='Values',
        title=data_name
    )

    return fig.to_html()

def create_financial_statement_chart(data_name, df):

    if df.empty:
        return None

    fig = px.line(
        x=df.columns.tolist(),
        y=df.loc[data_name].astype(float)
    )

    fig.update_layout(
        xaxis_title='Years',
        yaxis_title='Values',
        title=data_name
    )

    return fig.to_html()

def create_performance_chart(data_name, df, symbol):
    try:
        if df.empty:
            return None

        fig = px.line(
            df,
            x='Date',
            y=[f"{symbol}"]
        )

        fig.update_layout(
            xaxis_title='Years',
            yaxis_title='Values'
        )
    except Exception as e:
        pass

    return fig.to_html()

def create_risk_chart(data_name, df, symbol):
    if df.empty:
        return None


    fig = px.line(
        df,
        x=df.index,
        y=[f"{symbol}", "Benchmark"]
    )

    fig.update_layout(
        xaxis_title='Years',
        yaxis_title='Values'
    )

    return fig.to_html()

def create_df_chart(data_name, df):
    if df.empty:
        return None

    fig = px.line(
        df,
        x=df.index,
        y=[f"{data_name}"]
    )

    fig.update_layout(
        xaxis_title='Years',
        yaxis_title='Values',
        title=f"{data_name} sector mean"
    )

    return fig.to_html()

def create_biggest_df_chart(data_name, df):
    try:
        if df.empty:
            return None

        fig = px.line(
            df,
            x=df.index,
            y=df.columns
        )

        fig.update_layout(
            xaxis_title='Years',
            yaxis_title='Values',
            title=f"{data_name}"
        )
    except Exception:
        pass

    return fig.to_html()

def create_df_compagny_sector_chart(data_name, df, ticker):
    try:
        if df.empty:
            return None

        fig = px.line(
            df,
            x=df.index,
            y=[f"Benchmark {data_name}", f"{ticker} {data_name}"]
        )

        fig.update_layout(
            xaxis_title='Years',
            yaxis_title='Values',
            title=f"{data_name} {ticker} sector comparaison"
        )

        return fig.to_html()
    except Exception:
        return None

def create_df_compagny_industry_chart(data_name, df, ticker):
    try:
        if df.empty:
            return None

        fig = px.line(
            df,
            x=df.index,
            y=[f"Benchmark {data_name}", f"{ticker} {data_name}"]
        )

        fig.update_layout(
            xaxis_title='Years',
            yaxis_title='Values',
            title=f"{data_name} {ticker} industry comparaison"
        )

        return fig.to_html()
    except Exception:
        return None

# check if the stock need an update
def check_need_update(symbol, language, database):
    data_date = database.objects.get(symbol=str(symbol), language=str(language)).data_date
    data_date = pd.Timestamp(data_date.date())
    yahoo_ticker = yf.Ticker(symbol)
    income_statement = yahoo_ticker.income_stmt
    list_columns = income_statement.columns
    most_recent_date = max(list_columns)
    return most_recent_date, data_date

# check if the stock exist in the yfinance database
def check_stock_exist(symbol):
    # try to get the stock with a query
    try:
        Stock.objects.get(
            symbol=symbol 
            )
        return None
    except Exception as e:
        raise Http404("Page not found. Are you sure this symbol exist?")

# create the stock into the database
def create_stock(symbol):
    # get the informations for the stock
    yahoo_stock_info = yf.Ticker(symbol).info
    yahoo_stock_info.pop("symbol")
    # create the stock instance with the symbol
    Stock.objects.create(symbol = str(symbol))
    # get all the model fields for Stock class
    model_field = Stock._meta.get_fields()
    #iterate trought each model field name
    for model in model_field:
        # check if the model filed is in the yahoo info data
        if model.name in list(yahoo_stock_info):
            yahoo_value = yahoo_stock_info[model.name]
            update_fields = {model.name: yahoo_value}
            # get the model with the good symbol
            Stock.objects.filter(symbol=str(symbol).lower()).update(**update_fields)
        else:
            pass

# function that return the graph of the risk page in a dict for context
def get_risk_graph(symbol):

    # get the stock instance
    stock_data = Stock.objects.get(
        symbol=symbol 
        )
    
    # create value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.value_at_risk_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"VaR of {symbol}",
        template="plotly",
    )
    value_at_risk_chart = value_at_risk_fig.to_html()

    # create conditionnal value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.conditional_value_at_risk_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"CVaR of {symbol}",
        template="plotly",
    )
    conditional_value_at_risk_chart = value_at_risk_fig.to_html()

    # create entropic value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.entropic_value_at_risk_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"EVaR of {symbol}",
        template="plotly",
    )
    entropic_value_at_risk_chart = value_at_risk_fig.to_html()

    # maximum drawdown value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.maximum_drawdown_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Maximum Drawdown of {symbol}",
        template="plotly",
    )
    maximum_drawdown_chart = value_at_risk_fig.to_html()

    # create ulcer index value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.ulcer_index_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Ulcer index of {symbol}",
        template="plotly",
    )
    ulcer_index_chart = value_at_risk_fig.to_html()

    # create garch value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.garch_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Garch of {symbol}",
        template="plotly",
    )
    garch_chart = value_at_risk_fig.to_html()

    # create garch forecast value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.garch_forecast_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Garch forecast of {symbol}",
        template="plotly",
    )
    garch_forecast_chart = value_at_risk_fig.to_html()

    # create skewness value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.skewness_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Skewness of {symbol}",
        template="plotly",
    )
    skewness_chart = value_at_risk_fig.to_html()

    # create Kurtosis value at risk graph
    df_value_at_risk_data = pd.DataFrame().from_dict(stock_data.kurtosis_data)
    df_value_at_risk_data.rename(columns={"index" : "Date"}, inplace=True)
    df_value_at_risk_data['Date'] = pd.to_datetime(df_value_at_risk_data['Date'], format='%Y')
    df_value_at_risk_data[f'{symbol}'] = pd.to_numeric(df_value_at_risk_data[f'{symbol}'], errors='coerce')
    df_value_at_risk_data['Benchmark'] = pd.to_numeric(df_value_at_risk_data['Benchmark'], errors='coerce')
    value_at_risk_fig = px.line(
        df_value_at_risk_data, 
        x="Date", 
        y=[df_value_at_risk_data[f"{symbol}"], df_value_at_risk_data["Benchmark"]], 
        title=f"Kurtosis of {symbol}",
        template="plotly",
    )
    kurtosis_chart = value_at_risk_fig.to_html()
    return {'value_at_risk_chart': value_at_risk_chart,
            'conditional_value_at_risk_chart': conditional_value_at_risk_chart,
            'entropic_value_at_risk_chart': entropic_value_at_risk_chart,
            'maximum_drawdown_chart': maximum_drawdown_chart,
            'ulcer_index_chart': ulcer_index_chart,
            'garch_chart': garch_chart,
            'garch_forecast_chart': garch_forecast_chart,
            'skewness_chart': skewness_chart,
            'kurtosis_chart': kurtosis_chart
            }


def update_or_create_article(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    slug_symbol = symbol.replace('.', '-')
    slug = f"{language}-IncomeStatementArticle-{slug_symbol}"
    article_data = article_analysis(ticker=symbol, language=language)

    database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug, 
            'completion_text_good': article_data['completion_text_good'],
            'completion_text_bad': article_data['completion_text_bad'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction']
        }
    )

def update_or_create_altman_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Altman-Z-Score-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Model", "Altman Z Score", f"{sector}", f"{industry}"]

    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_working_capital_to_total_assets' : article_data['completion_working_capital_to_total_assets'],
            'completion_retained_earnings_to_total_assets' : article_data['completion_retained_earnings_to_total_assets'],
            'completion_ebit_to_total_assets' : article_data['completion_ebit_to_total_assets'],
            'completion_market_value_to_total_liabilities' : article_data['completion_market_value_to_total_liabilities'],
            'completion_sales_to_total_assets' : article_data['completion_sales_to_total_assets'],
            'completion_altman_z_score' : article_data['completion_altman_z_score'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'altman_data_annual': json_dict

        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()
    return None

def update_or_create_balance_sheet(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Balance-Sheet-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Financial Statement", "Balance Sheet", f"{sector}", f"{industry}"]
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_cash_and_cash_equivalents': article_data['completion_cash_and_cash_equivalents'],
            'completion_short_term_investments': article_data['completion_short_term_investments'],
            'completion_cash_and_short_term_investments': article_data['completion_cash_and_short_term_investments'],
            'completion_accounts_receivable': article_data['completion_accounts_receivable'],
            'completion_inventory': article_data['completion_inventory'],
            'completion_other_current_assets': article_data['completion_other_current_assets'],
            'completion_total_current_assets': article_data['completion_total_current_assets'],
            'completion_property_plant_and_equipment': article_data['completion_property_plant_and_equipment'],
            'completion_goodwill': article_data['completion_goodwill'],
            'completion_intangible_assets': article_data['completion_intangible_assets'],
            'completion_long_term_investments': article_data['completion_long_term_investments'],
            'completion_tax_assets': article_data['completion_tax_assets'],
            'completion_other_fixed_assets': article_data['completion_other_fixed_assets'],
            'completion_fixed_assets': article_data['completion_fixed_assets'],
            'completion_other_assets': article_data['completion_other_assets'],
            'completion_total_assets': article_data['completion_total_assets'],
            'completion_accounts_payable': article_data['completion_accounts_payable'],
            'completion_short_term_debt': article_data['completion_short_term_debt'],
            'completion_tax_payables': article_data['completion_tax_payables'],
            'completion_deferred_revenue': article_data['completion_deferred_revenue'],
            'completion_other_current_liabilities': article_data['completion_other_current_liabilities'],
            'completion_total_current_liabilities': article_data['completion_total_current_liabilities'],
            'completion_long_term_debt': article_data['completion_long_term_debt'],
            'completion_deferred_revenue_non_current': article_data['completion_deferred_revenue_non_current'],
            'completion_deferred_tax_liabilities': article_data['completion_deferred_tax_liabilities'],
            'completion_other_non_current_liabilities': article_data['completion_other_non_current_liabilities'],
            'completion_total_non_current_liabilities': article_data['completion_total_non_current_liabilities'],
            'completion_other_liabilities': article_data['completion_other_liabilities'],
            'completion_capital_lease_obligations': article_data['completion_capital_lease_obligations'],
            'completion_total_liabilities': article_data['completion_total_liabilities'],
            'completion_preferred_stock': article_data['completion_preferred_stock'],
            'completion_common_stock': article_data['completion_common_stock'],
            'completion_retained_earnings': article_data['completion_retained_earnings'],
            'completion_accumulated_other_comprehensive_income': article_data['completion_accumulated_other_comprehensive_income'],
            'completion_other_total_shareholder_equity': article_data['completion_other_total_shareholder_equity'],
            'completion_total_shareholder_equity': article_data['completion_total_shareholder_equity'],
            'completion_total_equity': article_data['completion_total_equity'],
            'completion_total_liabilities_and_shareholder_equity': article_data['completion_total_liabilities_and_shareholder_equity'],
            'completion_minority_interest': article_data['completion_minority_interest'],
            'completion_total_liabilities_and_equity': article_data['completion_total_liabilities_and_equity'],
            'completion_total_investments': article_data['completion_total_investments'],
            'completion_total_debt': article_data['completion_total_debt'],
            'completion_net_debt': article_data['completion_net_debt'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'balance_sheet_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_cash_flow_statement(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Cash-Flow-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Financial Statement", "Cash Flow", f"{sector}", f"{industry}"]
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_net_income': article_data['completion_net_income'],
            'completion_depreciation_and_amortization': article_data['completion_depreciation_and_amortization'],
            'completion_deferred_income_tax': article_data['completion_deferred_income_tax'],
            'completion_stock_based_compensation': article_data['completion_stock_based_compensation'],
            'completion_change_in_working_capital': article_data['completion_change_in_working_capital'],
            'completion_accounts_receivables': article_data['completion_accounts_receivables'],
            'completion_inventory': article_data['completion_inventory'],
            'completion_accounts_payables': article_data['completion_accounts_payables'],
            'completion_other_working_capital': article_data['completion_other_working_capital'],
            'completion_other_non_cash_items': article_data['completion_other_non_cash_items'],
            'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
            'completion_property_plant_and_equipment': article_data['completion_property_plant_and_equipment'],
            'completion_acquisitions': article_data['completion_acquisitions'],
            'completion_purchases_of_investments': article_data['completion_purchases_of_investments'],
            'completion_sales_of_investments': article_data['completion_sales_of_investments'],
            'completion_other_investing_activities': article_data['completion_other_investing_activities'],
            'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
            'completion_debt_repayment': article_data['completion_debt_repayment'],
            'completion_common_stock_issued': article_data['completion_common_stock_issued'],
            'completion_common_stock_purchased': article_data['completion_common_stock_purchased'],
            'completion_dividends_paid': article_data['completion_dividends_paid'],
            'completion_other_financing_activities': article_data['completion_other_financing_activities'],
            'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
            'completion_forex_changes_on_cash': article_data['completion_forex_changes_on_cash'],
            'completion_net_change_in_cash': article_data['completion_net_change_in_cash'],
            'completion_cash_end_of_period': article_data['completion_cash_end_of_period'],
            'completion_cash_beginning_of_period': article_data['completion_cash_beginning_of_period'],
            'completion_operating_cash_flow': article_data['completion_operating_cash_flow'],
            'completion_capital_expenditure': article_data['completion_capital_expenditure'],
            'completion_free_cash_flow': article_data['completion_free_cash_flow'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'cash_flow_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_dupont(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    slug_symbol = symbol.replace('.', '-')
    slug = f"english-Dupont-model-{slug_symbol}-Annual"
    article_data = article_analysis(ticker=symbol, language=language)

    database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_net_profit_margin': article_data['completion_net_profit_margin'], 
            'completion_asset_turnover': article_data['completion_asset_turnover'],
            'completion_equity_multiplier': article_data['completion_equity_multiplier'],
            'completion_roe': article_data['completion_roe'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction']
        }
    )

def update_or_create_economy(country, language, article_analysis, database):
    slug_country = country.replace('.', '-').replace(' ', '-')
    slug = f"english-Economics-{slug_country}"
    tags_list = ["Economics", f"{country}"]
    article_data = article_analysis(country=country, language=language)
    article, created = database.objects.update_or_create(
        country=country,
        language=str(language),
        defaults={
            'country': country,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_gross_domestic_product' : article_data['completion_gross_domestic_product_data_annual'],
            'completion_gross_domestic_product_growth' : article_data['completion_gross_domestic_product_growth_data_annual'],
            'completion_gross_domestic_product_forecast' : article_data['completion_gross_domestic_product_forecast_data_annual'],
            'completion_consumer_confidence_index' : article_data['completion_consumer_confidence_index_data_annual'],
            'completion_business_confidence_index' : article_data['completion_business_confidence_index_data_annual'],
            'completion_composite_leading_indicator': article_data['completion_composite_leading_indicator_data_annual'],
            'completion_consumer_price_index' : article_data['completion_consumer_price_index_data_annual'],  
            'completion_producer_price_index' : article_data['completion_producer_price_index_data_annual'],
            'completion_house_prices' : article_data['completion_house_prices_data_annual'],
            'completion_rent_prices' : article_data['completion_rent_prices_data_annual'],
            'completion_share_prices' : article_data['completion_share_prices_data_annual'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction'],
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_finance_economy(country, language, article_analysis, database):
    slug_country = country.replace('.', '-').replace(' ', '-')
    slug = f"english-Economics-Finance-{slug_country}"
    tags_list = ["Economics", "Finance", f"{country}"]
    article_data = article_analysis(country=country, language=language)
    article, created = database.objects.update_or_create(
        country=country,
        language=str(language),
        defaults={
            'country': country,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_long_term_interest_rate' : article_data['completion_long_term_interest_rate_data_annual'],
            'completion_short_term_interest_rate' : article_data['completion_short_term_interest_rate_data_annual'],
            'completion_narrow_money_m1' : article_data['completion_narrow_and_broad_money_data_annual_m1'],
            'completion_narrow_money_m3' : article_data['completion_narrow_and_broad_money_data_annual_m3'],
            'completion_purchasing_power_parity' : article_data['completion_purchasing_power_parity_data_annual'],
            'completion_exchange_rates': article_data['completion_exchange_rates_data_annual'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction']
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_extended_dupont(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Extended-Dupont-Model-{slug_symbol}-Annual"

    tags_list = [f"{symbol}", "Model", "Extended Dupont", f"{sector}", f"{industry}"]

    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_interest_burden_ratio': article_data['completion_interest_burden_ratio'], 
            'completion_tax_burden_ratio': article_data['completion_tax_burden_ratio'],
            'completion_operating_profit_margin': article_data['completion_operating_profit_margin'],
            'completion_asset_turnover': article_data['completion_asset_turnover'],
            'completion_equity_multiplier': article_data['completion_equity_multiplier'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'dupont_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()
    return None

def update_or_create_efficiency_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Ratios-Efficiency-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Ratios", "Efficiency", f"{sector}", f"{industry}"]
    
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_days_inventory_outstanding': article_data['completion_days_inventory_outstanding'],
            'completion_days_sales_outstanding': article_data['completion_days_sales_outstanding'],
            'completion_operating_cycle': article_data['completion_operating_cycle'],
            'completion_days_accounts_payable_outstanding': article_data['completion_days_accounts_payable_outstanding'],
            'completion_cash_conversion_cycle': article_data['completion_cash_conversion_cycle'],
            'completion_cash_conversion_efficiency': article_data['completion_cash_conversion_efficiency'],
            'completion_receivables_turnover': article_data['completion_receivables_turnover'],
            'completion_inventory_turnover': article_data['completion_inventory_turnover'],
            'completion_accounts_payable_turnover': article_data['completion_accounts_payable_turnover'],
            'completion_sga_revenue': article_data['completion_sga_revenue'],
            'completion_fixed_asset_turnover': article_data['completion_fixed_asset_turnover'],
            'completion_asset_turnover': article_data['completion_asset_turnover'],
            'completion_operating_ratio': article_data['completion_operating_ratio'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'efficiency_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_enterprise_breakdown_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Enterprise-Breakdown-model-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Model", "Enterprise Value Breakdown", f"{sector}", f"{industry}"]
    
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_share_price': article_data['completion_share_price'],
            'completion_market_capitalization': article_data['completion_market_capitalization'],
            'completion_total_debt': article_data['completion_total_debt'],
            'completion_minority_interest': article_data['completion_minority_interest'],
            'completion_preferred_equity': article_data['completion_preferred_equity'],
            'completion_cash_and_cash_equivalents': article_data['completion_cash_and_cash_equivalents'],
            'completion_enterprise_value': article_data['completion_enterprise_value'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'ev_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()
    return None

def update_or_create_government(country, language, article_analysis, database):
    slug_country = country.replace('.', '-').replace(' ', '-')
    slug = f"english-Economics-Government-{slug_country}"
    tags_list = ["Economics", "Government", f"{country}"]
    article_data = article_analysis(country=country, language=language)
    article, created = database.objects.update_or_create(
        country=country,
        language=str(language),
        defaults={
            'country': country,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_deficit_gdp' : article_data['completion_government_statistics_data_annual_deficit_gdp'],
            'completion_revenue_gdp' : article_data['completion_government_statistics_data_annual_revenue_gdp'],
            'completion_spending_gdp' : article_data['completion_government_statistics_data_annual_spending_gdp'],
            'completion_debt_gdp' : article_data['completion_government_statistics_data_annual_debt_gdp'],
            'completion_wealth_gdp' : article_data['completion_government_statistics_data_annual_wealth_gdp'],
            'completion_production_gdp': article_data['completion_government_statistics_data_annual_production_gdp'],
            'completion_trust_government': article_data['completion_trust_in_government_spending_data_annual'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction']
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_income_statement(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Income-Statement-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Financial Statement", "Income Statement", f"{sector}", f"{industry}"]
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_revenue': article_data['completion_revenue'],
            'completion_cost_of_goods_sold': article_data['completion_cost_of_goods_sold'],
            'completion_gross_profit': article_data['completion_gross_profit'],
            'completion_gross_profit_ratio': article_data['completion_gross_profit_ratio'],
            'completion_research_and_development_expenses': article_data['completion_research_and_development_expenses'],
            'completion_general_and_administrative_expenses': article_data['completion_general_and_administrative_expenses'],
            'completion_selling_and_marketing_expenses': article_data['completion_selling_and_marketing_expenses'],
            'completion_selling_general_and_administrative_expenses': article_data['completion_selling_general_and_administrative_expenses'],
            'completion_other_expenses': article_data['completion_other_expenses'],
            'completion_operating_expenses': article_data['completion_operating_expenses'],
            'completion_cost_and_expenses': article_data['completion_cost_and_expenses'],
            'completion_interest_income': article_data['completion_interest_income'],
            'completion_interest_expense': article_data['completion_interest_expense'],
            'completion_depreciation_and_amortization': article_data['completion_depreciation_and_amortization'],
            'completion_ebitda': article_data['completion_ebitda'],
            'completion_ebitda_ratio': article_data['completion_ebitda_ratio'],
            'completion_operating_income': article_data['completion_operating_income'],
            'completion_operating_income_ratio': article_data['completion_operating_income_ratio'],
            'completion_total_other_income': article_data['completion_total_other_income'],
            'completion_income_before_tax': article_data['completion_income_before_tax'],
            'completion_income_before_tax_ratio': article_data['completion_income_before_tax_ratio'],
            'completion_income_tax_expense': article_data['completion_income_tax_expense'],
            'completion_net_income': article_data['completion_net_income'],
            'completion_net_income_ratio': article_data['completion_net_income_ratio'],
            'completion_eps': article_data['completion_eps'],
            'completion_eps_diluted': article_data['completion_eps_diluted'],
            'completion_weighted_average_shares': article_data['completion_weighted_average_shares'],
            'completion_weighted_average_shares_diluted': article_data['completion_weighted_average_shares_diluted'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'income_statement_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_jobs(country, language, article_analysis, database):
    slug_country = country.replace('.', '-').replace(' ', '-')
    slug = f"english-Economics-Jobs-{slug_country}"
    tags_list = ["Economics", "Jobs", f"{country}"]
    article_data = article_analysis(country=country, language=language)
    article, created = database.objects.update_or_create(
        country=country,
        language=str(language),
        defaults={
            'country': country,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_unemployment_rates' : article_data['completion_unemployment_rate_data_annual'],
            'completion_labour_productivity' : article_data['completion_labour_productivity_data_annual'],
            'completion_income_inequality' : article_data['completion_income_inequality_data_annual'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction']
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_liquidity_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Ratios-Liquidity-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Ratios", "Liquidity", f"{sector}", f"{industry}"]
    
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_current_ratio': article_data['completion_current_ratio'],
            'completion_quick_ratio': article_data['completion_quick_ratio'],
            'completion_cash_ratio': article_data['completion_cash_ratio'],
            'completion_working_capital': article_data['completion_working_capital'],
            'completion_operating_cash_flow': article_data['completion_operating_cash_flow'],
            'completion_operating_cash_flow_sale': article_data['completion_operating_cash_flow_sale'],
            'completion_short_term_coverage': article_data['completion_short_term_coverage'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'liquidity_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_performance_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Performance-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Performance", f"{sector}", f"{industry}"]
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_beta': article_data['completion_beta'],
            'completion_capm': article_data['completion_capm'],
            'completion_alpha': article_data['completion_alpha'],
            'completion_jensens_alpha': article_data['completion_jensens_alpha'],
            'completion_treynor_ratio': article_data['completion_treynor_ratio'],
            'completion_sharpe': article_data['completion_sharpe'],
            'completion_sortino': article_data['completion_sortino'],
            'completion_ulcer_performance_index': article_data['completion_ulcer_performance_index'],
            'completion_m2_ratio': article_data['completion_m2_ratio'],
            'completion_tracking_error': article_data['completion_tracking_error'],
            'completion_information_ratio': article_data['completion_information_ratio'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'performance_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_profitability_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Ratios-Profitability-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Ratios", "Profitability", f"{sector}", f"{industry}"]
    
    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_gross_margin': article_data['completion_gross_margin'],
            'completion_operating_margin': article_data['completion_operating_margin'],
            'completion_net_profit_margin': article_data['completion_net_profit_margin'],
            'completion_interest_coverage_ratio': article_data['completion_interest_coverage_ratio'],
            'completion_income_before_tax_profit_margin': article_data['completion_income_before_tax_profit_margin'],
            'completion_effective_tax_rate': article_data['completion_effective_tax_rate'],
            'completion_return_on_assets': article_data['completion_return_on_assets'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'completion_return_on_invested_capital': article_data['completion_return_on_invested_capital'],
            'completion_return_on_capital_employed': article_data['completion_return_on_capital_employed'],
            'completion_return_on_tangible_assets': article_data['completion_return_on_tangible_assets'],
            'completion_income_quality_ratio': article_data['completion_income_quality_ratio'],
            'completion_net_income_per_ebt': article_data['completion_net_income_per_ebt'],
            'completion_free_cash_flow_to_operating_cash_flow_ratio': article_data['completion_free_cash_flow_to_operating_cash_flow_ratio'],
            'completion_ebt_to_ebit_ratio': article_data['completion_ebt_to_ebit_ratio'],
            'completion_ebit_to_revenue': article_data['completion_ebit_to_revenue'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'profitability_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_solvency_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Ratios-Solvency-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Ratios", "Solvency", f"{sector}", f"{industry}"]

    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_debt_assets_ratio' : article_data['completion_debt_assets_ratio'],
            'completion_debt_equity_ratio' : article_data['completion_debt_equity_ratio'],
            'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
            'completion_equity_multiplier_ratio' : article_data['completion_equity_multiplier_ratio'],
            'completion_FCFY' : article_data['completion_FCFY'],
            'completion_net_debt_ebitda_ratio' : article_data['completion_net_debt_ebitda_ratio'],
            'completion_cash_flow_coverage_ratio' : article_data['completion_cash_flow_coverage_ratio'],
            'completion_capex_coverage_ratio' : article_data['completion_capex_coverage_ratio'],
            'completion_dividend_capex_coverage_ratio' : article_data['completion_dividend_capex_coverage_ratio'], 
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'solvency_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_valuation_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    compagny_name = stock_instance.compagny_name
    stock_info_instance = StockMeta.objects.get(symbol_id=stock_instance.id)
    industry = stock_info_instance.industry
    sector = stock_info_instance.sector
    country_name = CountryInfo(country_iso=stock_info_instance.country).get_country()
    slug_symbol = symbol.replace('.', '-').replace(' ', '-')
    slug = f"english-Ratios-Valuation-{slug_symbol}-Annual"
    tags_list = [f"{symbol}", "Ratios", "Valuation", f"{sector}", f"{industry}"]

    article_data, json_dict = article_analysis(ticker=symbol, language=language)

    article, created = database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'country': country_name,
            'industry': industry,
            'sector': sector,
            'compagny_name': compagny_name,
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_earnings_per_share': article_data['completion_earnings_per_share'],
            'completion_revenue_per_share': article_data['completion_revenue_per_share'],
            'completion_price_to_earnings': article_data['completion_price_to_earnings'],
            'completion_price_to_earnings_growth': article_data['completion_price_to_earnings_growth'],
            'completion_book_value_per_share': article_data['completion_book_value_per_share'],
            'completion_price_to_book': article_data['completion_price_to_book'],
            'completion_interest_debt_per_share': article_data['completion_interest_debt_per_share'],
            'completion_capex_per_share': article_data['completion_capex_per_share'],
            'completion_earnings_yield': article_data['completion_earnings_yield'],
            'completion_dividend_payout_ratio': article_data['completion_dividend_payout_ratio'],
            'completion_dividend_yield': article_data['completion_dividend_yield'],
            'completion_weighted_dividend_yield': article_data['completion_weighted_dividend_yield'],
            'completion_price_to_cash_flow': article_data['completion_price_to_cash_flow'],
            'completion_price_to_free_cash_flow': article_data['completion_price_to_free_cash_flow'],
            'completion_market_cap': article_data['completion_market_cap'],
            'completion_enterprise_value': article_data['completion_enterprise_value'],
            'completion_ev_to_sales': article_data['completion_ev_to_sales'],
            'completion_ev_to_ebit': article_data['completion_ev_to_ebit'],
            'completion_ev_to_ebitda': article_data['completion_ev_to_ebitda'],
            'completion_ev_to_operating_cash_flow': article_data['completion_ev_to_operating_cash_flow'],
            'completion_tangible_asset_value': article_data['completion_tangible_asset_value'],
            'completion_net_current_asset_value': article_data['completion_net_current_asset_value'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction'],
            'valuation_data_annual': json_dict
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

def update_or_create_risk_value(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    slug_symbol = symbol.replace('.', '-')
    slug = f"english-risk-analysis-{slug_symbol}-Annual"
    article_data = article_analysis(ticker=symbol, language=language)
    database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_value_at_risk' : article_data['completion_value_at_risk'],
            'completion_conditional_value_at_risk' : article_data['completion_conditional_value_at_risk'],
            'completion_entropic_value_at_risk' : article_data['completion_entropic_value_at_risk'],
            'completion_maximum_drawdown' : article_data['completion_maximum_drawdown'],
            'completion_ulcer_index' : article_data['completion_ulcer_index'],
            'completion_garch' : article_data['completion_garch'],
            'completion_garch_forecast' : article_data['completion_garch_forecast'],
            'completion_skewness' : article_data['completion_skewness'],
            'completion_kurtosis' : article_data['completion_kurtosis'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction']
        }
    )

def update_or_create_industry(country_code, language, database, industry):
    
    # Get all the information about the country
    country_info = CountryInfo(country_iso=country_code)
    country_iso = country_info.country_iso
    country = country_info.get_country()
    exchanges = country_info.get_exchanges()
    industry = industry

    # Get the list of symbols
    symbols = get_symbols_by_country_and_industry(country_iso, industry)
    stock_info = get_stock_information(symbols)

    # Eliminate every stock that has negative revenue
    filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

    analysis_dict = {}
    ##################
    # Financial Data #
    ##################
    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'income_statement_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ################
    # BALANCE SHEET#
    ################
    params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'balance_sheet_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df
    
    ################
    # Cash Flow#
    ################
    params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'cash_flow_statement_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Profitability Ratios Financiers#
    ##################################
    params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'profitability_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df
    
    ##################################
    # Liquidity Ratios Financiers#
    ##################################
    params_list = ['Current Ratio', 'Quick Ratio']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'liquidity_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Solvency Ratios Financiers#
    ##################################
    params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'solvency_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Valuation Ratios Financiers#
    ##################################
    params_list = ['Price-to-Earnings']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'valuation_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    article_data, json_df = industry_analysis(
        country_name=country,
        industry=industry,
        analysis_dict=analysis_dict
    )

    slug_country = country.replace('.', '-').replace(' ', '-')
    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{slug_country}-{industry_slug}-analysis"
    tags_list = [f"{country}", "Industry analysis", f"{industry}"]

    article, created = database.objects.update_or_create(
        slug=slug,
        defaults={
            'country': country,
            'industry': industry,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_revenue': article_data['completion_revenue'],
            'completion_gross_profit': article_data['completion_gross_profit'],
            'completion_net_income': article_data['completion_net_income'],
            'completion_ebitda': article_data['completion_ebitda'],
            'completion_total_assets': article_data['completion_total_assets'],
            'completion_total_liabilities': article_data['completion_total_liabilities'],
            'completion_total_equity': article_data['completion_total_equity'],
            'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
            'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
            'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
            'completion_net_profit_margin': article_data['completion_net_profit_margin'],
            'completion_return_on_assets': article_data['completion_return_on_assets'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'completion_current_ratio': article_data['completion_current_ratio'],
            'completion_quick_ratio': article_data['completion_quick_ratio'],
            'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
            'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
            'completion_price_to_earnings': article_data['completion_price-to-earnings'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction'],
            'sector_data_annual': json_df
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

    return None

def update_or_create_wacc_ratios(symbol, language, article_analysis, database):
    stock_instance = Stock.objects.get(symbol=str(symbol))
    slug_symbol = symbol.replace('.', '-')
    slug = f"{language}-IncomeStatementArticle-{slug_symbol}"
    article_data = article_analysis(ticker=symbol, language=language)

    database.objects.update_or_create(
        symbol=stock_instance,
        language=str(language),
        defaults={
            'data_date': article_data['data_date'],
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_market_value_equity' : article_data['completion_market_value_equity'],
            'completion_market_value_debt' : article_data['completion_market_value_debt'],
            'completion_cost_of_equity' : article_data['completion_cost_of_equity'],
            'completion_cost_of_debt' : article_data['completion_cost_of_debt'],
            'completion_corporate_tax_rate' : article_data['completion_corporate_tax_rate'],
            'completion_wacc' : article_data['completion_wacc'],
            'recommendation': article_data['recommendation'],
            'introduction': article_data['introduction']
        }
    )

def update_or_create_sector(country_code, language, database, sector):
    
    # Get all the information about the country
    country_info = CountryInfo(country_iso=country_code)
    country_iso = country_info.country_iso
    country = country_info.get_country()
    exchanges = country_info.get_exchanges()
    sector = sector

    # Get the list of symbols
    symbols = get_symbols_by_country_and_sector(country_iso, sector)
    stock_info = get_stock_information(symbols)

    # Eliminate every stock that has negative revenue
    filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

    analysis_dict = {}
    ##################
    # Financial Data #
    ##################
    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'income_statement_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ################
    # BALANCE SHEET#
    ################
    params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'balance_sheet_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df
    
    ################
    # Cash Flow#
    ################
    params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'cash_flow_statement_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Profitability Ratios Financiers#
    ##################################
    params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'profitability_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df
    
    ##################################
    # Liquidity Ratios Financiers#
    ##################################
    params_list = ['Current Ratio', 'Quick Ratio']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'liquidity_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Solvency Ratios Financiers#
    ##################################
    params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'solvency_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    ##################################
    # Valuation Ratios Financiers#
    ##################################
    params_list = ['Price-to-Earnings']

    for param in params_list:

        param_df = country_info.sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'valuation_ratio_data_annual',
            index = 'index',
            table_data = param
        )

        analysis_dict[param] = param_df

    article_data, json_df = sector_analysis(
        country_name=country,
        sector=sector,
        analysis_dict=analysis_dict
    )

    slug_country = country.replace('.', '-').replace(' ', '-')
    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug = f"english-{slug_country}-{sector_slug}-analysis"
    tags_list = [f"{country}", "Sector analysis", f"{sector}"]

    article, created = database.objects.update_or_create(
        slug=slug,
        defaults={
            'country': country,
            'sector': sector,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_revenue': article_data['completion_revenue'],
            'completion_gross_profit': article_data['completion_gross_profit'],
            'completion_net_income': article_data['completion_net_income'],
            'completion_ebitda': article_data['completion_ebitda'],
            'completion_total_assets': article_data['completion_total_assets'],
            'completion_total_liabilities': article_data['completion_total_liabilities'],
            'completion_total_equity': article_data['completion_total_equity'],
            'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
            'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
            'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
            'completion_net_profit_margin': article_data['completion_net_profit_margin'],
            'completion_return_on_assets': article_data['completion_return_on_assets'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'completion_current_ratio': article_data['completion_current_ratio'],
            'completion_quick_ratio': article_data['completion_quick_ratio'],
            'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
            'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
            'completion_price_to_earnings': article_data['completion_price-to-earnings'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction'],
            'sector_data_annual': json_df
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

    return None

def update_or_create_compagny_sector(ticker, language, database):
    
    # Get all the information about the country
    stock_instance = Stock.objects.get(symbol=str(ticker))
    stock_info = StockMeta.objects.get(symbol_id=stock_instance.id)

    country_info = CountryInfo(country_iso=stock_info.country)
    country_iso = country_info.country_iso
    country = country_info.get_country()
    exchanges = country_info.get_exchanges()
    sector = stock_info.sector
    compagny_name = stock_info.compagny_name

    # Get the list of symbols
    symbols = get_symbols_by_country_and_sector(country_iso, sector)
    stock_info = get_stock_information(symbols)

    # Eliminate every stock that has negative revenue
    filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)
    
    analysis_dict = {}
    ##################
    # Financial Data #
    ##################
    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'income_statement_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.income_statement_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ################
    # BALANCE SHEET#
    ################
    params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'balance_sheet_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.balance_sheet_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df
    
    ################
    # Cash Flow#
    ################
    params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'cash_flow_statement_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.cash_flow_statement_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Profitability Ratios Financiers#
    ##################################
    params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'profitability_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.profitability_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df
    
    ##################################
    # Liquidity Ratios Financiers#
    ##################################
    params_list = ['Current Ratio', 'Quick Ratio']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'liquidity_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.liquidity_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Solvency Ratios Financiers#
    ##################################
    params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'solvency_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.solvency_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Valuation Ratios Financiers#
    ##################################
    params_list = ['Price-to-Earnings']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'valuation_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.valuation_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    article_data, json_df = compagny_sector_analysis(
        country_name=country,
        sector=sector,
        analysis_dict=analysis_dict,
        compagny = compagny_name
    )

    slug_country = country.replace('.', '-').replace(' ', '-')
    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug_ticker = ticker.replace('.', '-').replace(' ', '-')
    slug = f"english-{slug_ticker}-{sector_slug}-{slug_country}-analysis"
    tags_list = [f"{ticker}", f"{sector}", "Company vs. Sector", f"{country}"]
    
    article, created = database.objects.update_or_create(
        slug=slug,
        defaults={
            'symbol': stock_instance,
            'compagny_name': compagny_name,
            'country': country,
            'sector': sector,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_revenue': article_data['completion_revenue'],
            'completion_gross_profit': article_data['completion_gross_profit'],
            'completion_net_income': article_data['completion_net_income'],
            'completion_ebitda': article_data['completion_ebitda'],
            'completion_total_assets': article_data['completion_total_assets'],
            'completion_total_liabilities': article_data['completion_total_liabilities'],
            'completion_total_equity': article_data['completion_total_equity'],
            'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
            'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
            'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
            'completion_net_profit_margin': article_data['completion_net_profit_margin'],
            'completion_return_on_assets': article_data['completion_return_on_assets'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'completion_current_ratio': article_data['completion_current_ratio'],
            'completion_quick_ratio': article_data['completion_quick_ratio'],
            'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
            'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
            'completion_price_to_earnings': article_data['completion_price-to-earnings'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction'],
            'sector_data_annual': json_df
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

    return None

def update_or_create_compagny_industry(ticker, language, database):
    
    # Get all the information about the country
    stock_instance = Stock.objects.get(symbol=str(ticker))
    stock_info = StockMeta.objects.get(symbol_id=stock_instance.id)

    country_info = CountryInfo(country_iso=stock_info.country)
    country_iso = country_info.country_iso
    country = country_info.get_country()
    exchanges = country_info.get_exchanges()
    industry = stock_info.industry
    compagny_name = stock_info.compagny_name

    # Get the list of symbols
    symbols = get_symbols_by_country_and_industry(country_iso, industry)
    stock_info = get_stock_information(symbols)

    # Eliminate every stock that has negative revenue
    filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)
    
    analysis_dict = {}
    ##################
    # Financial Data #
    ##################
    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'income_statement_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.income_statement_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ################
    # BALANCE SHEET#
    ################
    params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'balance_sheet_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.balance_sheet_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df
    
    ################
    # Cash Flow#
    ################
    params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'cash_flow_statement_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.cash_flow_statement_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Profitability Ratios Financiers#
    ##################################
    params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'profitability_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.profitability_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df
    
    ##################################
    # Liquidity Ratios Financiers#
    ##################################
    params_list = ['Current Ratio', 'Quick Ratio']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'liquidity_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.liquidity_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Solvency Ratios Financiers#
    ##################################
    params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'solvency_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.solvency_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    ##################################
    # Valuation Ratios Financiers#
    ##################################
    params_list = ['Price-to-Earnings']

    for param in params_list:

        param_df = country_info.compagny_sector_mean(
            filtered_stock_info_list=filtered_stock_info_list,
            table = 'valuation_ratio_data_annual',
            index = 'index',
            table_data = param,
            ticker=ticker
        )

        stock_df = stock_instance.valuation_ratio_data_annual
        stock_df = pd.DataFrame().from_dict(stock_df)
        index_column = stock_df.pop('index')
        stock_df.insert(0, 'index', index_column)
        stock_df.set_index('index', inplace=True)

        stock_df = stock_df.loc[param].astype(float)
        stock_df = pd.DataFrame({f"{ticker} {param}": stock_df})

        param_df = pd.concat([param_df, stock_df], axis=1)

        analysis_dict[param] = param_df

    article_data, json_df = compagny_industry_analysis(
        country_name=country,
        industry=industry,
        analysis_dict=analysis_dict,
        compagny = compagny_name
    )

    slug_country = country.replace('.', '-').replace(' ', '-')
    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{ticker}-{industry_slug}-{slug_country}-analysis"
    tags_list = [f"{ticker}", f"{industry}", "Company vs. Industry", f"{country}"]
    

    article, created = database.objects.update_or_create(
        slug=slug,
        defaults={
            'symbol': stock_instance,
            'compagny_name': compagny_name,
            'country': country,
            'industry': industry,
            'title': article_data['title'].replace('"', ''), 
            'language': str(language), 
            'slug': slug,
            'completion_revenue': article_data['completion_revenue'],
            'completion_gross_profit': article_data['completion_gross_profit'],
            'completion_net_income': article_data['completion_net_income'],
            'completion_ebitda': article_data['completion_ebitda'],
            'completion_total_assets': article_data['completion_total_assets'],
            'completion_total_liabilities': article_data['completion_total_liabilities'],
            'completion_total_equity': article_data['completion_total_equity'],
            'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
            'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
            'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
            'completion_net_profit_margin': article_data['completion_net_profit_margin'],
            'completion_return_on_assets': article_data['completion_return_on_assets'],
            'completion_return_on_equity': article_data['completion_return_on_equity'],
            'completion_current_ratio': article_data['completion_current_ratio'],
            'completion_quick_ratio': article_data['completion_quick_ratio'],
            'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
            'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
            'completion_price_to_earnings': article_data['completion_price-to-earnings'],
            'completion_conclusion': article_data['conclusion'],
            'introduction': article_data['introduction'],
            'industry_data_annual': json_df
        }
    )

    # Ajouter les tags à l'article
    article.tags.set(tags_list)
    article.save()

    return None

def update_or_create_biggest_countries_per_industry(language, industry, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        industry = industry

        if exchanges:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_industry(country_iso, industry)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

                if param == 'Revenue':
                    biggest_revenue_dict[f"{country}"] = {param:param_df}

    

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']
    
    biggests_countries = {}

    for key, value in biggest_revenue_dict.items():
        try:
            # Accéder à la dernière valeur de 'Revenue'
            last_revenue = value['Revenue'].iloc[-1]

            biggests_countries[key] = last_revenue
        except Exception:
            pass

    # Obtenez les 10 paires clé-valeur les plus grandes
    top_10_countries = heapq.nlargest(10, biggests_countries.items(), key=lambda x: x[1])

    for param in params_list:

        top_df = pd.DataFrame()

        for country in top_10_countries:
            country_series = analysis_dict[f"{country[0]} {param}"][param]
            country_df = pd.DataFrame({f'{country[0]} {param}': country_series})
            top_df = pd.concat([top_df, country_df], axis=1)
    
    article_data, json_df = biggest_industry_analysis(
        country_list=top_10_countries,
        industry=industry,
        analysis_dict=analysis_dict
    )

    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{industry_slug}-biggest-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'industry': industry,
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json_df
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_biggest_countries_per_sector(language, sector, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        sector = sector

        if exchanges:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_sector(country_iso, sector)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

                if param == 'Revenue':
                    biggest_revenue_dict[f"{country}"] = {param:param_df}

    

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']
    
    biggests_countries = {}

    for key, value in biggest_revenue_dict.items():
        try:
            # Accéder à la dernière valeur de 'Revenue'
            last_revenue = value['Revenue'].iloc[-1]

            biggests_countries[key] = last_revenue
        except Exception:
            pass

    # Obtenez les 10 paires clé-valeur les plus grandes
    top_10_countries = heapq.nlargest(10, biggests_countries.items(), key=lambda x: x[1])

    for param in params_list:

        top_df = pd.DataFrame()

        for country in top_10_countries:
            country_series = analysis_dict[f"{country[0]} {param}"][param]
            country_df = pd.DataFrame({f'{country[0]} {param}': country_series})
            top_df = pd.concat([top_df, country_df], axis=1)
    
    article_data, json_df = biggest_sector_analysis(
        country_list=top_10_countries,
        sector=sector,
        analysis_dict=analysis_dict
    )

    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug = f"english-{sector_slug}-biggest-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'sector': sector,
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json_df
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_countries_per_industry(language, industry, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        industry = industry

        if exchanges:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_industry(country_iso, industry)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}


    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        for key, value in analysis_dict.items():
            try:
                # Accéder à la dernière valeur de 'Revenue'
                last_revenue = value[param].iloc[-1]

                biggests_countries[key] = last_revenue
            except Exception:
                pass

        # Obtenez les 10 paires clé-valeur les plus grandes
        top_10_countries = heapq.nlargest(10, biggests_countries.items(), key=lambda x: x[1])
        

        for country in top_10_countries:
            country_series = analysis_dict[f"{country[0]}"][param]
            country_df = pd.DataFrame({f'{country[0]}': country_series})
            top_df = pd.concat([top_df, country_df], axis=1)

        biggests_countries = {}

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_industry_analysis(
        industry=industry,
        analysis_dict=analysis_dict
    )

    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{industry_slug}-biggest-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'industry': industry,
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_compagny_countries_per_industry(language, country_name, industry, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        industry = industry

        if exchanges and country_name == country:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_industry(country_iso, industry)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_top_stock_list(stock_information=stock_info)

            filtered_stock_info_list = [i for i in filtered_stock_info_list if i.exchange_code in exchanges]

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        value_df = analysis_dict[param][param]

        value_df = value_df.loc[:, value_df.loc[value_df.index[-1]].nlargest(10).index]

        top_df = pd.concat([top_df, value_df], axis=1)

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_compagny_industry_analysis(
        country=country_name,
        industry=industry,
        analysis_dict=analysis_dict
    )

    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{industry_slug}-top-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'industry': industry,
                'country': article_data['country'],
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_countries_per_sector(language, sector, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        sector = sector

        if exchanges:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_sector(country_iso, sector)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_stock_list(stock_information=stock_info)

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.sector_mean(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                analysis_dict[f"{country} {param}"] = {param:param_df}


    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        for key, value in analysis_dict.items():
            try:
                # Accéder à la dernière valeur de 'Revenue'
                last_revenue = value[param].iloc[-1]

                biggests_countries[key] = last_revenue
            except Exception:
                pass

        # Obtenez les 10 paires clé-valeur les plus grandes
        top_10_countries = heapq.nlargest(10, biggests_countries.items(), key=lambda x: x[1])
        

        for country in top_10_countries:
            country_series = analysis_dict[f"{country[0]}"][param]
            country_df = pd.DataFrame({f'{country[0]}': country_series})
            top_df = pd.concat([top_df, country_df], axis=1)

        biggests_countries = {}

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_sector_analysis(
        sector=sector,
        analysis_dict=analysis_dict
    )

    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug = f"english-{sector_slug}-biggest-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'sector': sector,
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_compagny_countries_per_sector(language, country_name, sector, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        sector = sector

        if exchanges and country_name == country:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_sector(country_iso, sector)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_top_stock_list(stock_information=stock_info)

            filtered_stock_info_list = [i for i in filtered_stock_info_list if i.exchange_code in exchanges]

            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        value_df = analysis_dict[param][param]

        value_df = value_df.loc[:, value_df.loc[value_df.index[-1]].nlargest(10).index]

        top_df = pd.concat([top_df, value_df], axis=1)

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_compagny_sector_analysis(
        country=country_name,
        sector=sector,
        analysis_dict=analysis_dict
    )

    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug = f"english-{sector_slug}-top-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'sector': sector,
                'country': article_data['country'],
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_growth_compagny_industry(language, country_name, industry, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        industry = industry

        if exchanges and country_name == country:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_industry(country_iso, industry)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_top_stock_list(stock_information=stock_info)

            filtered_stock_info_list = [i for i in filtered_stock_info_list if i.exchange_code in exchanges]

            filtered_stock_info_list = country_info.growth_list(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = 'Revenue'
                )
            
            
            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        value_df = analysis_dict[param][param]

        value_df = value_df.loc[:, value_df.loc[value_df.index[-1]].nlargest(10).index]

        top_df = pd.concat([top_df, value_df], axis=1)
    

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_growth_compagny_industry_analysis(
        country=country_name,
        industry=industry,
        analysis_dict=analysis_dict
    )

    industry_slug = industry.replace('.', '-').replace(' ', '-')
    slug = f"english-{industry_slug}-top-growth-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'industry': industry,
                'country': article_data['country'],
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None

def update_or_create_top_growth_compagny_sector(language, country_name, sector, database):
    
    # Get all the information about the country
    unique_country_iso_list = StockMeta.objects.values_list('country', flat=True).distinct()
    analysis_dict = {}
    biggest_revenue_dict = {}

    for country_iso in unique_country_iso_list:

        country_info = CountryInfo(country_iso=country_iso)
        country_iso = country_info.country_iso
        country = country_info.get_country()
        exchanges = country_info.get_exchanges()
        sector = sector

        if exchanges and country_name == country:

            # Get the list of symbols
            symbols = get_symbols_by_country_and_sector(country_iso, sector)
            stock_info = get_stock_information(symbols)

            # Eliminate every stock that has negative revenue
            filtered_stock_info_list = country_info.filtered_top_stock_list(stock_information=stock_info)

            filtered_stock_info_list = [i for i in filtered_stock_info_list if i.exchange_code in exchanges]

            filtered_stock_info_list = country_info.growth_list(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = 'Revenue'
                )
            
            
            ##################
            # Financial Data #
            ##################
            params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'income_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ################
            # BALANCE SHEET#
            ################
            params_list = ['Total Assets', 'Total Liabilities', 'Total Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'balance_sheet_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            ################
            # Cash Flow#
            ################
            params_list = ['Cash Flow from Operations', 'Cash Flow from Investing', 
                           'Cash Flow from Financing']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'cash_flow_statement_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Profitability Ratios Financiers#
            # ##################################
            params_list = ['Net Profit Margin', 'Return on Assets', 'Return on Equity']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'profitability_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}
            
            # ##################################
            # # Liquidity Ratios Financiers#
            # ##################################
            params_list = ['Current Ratio', 'Quick Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'liquidity_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            # ##################################
            # # Solvency Ratios Financiers#
            # ##################################
            params_list = ['Debt-to-Equity Ratio', 'Debt Service Coverage Ratio']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'solvency_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

            ##################################
            # Valuation Ratios Financiers#
            ##################################
            params_list = ['Price-to-Earnings']

            for param in params_list:

                param_df = country_info.compagnies_df(
                    filtered_stock_info_list=filtered_stock_info_list,
                    table = 'valuation_ratio_data_annual',
                    index = 'index',
                    table_data = param
                )

                param_df = param_df.T.drop_duplicates().T

                analysis_dict[f"{param}"] = {param:param_df}

    params_list = ['Revenue', 'Gross Profit', 'Net Income', 'EBITDA', 
                   'Total Assets', 'Total Liabilities', 'Total Equity', 
                   'Cash Flow from Operations', 'Cash Flow from Investing', 
                   'Cash Flow from Financing', 'Net Profit Margin', 
                   'Return on Assets', 'Return on Equity', 'Current Ratio', 
                   'Quick Ratio', 'Debt-to-Equity Ratio', 
                   'Debt Service Coverage Ratio', 'Price-to-Earnings']

    top_df = pd.DataFrame()
    biggests_countries = {}

    for param in params_list:

        value_df = analysis_dict[param][param]

        value_df = value_df.loc[:, value_df.loc[value_df.index[-1]].nlargest(10).index]

        top_df = pd.concat([top_df, value_df], axis=1)
    

    # Get the current year
    current_year = str(datetime.now().year)

    # Check if the current year exists in the index and if there are any values
    if current_year in top_df.index:
        # Drop the row corresponding to the current year
        top_df.drop(current_year, inplace=True)

    analysis_dict = top_df.to_dict()

    article_data = top_growth_compagny_sector_analysis(
        country=country_name,
        sector=sector,
        analysis_dict=analysis_dict
    )

    sector_slug = sector.replace('.', '-').replace(' ', '-')
    slug = f"english-{sector_slug}-top-growth-compagny-analysis"
    try:
        database.objects.update_or_create(
            slug=slug,
            defaults={
                'sector': sector,
                'country': article_data['country'],
                'title': article_data['title'].replace('"', ''), 
                'language': str(language), 
                'slug': slug,
                'completion_revenue': article_data['completion_revenue'],
                'completion_gross_profit': article_data['completion_gross_profit'],
                'completion_net_income': article_data['completion_net_income'],
                'completion_ebitda': article_data['completion_ebitda'],
                'completion_total_assets': article_data['completion_total_assets'],
                'completion_total_liabilities': article_data['completion_total_liabilities'],
                'completion_total_equity': article_data['completion_total_equity'],
                'completion_cash_flow_from_operations': article_data['completion_cash_flow_from_operations'],
                'completion_cash_flow_from_investing': article_data['completion_cash_flow_from_investing'],
                'completion_cash_flow_from_financing': article_data['completion_cash_flow_from_financing'],
                'completion_net_profit_margin': article_data['completion_net_profit_margin'],
                'completion_return_on_assets': article_data['completion_return_on_assets'],
                'completion_return_on_equity': article_data['completion_return_on_equity'],
                'completion_current_ratio': article_data['completion_current_ratio'],
                'completion_quick_ratio': article_data['completion_quick_ratio'],
                'completion_debt_equity_ratio' : article_data['completion_debt-to-equity_ratio'],
                'completion_debt_service_coverage_ratio' : article_data['completion_debt_service_coverage_ratio'],
                'completion_price_to_earnings': article_data['completion_price-to-earnings'],
                'completion_conclusion': article_data['conclusion'],
                'introduction': article_data['introduction'],
                'sector_data_annual': json.dumps(analysis_dict)
            }
        )
    except Exception as e:
        print(e)

    return None
    

# function that make a query to get the data of the financial article and return the page
def return_article(request, symbol, language, database):
    # store the data in a query
    query = database.objects.get(symbol=symbol, language=str(language))
    # return the page with the data
    return render(request, 
                "articles/articles/income_generated.html", 
                {'query': query})

# Fonction mise à jour pour gérer une liste d'exchange codes
def get_symbols_by_country_and_sector(country, sector):
    stock_meta_filtered = StockMeta.objects.filter(country=country, sector=sector)
    symbols = stock_meta_filtered.values_list('symbol__symbol', flat=True)
    return symbols

# Fonction mise à jour pour gérer une liste d'exchange codes
def get_symbols_by_country_and_industry(country, industry):
    stock_meta_filtered = StockMeta.objects.filter(country=country, industry=industry)
    symbols = stock_meta_filtered.values_list('symbol__symbol', flat=True)
    return symbols

# Récupérer les informations de Stock
def get_stock_information(symbols):
    stock_information = Stock.objects.filter(symbol__in=symbols)
    return stock_information