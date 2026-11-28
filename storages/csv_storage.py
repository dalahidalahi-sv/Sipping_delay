from pathlib import Path 
import csv

class Csvstorage:
  def __init__(self,destination):
    self.destination=Path(destination)
  def load(self):
    if self.destination.exists():
      data=[]
      for file in self.destination.rglob("*.csv"):
        with open(file,"r",encoding="utf-8") as f:
          reader=csv.DictReader(f)
          for line in reader:
            data.append(line)
      return data
    else:
      return
  def save(self,data):
    if not self.destination.exists():
      self.destination.mkdir(parents=True,exist_ok=True)
    with open(self.destination/"shipping_file.csv","w",newline="",encoding="utf-8") as f:
      writer=csv.DictWriter(f,fieldnames=["shipping_id","port","departure_date","expected_date","date_arrival","delay_duration","delay_status"])

      writer.writeheader()
      writer.writerows(data)      