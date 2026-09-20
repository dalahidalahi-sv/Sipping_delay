class Shipping:
  def __init__(self,shipping_id,port,departure_date,expected_date,date_arrival,delay_duration,delay_status):
    self.shipping_id=shipping_id
    self.port=port
    self.departure_date=departure_date
    self.expected_date=expected_date
    self.date_arrival=date_arrival
    self.delay_duration=delay_duration
    self.delay_status=delay_status

  def to_dict(self):
    return {
      "shipping_id":self.shipping_id,
      "port":self.port,
      "departure_date":str(self.departure_date),
      "expected_date":str(self.expected_date),
      "date_arrival":str(self.date_arrival),
      "delay_duration":self.delay_duration,
      "delay_status":self.delay_status
    }
  @staticmethod
  def delay_analysis(date_arrival,expected_date):
    duration=date_arrival - expected_date
    return duration.days

class Port:
  def __init__(self,port_name,delay):
    self.port_name=port_name
    self.delay=delay