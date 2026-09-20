from pathlib import Path 
import json

class Jsonstorage:
  folder_path=Path(__file__).resolve().parent.parent
  storage_file=folder_path / "storage_files"
  storage_file.mkdir(exist_ok=True,parents=True)
  filename=storage_file / "shipping.json"
  def __init__(self):
    self.file=Jsonstorage.filename

  def save(self,data):
    with open(self.file,"w",encoding="utf-8") as f:
      json.dump(data,f,ensure_ascii=False,indent=4)

  def load(self):
    if self.file.exists():
      with open(self.file,"r",encoding="utf-8") as f:
        return json.load(f)
    return []