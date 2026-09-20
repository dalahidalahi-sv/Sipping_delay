from pathlib import Path 

class Txtstorage:
  path_txt=Path(__file__).resolve().parent.parent
  txt_folder=path_txt/"files_txt"
  txt_folder.mkdir(exist_ok=True)
  
  txt_errors_folder=path_txt/"errors_file"
  txt_errors_folder.mkdir(exist_ok=True)
  file_errors=txt_errors_folder/"file_error.txt"
  def __init__(self):
    self.file_txt=Txtstorage.txt_folder
    self.file_error=Txtstorage.file_errors
  def load(self):
    if self.txt_folder.exists():
      shippings=[]
      for row in self.txt_folder.rglob("*.txt"):
        with open(row,"r",encoding="utf-8") as f:
          for line in f:
            shippings.append(line)
      return shippings
    else:
      print("sory we can help you ")
      return []

  def append_shipping(self,data):
    with open(self.file_errors,"a",encoding="utf-8") as f:
      f.write(f"{data}\n")