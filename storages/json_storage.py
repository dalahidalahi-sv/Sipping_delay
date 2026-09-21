from pathlib import Path 
import json

class Jsonstorage:
  def __init__(self,destintion):
    self.destintion=Path(destintion)

  def save(self,data):
    with open(self.destintion/"shipping_file.json","w",encoding="utf-8") as f:
      json.dump(data,f,ensure_ascii=False,indent=4)

  def load(self):
    if self.destintion.exists():
      for file in self.destintion.rglob("*.json"):
        with open(file,"r",encoding="utf-8") as f:
          return json.load(f)
      return []