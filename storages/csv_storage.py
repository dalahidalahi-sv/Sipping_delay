from pathlib import Path 
import csv

class Csvstorage:
  path_log=Path(__file__).resolve().parent.parent
  log=path_log / "storage_files"
  log.mkdir(exist_ok=True,parents=True)
  filename=log / "shippings_data.csv"
  def __init__(self):
    self.file=Csvstorage.filename
  def load(self):
    if self.file.exists():
      with open(self.file,"r",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        data=[]
        for line in reader:
          data.append(line)
        return data
    else:
      return
  def save(self,data):
    with open(self.file,"w",newline="",encoding="utf-8") as f:
      writer=csv.DictWriter(f,fieldnames=["shipping_id","port","departure_date","expected_date","date_arrival","delay_duration","delay_status"])

      writer.writeheader()
      writer.writerows(data)      