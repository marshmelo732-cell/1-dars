narsa1=input("Nima sotib olmoqchisiz: ")
narx1=int(input("Qancha turadi: "))
soni1=int(input("Nechta sotib olmoqchisiz: "))
narsa2=input("Yana nima sotib olmoqchisiz: ")
narx2=int(input("Qancha turadi: "))
soni2=int(input("Nechta sotib olmoqchisiz: "))
pul=int(input("Pulingiz qancha: "))

jami=narx1*soni1+narx2*soni2
chegirma=jami*0.1
qoldiq=pul-(jami-chegirma)
hisob=jami-chegirma
print("-------Uzum market--------")
print(f"Xarid qilingan narsalar: {narsa1},{narsa2}")
print(f"{narsa1}*{soni1} , {narsa2}*{soni2}")
print(f"Jami hisob: {jami}")
print(f"Chegirma bilan: {hisob}")
print(f"Berilgan pul: {pul}")
print(f"Qoldiq: {qoldiq}")
print("----14.12.2026----")
print("------14:34------")
print("------Xaridingiz uchun rahmat!-----")