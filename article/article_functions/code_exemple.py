# country = 'CA'
    # # Obtenez tous les secteurs sans doublon
    # unique_exchange_codes = StockMeta.objects.filter(country=country).exclude(exchange_code__isnull=True).exclude(exchange_code='').values_list('exchange_code', flat=True).distinct()

    # # Convertir en liste (si nécessaire)
    # unique_sectors_list = list(unique_exchange_codes)

    # print(unique_sectors_list)
    # print(len(unique_sectors_list))

    # Exemple d'utilisation







    # country_info = Canada()
    # country = country_info.country
    # sector = 'Financial Services'
    # exchange_code = country_info.exchange_list
    # symbols = get_symbols_by_country_and_sector(country, sector, exchange_code)
    # stock_info = get_stock_information(symbols)
    # print(len(symbols))

    # # Stocker les "Net Income Ratio" pour chaque symbole
    # net_income_ratios = {}


    # for stock in stock_info:
    #     try:

    #         # transform the query into a dataframe
    #         df = pd.DataFrame().from_dict(stock.income_statement_data_annual)


    #         if not df.empty:
    #             # Extraire la colonne 'index'
    #             index_column = df.pop('index')

    #             # Réinsérer la colonne 'index' à la première position
    #             df.insert(0, 'index', index_column)

    #             # Définir la colonne 'index' comme index
    #             df.set_index('index', inplace=True)

                

    #             # Stocker les ratios de revenus nets dans un dictionnaire
    #             revenue_series = df.loc["Revenue"].astype(float)
    #             net_income_ratio_series = df.loc["Net Income Ratio"].astype(float)

    #             if stock.symbol == "RY.TO":
    #                 symbol_to_analys = stock.symbol
    #                 stock_series = df.loc["Net Income Ratio"].astype(float)

    #             elif (revenue_series <= 0).any():
    #                 pass
    #             elif (net_income_ratio_series > 1).any():
    #                 pass
    #             else:
    #                 # net_income_ratios[stock.symbol] = df.loc["Net Income Ratio"].astype(float)
    #                 if not net_income_ratios:
    #                     net_income_ratios[stock.symbol] = df.loc["Net Income Ratio"].astype(float)
    #                 else:
    #                     for key, net_income_ratios_df in net_income_ratios.items():
    #                         if net_income_ratios_df.equals(df):
    #                             pass
    #                         else:
    #                             net_income_ratios[stock.symbol] = df.loc["Net Income Ratio"].astype(float)

    #     except Exception:
    #         pass

    # df_sum = None
    # for key, value in net_income_ratios.items():
    #     if df_sum is not None:
    #          df_sum = df_sum.add(value, fill_value=0)
    #     else:
    #         df_sum = value
        
    # if df_sum is not None:
    #     # Calculer la moyenne
    #     df_mean = df_sum / len(net_income_ratios)
    #     df_benchmark = pd.DataFrame({'Benchmark': df_mean})
    #     df_stock = pd.DataFrame({symbol_to_analys: stock_series})
    #     result_df = pd.concat([df_benchmark, df_stock], axis=1)
    #     print(len(net_income_ratios))
    #     print(stock_series)
    #     print(result_df)

    #     fig = px.line(
    #         result_df,
    #         x=result_df.index,
    #         y=['Benchmark', symbol_to_analys]
    #     )

    #     fig.show()

    # else:
    #     print("No data available.")