import pandas as pd
import plotly.express as px
import numpy as np
import heapq

class CountryInfo:
    def __init__(self, country_iso, exchange_list=None):
        if exchange_list is None:
            exchange_list = {
                'CR': {'exchanges': [], 'country': 'Costa Rica'},
                'MA': {'exchanges': [], 'country': 'Morocco'},
                'MK': {'exchanges': [], 'country': 'Macedonia'},
                'GR': {'exchanges': ['ATH'], 'country': 'Greece'},
                'CO': {'exchanges': [], 'country': 'Colombia'},
                'BE': {'exchanges': ['EURONEXT'], 'country': 'Belgium'},
                'KYG': {'exchanges': [], 'country': 'Cayman Islands'},
                'GF': {'exchanges': [], 'country': 'French Guiana'},
                'AZ': {'exchanges': [], 'country': 'Azerbaijan'},
                'GL': {'exchanges': [], 'country': 'Greenland'},
                'FK': {'exchanges': [], 'country': 'Falkland Islands'},
                'RU': {'exchanges': ['MCX'], 'country': 'Russia'},
                'MM': {'exchanges': [], 'country': 'Myanmar'},
                'PE': {'exchanges': [], 'country': 'Peru'},
                'DK': {'exchanges': ['CPH'], 'country': 'Denmark'},
                'SI': {'exchanges': [], 'country': 'Slovenia'},
                'SN': {'exchanges': [], 'country': 'Senegal'},
                'CZ': {'exchanges': [], 'country': 'Czech Republic'},
                'SG': {'exchanges': ['SES'], 'country': 'Singapore'},
                'US': {'exchanges': ['NYSE', 'NASDAQ'], 'country': 'United States'},
                'KR': {'exchanges': ['KOE'], 'country': 'South Korea'},
                'JP': {'exchanges': ['JPX'], 'country': 'Japan'},
                'BS': {'exchanges': [], 'country': 'Bahamas'},
                'NZ': {'exchanges': ['NZE'], 'country': 'New Zealand'},
                'KZ': {'exchanges': [], 'country': 'Kazakhstan'},
                'AE': {'exchanges': ['DFM'], 'country': 'United Arab Emirates'},
                'UY': {'exchanges': [], 'country': 'Uruguay'},
                'AU': {'exchanges': ['ASX'], 'country': 'Australia'},
                'CL': {'exchanges': ['SGO'], 'country': 'Chile'},
                'QA': {'exchanges': ['DOH'], 'country': 'Qatar'},
                'NL': {'exchanges': ['EURONEXT'], 'country': 'Netherlands'},
                'IN': {'exchanges': ['BSE', 'NSE'], 'country': 'India'},
                'CN': {'exchanges': ['SHH'], 'country': 'China'},
                'GE': {'exchanges': [], 'country': 'Georgia'},
                'EE': {'exchanges': [], 'country': 'Estonia'},
                'MZ': {'exchanges': [], 'country': 'Mozambique'},
                'BM': {'exchanges': [], 'country': 'Bermuda'},
                'AT': {'exchanges': ['VIE'], 'country': 'Austria'},
                'CI': {'exchanges': [], 'country': 'Ivory Coast'},
                'VN': {'exchanges': [], 'country': 'Vietnam'},
                'LI': {'exchanges': [], 'country': 'Liechtenstein'},
                'KW': {'exchanges': ['KUW'], 'country': 'Kuwait'},
                'AR': {'exchanges': ['BUE'], 'country': 'Argentina'},
                'ZM': {'exchanges': [], 'country': 'Zambia'},
                'TC': {'exchanges': [], 'country': 'Turks and Caicos Islands'},
                'BR': {'exchanges': ['SAO'], 'country': 'Brazil'},
                'NA': {'exchanges': [], 'country': 'Namibia'},
                'PL': {'exchanges': ['WSE'], 'country': 'Poland'},
                'MY': {'exchanges': [], 'country': 'Malaysia'},
                'HK': {'exchanges': [], 'country': 'Hong Kong'},
                'MC': {'exchanges': [], 'country': 'Monaco'},
                'MT': {'exchanges': [], 'country': 'Malta'},
                'MQ': {'exchanges': [], 'country': 'Martinique'},
                'BW': {'exchanges': [], 'country': 'Botswana'},
                'VG': {'exchanges': [], 'country': 'British Virgin Islands'},
                'GI': {'exchanges': [], 'country': 'Gibraltar'},
                'AI': {'exchanges': [], 'country': 'Anguilla'},
                'EG': {'exchanges': ['CAI'], 'country': 'Egypt'},
                'SE': {'exchanges': ['STO'], 'country': 'Sweden'},
                'CH': {'exchanges': ['SIX'], 'country': 'Switzerland'},
                'SA': {'exchanges': ['SAU'], 'country': 'Saudi Arabia'},
                'DE': {'exchanges': ['XETRA', 'DUS', 'BER', 'HAM', 'MUN'], 'country': 'Germany'},
                'LU': {'exchanges': [], 'country': 'Luxembourg'},
                'TW': {'exchanges': ['TAI'], 'country': 'Taiwan'},
                'CA': {'exchanges': ['TSX'], 'country': 'Canada'},
                'SK': {'exchanges': [], 'country': 'Slovakia'},
                'LT': {'exchanges': [], 'country': 'Lithuania'},
                'PR': {'exchanges': [], 'country': 'Puerto Rico'},
                'FR': {'exchanges': ['EURONEXT'], 'country': 'France'},
                'MU': {'exchanges': [], 'country': 'Mauritius'},
                'KY': {'exchanges': [], 'country': 'Cayman Islands'},
                'LV': {'exchanges': [], 'country': 'Latvia'},
                'CY': {'exchanges': [], 'country': 'Cyprus'},
                'PG': {'exchanges': [], 'country': 'Papua New Guinea'},
                'BB': {'exchanges': [], 'country': 'Barbados'},
                'NaN': {'exchanges': [], 'country': 'Non applicable'},
                'MX': {'exchanges': ['MEX'], 'country': 'Mexico'},
                'RO': {'exchanges': [], 'country': 'Romania'},
                'GG': {'exchanges': [], 'country': 'Guernsey'},
                'CW': {'exchanges': [], 'country': 'Curaçao'},
                'TZ': {'exchanges': [], 'country': 'Tanzania'},
                'UK': {'exchanges': ['LSE', 'IOB'], 'country': 'United Kingdom'},
                'HU': {'exchanges': ['BUD'], 'country': 'Hungary'},
                'PH': {'exchanges': ['PRA'], 'country': 'Philippines'},
                'MO': {'exchanges': [], 'country': 'Macao'},
                'FI': {'exchanges': ['HEL'], 'country': 'Finland'},
                'KG': {'exchanges': [], 'country': 'Kyrgyzstan'},
                'ID': {'exchanges': [], 'country': 'Indonesia'},
                'IM': {'exchanges': [], 'country': 'Isle of Man'},
                'IE': {'exchanges': ['EURONEXT'], 'country': 'Ireland'},
                'GA': {'exchanges': [], 'country': 'Gabon'},
                'MN': {'exchanges': [], 'country': 'Mongolia'},
                'JE': {'exchanges': [], 'country': 'Jersey'},
                'RE': {'exchanges': [], 'country': 'Reunion'},
                'BD': {'exchanges': [], 'country': 'Bangladesh'},
                'PA': {'exchanges': [], 'country': 'Panama'},
                'UA': {'exchanges': [], 'country': 'Ukraine'},
                'ZA': {'exchanges': ['JNB'], 'country': 'South Africa'},
                'PT': {'exchanges': ['EURONEXT'], 'country': 'Portugal'},
                'ES': {'exchanges': ['BME'], 'country': 'Spain'},
                'NG': {'exchanges': [], 'country': 'Nigeria'},
                'NO': {'exchanges': ['OSL'], 'country': 'Norway'},
                'TH': {'exchanges': [], 'country': 'Thailand'},
                'IL': {'exchanges': ['TLV'], 'country': 'Israel'},
                'JO': {'exchanges': [], 'country': 'Jordan'},
                'BG': {'exchanges': [], 'country': 'Bulgaria'},
                'GB': {'exchanges': ['LSE', 'IOB'], 'country': 'United Kingdom'},
                'IT': {'exchanges': ['MIL'], 'country': 'Italy'},
                'BH': {'exchanges': [], 'country': 'Bahrain'},
                'IS': {'exchanges': [], 'country': 'Iceland'},
                'LB': {'exchanges': [], 'country': 'Lebanon'},
                'BY': {'exchanges': [], 'country': 'Belarus'},
                'TT': {'exchanges': [], 'country': 'Trinidad and Tobago'},
                'TR': {'exchanges': ['IST'], 'country': 'Turkey'}
            }
        self.country_iso = country_iso
        self.exchange_info = exchange_list.get(country_iso, {'exchanges': [], 'country': 'Unknown'})

    def get_country(self):
        return self.exchange_info['country']

    # calculate the mean of a sector
    def compagnies_df(self, filtered_stock_info_list, table, index, table_data):
        result_df = pd.DataFrame()
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                df.replace(['inf', '-inf'], np.nan, inplace=True)
                df.replace(np.nan, 0, inplace=True)

                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[table_data].astype(float)

                    df_benchmark = pd.DataFrame({f'{stock.compagny_name} {table_data}': revenue_series})
                    result_df = pd.concat([result_df, df_benchmark], axis=1)

            except Exception as e:
                print(e)
                pass

        else:
            print("No data available.")

        return result_df

    def get_exchanges(self):
        return self.exchange_info['exchanges']
    
    # calculate the mean of a sector
    def growth_list(self, filtered_stock_info_list, table, index, table_data):
        growth_dict = {}
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                df.replace(['inf', '-inf'], np.nan, inplace=True)
                df.replace(np.nan, 0, inplace=True)

                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[table_data].astype(float)

                    # Sélection des 5 dernières années
                    initial_value = revenue_series.iloc[0]
                    final_value = revenue_series.iloc[-1]

                    # Calcul de la croissance totale sur 5 ans
                    growth_total = (final_value - initial_value) / initial_value * 100

                    growth_dict[stock] = growth_total
                
                else:
                    print("No data available.")

            except Exception as e:
                print(e)
                pass
        
        # Utiliser un ensemble pour suivre les valeurs uniques
        unique_values = set()
        unique_dict = {}

        for stock, value in growth_dict.items():
            if value not in unique_values:
                unique_values.add(value)
                unique_dict[stock] = value

        # Extraire les 10 plus grandes valeurs avec les stocks correspondants
        top_10_stocks = heapq.nlargest(10, unique_dict.items(), key=lambda x: x[1])

        # Convertir les tuples en une liste de stocks uniquement
        top_10_stocks_list = [stock for stock, value in top_10_stocks]

        return top_10_stocks_list
    
    # use this function to filter the query (no revenue less than 0)
    def filtered_stock_list(self, stock_information):

        filtered_stock_info_list = list()

        for stock in stock_information:

            try:
                # Transform the query into a dataframe
                df = pd.DataFrame().from_dict(stock.income_statement_data_annual)

                if not df.empty:
                    # Extraire la colonne 'index'
                    index_column = df.pop('index')

                    # Réinsérer la colonne 'index' à la première position
                    df.insert(0, 'index', index_column)

                    # Définir la colonne 'index' comme index
                    df.set_index('index', inplace=True)

                    # Stocker les ratios de revenus nets dans un dictionnaire
                    revenue_series = df.loc["Revenue"].astype(float)
                    net_income_series = df.loc["Net Income"].astype(float)

                    if (revenue_series <= 0).any():
                        pass
                    elif (net_income_series <= -50).any():
                        pass
                    elif stock in filtered_stock_info_list:
                        pass
                    else:
                        filtered_stock_info_list.append(stock)

            except Exception as e:
                pass
        
        return filtered_stock_info_list
    
    # use this function to filter the query (no revenue less than 0)
    def filtered_top_stock_list(self, stock_information):

        filtered_stock_info_list = list()

        for stock in stock_information:

            try:
                # Transform the query into a dataframe
                df = pd.DataFrame().from_dict(stock.income_statement_data_annual)

                if not df.empty:
                    # Extraire la colonne 'index'
                    index_column = df.pop('index')

                    # Réinsérer la colonne 'index' à la première position
                    df.insert(0, 'index', index_column)

                    # Définir la colonne 'index' comme index
                    df.set_index('index', inplace=True)

                    # Stocker les ratios de revenus nets dans un dictionnaire
                    revenue_series = df.loc["Revenue"].astype(float)
                    net_income_series = df.loc["Net Income"].astype(float)

                    if (revenue_series <= 0).any():
                        pass
                    elif stock in filtered_stock_info_list:
                        pass
                    else:
                        filtered_stock_info_list.append(stock)

            except Exception as e:
                pass
        
        return filtered_stock_info_list

    # calculate the mean of a sector
    def sector_mean(self, filtered_stock_info_list, table, index, table_data):
        df_revenue_sum = None
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                df.replace(['inf', '-inf'], np.nan, inplace=True)
                df.replace(np.nan, 0, inplace=True)
                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[table_data].astype(float)

                    if df_revenue_sum is not None:
                        df_revenue_sum = df_revenue_sum.add(revenue_series, fill_value=0)
                    else:
                        df_revenue_sum = revenue_series
            except Exception as e:
                print(e)
                pass

        df_mean = None
        if df_revenue_sum is not None:
            # Calculer la moyenne
            df_mean = df_revenue_sum / len(filtered_stock_info_list)
            df_benchmark = pd.DataFrame({'Benchmark': df_mean})
            result_df = pd.concat([df_benchmark], axis=1)

        else:
            print("No data available.")

        return df_mean
    
    # calculate the mean of a sector
    def sector_mean_performance(self, filtered_stock_info_list, table, index):
        df_revenue_sum = None
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                df.replace(['inf', '-inf'], np.nan, inplace=True)
                df.replace(np.nan, 0, inplace=True)
                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[:, str(stock.symbol)].astype(float)

                    if df_revenue_sum is not None:
                        df_revenue_sum = df_revenue_sum.add(revenue_series, fill_value=0)
                    else:
                        df_revenue_sum = revenue_series
            except Exception as e:
                print(e)
                pass

        df_mean = None
        if df_revenue_sum is not None:
            # Calculer la moyenne
            df_mean = df_revenue_sum / len(filtered_stock_info_list)
            df_benchmark = pd.DataFrame({'Benchmark': df_mean})
            result_df = pd.concat([df_benchmark], axis=1)

        else:
            print("No data available.")

        return df_mean
    
    # calculate the mean of a sector
    def compagny_sector_mean(self, filtered_stock_info_list, table, index, table_data, ticker):
        df_revenue_sum = None
        stock_df = None 
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                pd.set_option('future.no_silent_downcasting', True)
                df.replace(['inf', '-inf'], np.nan, inplace=True)

                    
                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[table_data].astype(float)

                    if df_revenue_sum is not None:
                        df_revenue_sum = df_revenue_sum.add(revenue_series, fill_value=0)
                    else:
                        df_revenue_sum = revenue_series
            except Exception as e:
                pass

        df_mean = None
        if df_revenue_sum is not None:
            # Calculer la moyenne
            df_mean = df_revenue_sum / len(filtered_stock_info_list)
            df_benchmark = pd.DataFrame({f'Benchmark {table_data}': df_mean})
            result_df = pd.concat([df_benchmark, stock_df], axis=1)

        else:
            print("No data available.")

        return result_df
    
    # calculate the mean of a sector
    def compagny_sector_mean_performance(self, filtered_stock_info_list, table, index, table_data, ticker, column_name):
        df_revenue_sum = None
        stock_df = None
        for stock in filtered_stock_info_list:
            try:
                data = getattr(stock, table)
                df = pd.DataFrame().from_dict(data)
                pd.set_option('future.no_silent_downcasting', True)
                df.replace(['inf', '-inf'], np.nan, inplace=True)

                if str(stock.symbol) == ticker:
                    stock_df = df
                    index_column = stock_df.pop(index)
                    stock_df.insert(0, index, index_column)
                    stock_df.set_index(index, inplace=True)
                    stock_df = stock_df.loc[:, str(stock.symbol)].astype(float)    
                    stock_df = pd.DataFrame({f"{ticker} {column_name}": stock_df})


                if not df.empty:
                    index_column = df.pop(index)
                    df.insert(0, index, index_column)
                    df.set_index(index, inplace=True)

                    revenue_series = df.loc[:, str(stock.symbol)].astype(float)

                    if df_revenue_sum is not None:
                        df_revenue_sum = df_revenue_sum.add(revenue_series, fill_value=0)
                    else:
                        df_revenue_sum = revenue_series
            except Exception as e:
                pass

        df_mean = None
        if df_revenue_sum is not None:
            # Calculer la moyenne
            df_mean = df_revenue_sum / len(filtered_stock_info_list)
            df_benchmark = pd.DataFrame({f'Benchmark {column_name}': df_mean})
            result_df = pd.concat([df_benchmark, stock_df], axis=1)

        else:
            print("No data available.")
            return pd.DataFrame()

        return result_df
        
