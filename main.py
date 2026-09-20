from storages.csv_storage import Csvstorage
from storages.txt_storage import Txtstorage
from storages.json_storage import Jsonstorage
from models_shipping.shippings import Shippings

shipping=Shippings(Jsonstorage,Csvstorage,Txtstorage)
data=shipping.from_txt()
shipping.data_change(data)
data=shipping.to_csv()
shipping.load_csv(data)