from financetoolkit import Discovery
from .models import Stock

api_key="95516b41db975cfad5fcca2e43dbab6d"

# Initialize the Discovery module
discovery = Discovery(api_key=api_key)


stock_list = discovery.get_stock_list()


for index, row in stock_list.iterrows():
    symbol = index
    name = row['Name']
    exchange = row['Exchange']
    exchange_code = row['Exchange Code']




    Stock.objects.update_or_create(
            symbol=symbol,
            defaults={
                'symbol': symbol,
                'compagny_name': name, 
                'exchange': exchange, 
                'exchange_code': exchange_code, 
            }
        )