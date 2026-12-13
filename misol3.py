masofa=int(input("Masofani kiriting(metrda): "))
saot=int(input("Qancha saot sarflandi: "))
daqiqa=int(input("Qancha daqiqa sarflandi: "))

orta=masofa//(saot+daqiqa/60)
ortacha=masofa//((saot*60+daqiqa)*60)
print(f"O'rtacha tezlik {orta} km/soat")
print(f"O'rtacha tezlik {ortacha} m/s")