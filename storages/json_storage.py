from pathlib import Path 
import json

class Jsonstorage:
  def __init__(self,destination):
    self.destination=Path(destination)

  def save(self,data):
    with open(self.destination/"shipping_file.json","w",encoding="utf-8") as f:
      json.dump(data,f,ensure_ascii=False,indent=4)

  def load(self):
    if self.destination.exists():
      for file in self.destination.rglob("*.json"):
        with open(file,"r",encoding="utf-8") as f:
          return json.load(f)
      return []