from pathlib import Path
from datetime import datetime
from model_shipping.shipping import Shipping,Port
from config.logging_config import Logger
class Shippings:
  def __init__(self,Jsonstorage,Csvstorage,Txtstorage):
    self.json=Jsonstorage()
    self.csv=Csvstorage()
    self.txt=Txtstorage()
    self.logger=Logger("shippings")
    self.shippings_data=[]
    self.shippings_errors=[]
  def from_txt(self,source):
    data=self.txt.load(source)
    if data:
      shippings=[]
      for row in data:
        shippings.append(row.strip().split(","))
      self.logger.shipping_logger.info("finished read txt")
      return shippings
    else:
      None
  def data_change(self,shippings):
    self.logger.shipping_logger.info("start change data")
    if shippings:
        for row in shippings:
          shipping_id="UNKNOWN"
          port="UNKNOWN"
          try:
            shipping_id=row[0]
            port=row[1]
            departure_date=datetime.strptime(row[2],"%Y-%m-%d")
            expected_date=datetime.strptime(row[3],"%Y-%m-%d")
            date_arrival=datetime.strptime(row[4],"%Y-%m-%d")
            delay_duration=Shipping.delay_analysis(date_arrival,expected_date)
            delay_status=self.delay_status(delay_duration)
            shipping=Shipping(shipping_id,port,departure_date,expected_date,date_arrival,delay_duration,delay_status)
            self.shippings_data.append(shipping)
          except ValueError as e:
            self.txt.append_shipping(f"shipping_id: {shipping_id} datetime: {datetime.now()} Error: {e}")
            self.shippings_errors.append(shipping_id)
            continue        
          except Exception as e:
            self.txt.append_shipping(f"shipping_id: {shipping_id} datetime: {datetime.now()} Error: {e}")
            self.shippings_errors.append(shipping_id)
            continue
    else:
      return None
  def to_csv(self,path_destintion):
    if self.shippings_data:
      data=[]
      for row in self.shippings_data:
        data.append(row.to_dict())
      self.csv.save(data,path_destintion)
      self.logger.shipping_logger.info("Data is save in csv")
      return data
    else:
      return None

  def load_csv(self,data):
    if data:
      shippings_id=[]
      shippings_delay=[]
      shippings_port=[]
      for row in data:
        shippings_id.append(row["shipping_id"])
        shippings_delay.append(row["delay_duration"])
        port=Port(row["port"],row["delay_duration"])
        shippings_port.append(port)
      self.connect_file(shippings_id,shippings_delay,shippings_port)
    else:
      self.logger.shipping_logger.info("sory you don't have any file to read")
  def connect_file(self,shippings_id,shippings_delay,shippings_port):
    all_shipping=self.all_shipping(shippings_id)
    average_delay=self.average_delay(shippings_delay)
    worse_port=max(
      shippings_port,
      key=lambda port:port.delay
    )
    self.to_json(all_shipping,average_delay,worse_port)
    return
  def to_json(self,all_shipping,average_delay,worse_port):
    data=self.json.load()
    now=datetime.now()
    time_now=self.time_strftime(now)
    shipping_dict={}
    shipping_dict["correct_shippings"]=all_shipping
    shipping_dict["shipping_errors"]=len(self.shippings_errors)
    shipping_dict["average_delay"]=average_delay
    shipping_dict["worst_port"]=worse_port.port_name
    end=datetime.now()
    time_end=self.time_strftime(end)
    duration=self.calcul_time(end,now)
    shipping_dict["time"]={"started":time_now,"finished":time_end,"time_duration":duration}
    data.append(shipping_dict)
    self.json.save(data)
    self.logger.shipping_logger.info("Data save in json")
  def calcul_time(self,end,now):
    duration=end - now
    duration_time=str(duration)
    return duration_time
  def all_shipping(self,shippings_id):
    data=len(shippings_id)
    return data
  def average_delay(self,shippings_delay):
    data=sum(shippings_delay) / len(shippings_delay)
    return data
  def delay_status(self,delay_duration):
    if int(delay_duration) <= 0:
      return "not delay"
    if int(delay_duration) <= 1:
      return "Delay weak"
    elif int(delay_duration) <= 2:
      return "Medium delay"
    elif int(delay_duration) >= 3:
      return "delay Serious"
    else:
      return None  
  def time_strptime(self,time):
    try:
      data_time=datetime.strptime(
        time,
        "%Y-%m-%d"
      )
      return data_time
    except ValueError:
      self.logger.shipping_logger.exception("invalid time")
    except Exception as error:
      self.logger.shipping_logger.error(error)
  def time_strftime(self,time):
    try:
      time_end=time.strftime("%Y-%m-%d %H:%M:%S")
      return time_end
    except ValueError :
      self.logger.shipping_logger.exception("invalid time")
    except Exception as error:
      self.logger.shipping_logger.error(error)