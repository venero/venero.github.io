import datetime

date = datetime.date(2026, 1, 1)
today = datetime.date.today()
print("离期末考试还有"+str((date-today).days)+"天")

time = datetime.datetime(2025, 11, 27, 19, 40, 0)
now = datetime.datetime.now()
print("离课间休息还有"+str((time-now).seconds//60)+"分钟")
