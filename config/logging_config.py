import logging
from logging.handlers import RotatingFileHandler 
from pathlib import Path 

class Logger:
  path_log=Path(__file__).resolve().parent.parent
  log=path_log / "logs"
  log.mkdir(exist_ok=True)
  filename=log / "app.log"
  def __init__(self,logger_name):
    self.file=Logger.filename
    self.shipping_logger=logging.getLogger(logger_name)
    self.create_logger()
  def create_logger(self):
    self.shipping_logger.setLevel(logging.INFO)
    rotate_handler=RotatingFileHandler(
      self.file,
      maxBytes=2000,
      backupCount=3,
      encoding="utf-8"
    )

    screen_handler=logging.StreamHandler()
    formatter=logging.Formatter("%(asctime)s - %(levelname)s - %(lineno)s - %(message)s")

    rotate_handler.setFormatter(formatter)
    screen_handler.setFormatter(formatter)

    if not self.shipping_logger.handlers:
      self.shipping_logger.addHandler(rotate_handler)
      self.shipping_logger.addHandler(screen_handler)



# logger_shipping=Logger("shipping")
# logger_shipping.create_logger()
# logger_shipping.shipping_logger.info("hello operation is ssecesasfule")
# while True:
#   try:
#     number=int(input("enter you age: "))
#     break
#   except ValueError:
#     logger_shipping.shipping_logger.error("shipping_logger")