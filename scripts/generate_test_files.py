import random
from datetime import datetime,timedelta
from pathlib import Path 

FILE_PATH=Path(__file__).resolve().parent.parent
FILE_TEXT=FILE_PATH / "files_txt"
FILE_TEXT.mkdir(exist_ok=True,parents=True)

PORTS = ["dalahi_port", "dx_port", "rotterdam", "shanghai", "jebel_ali", "singapore"]

def random_date(start_yers=2026,end_yers=2026):

  if random.random() < 0.15:
    error_type=random.choice([
      "invalid_month",
      "invalid_day",
      "out_of_range",
      "empty",
      "text"
    ])

    if error_type == "invalid_month":
      month=random.choice([0,13,77,99,100])
      days=random.randint(1,28)
      return f"{2026}-{month:02d}-{days:02d}"
    elif error_type == "invalid_day":
      month=random.randint(1,28)
      days=random.choice([0,13,66,88])
      return f"{2026}-{month:02d}-{days:02d}"
    elif error_type == "out_of_range":
      yers=random.choice([2026,9999,234598])
      month=random.randint(1,12)
      days=random.randint(1,28)
      return f"{yers}-{month}-{days}"
    elif error_type == "empty":
      return ""
    elif error_type == "text":
      return "not days"
  else:
    start=datetime(2026,1,1)
    end=datetime(2026,12,31)
    delta=end - start
    random_days=random.randint(1,delta.days)
    days=start + timedelta(days=random_days)
    return days.strftime("%Y-%m-%d")

def generat_shipping_row(shipping_id):
  port=random.choice(PORTS)
  departure=random_date()
  excepted=random_date()
  arrivel=random_date()
  return f"{shipping_id},{port},{departure},{excepted},{arrivel}"

def generate_files(total_row=100_000,file_count=10):

  file_count_row=total_row // file_count
  print(file_count_row)
  for file_id in range(file_count):
    filename=FILE_TEXT / f"shipping_{file_id+1}.txt"
    with open(filename,"w",encoding="utf-8") as file:
      start=file_id * file_count_row + 1
      end=start + file_count_row
      for shipping_id in range(start,end):
        line=generat_shipping_row(shipping_id)
        file.write(line + "\n")
      print(f"file was created {file_id+1}.txt")
if __name__=="__main__":
  TOTAL_ROW=100_000
  FILE_COUNT=10
  generate_files(TOTAL_ROW,FILE_COUNT)
  print("All file is created")