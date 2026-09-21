from pathlib import Path 
import csv

class Csvstorage:
  def __init__(self,destintion):
    self.destintion=Path(destintion)
  def load(self):
    if self.destintion.exists():
      data=[]
      for file in self.destintion.rglob("*.csv"):
        with open(file,"r",encoding="utf-8") as f:
          reader=csv.DictReader(f)
          for line in reader:
            data.append(line)
      return data
    else:
      return
  def save(self,data):
    if not self.destintion.exists:
      destintion.mkdir(parents=True,exist_ok=True)
    with open(self.destintion/"shipping_file.csv","w",newline="",encoding="utf-8") as f:
      writer=csv.DictWriter(f,fieldnames=["shipping_id","port","departure_date","expected_date","date_arrival","delay_duration","delay_status"])

      writer.writeheader()
      writer.writerows(data)      