from pathlib import Path 

class Txtstorage:
  
  def __init__(self,source,destination):
    self.source=Path(source)
    self.destination=Path(destination)
  def load(self):
    print("file test in class Textstorage: ",self.source)
    print("self.destination: ",self.destination)
    if self.source.exists():
      shippings=[]
      for row in self.source.rglob("*.txt"):
        print("file from rglob: ",row)
        with open(row,"r",encoding="utf-8") as f:
          for line in f:
            shippings.append(line)
      return shippings
    else:
      print(f"file {self.source} is not exists")
      return []
  def append_shipping(self,data):
    if not self.destination.exists():
      self.destination.mkdir(parents=True,exist_ok=True)
    with open(self.destination/"errors_shippings_file.txt","a",encoding="utf-8") as f:
      f.write(f"{data}\n")