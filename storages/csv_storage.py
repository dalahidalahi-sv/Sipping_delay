from pathlib import Path 
import csv

class Csvstorage:
  def __init__(self):
    pass
  def load(self,path_destintion):
    source=Path(path_destintion)
    if source.exists():
      data=[]
      for file in source.rglob("*.csv"):
        with open(file,"r",encoding="utf-8") as f:
          reader=csv.DictReader(f)
          for line in reader:
            data.append(line)
      return data
    else:
      return
  def save(self,data,path_destintion):
    destintion=Path(path_destintion)
    if not destintion.exists:
      destintion.mkdir(parents=True,exist_ok=True)
    with open(destintion/"shipping_file.csv","w",newline="",encoding="utf-8") as f:
      writer=csv.DictWriter(f,fieldnames=["shipping_id","port","departure_date","expected_date","date_arrival","delay_duration","delay_status"])

      writer.writeheader()
      writer.writerows(data)      