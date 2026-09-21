from storages.csv_storage import Csvstorage
from storages.txt_storage import Txtstorage
from storages.json_storage import Jsonstorage
from models_shipping.shippings import Shippings
import argparse

parser=argparse.ArgumentParser(
  description="Analysis shipping delay"
)
parser.add_argument(
  "source",
  type=str,
  help="source file txt to Analysis data"
)
parser.add_argument(
  "destintion",
  type=str,
  help="destintion for put file csv after Analysis"
)
args=parser.parse_args()
shipping=Shippings(Jsonstorage,Csvstorage,Txtstorage)
data=shipping.from_txt(args.source)
shipping.data_change(data)
data=shipping.to_csv(args.destintion)
shipping.load_csv(data)