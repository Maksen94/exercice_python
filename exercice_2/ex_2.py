
temperature = input("Quelle degré fait-il ?")
if temperature < 0 :
  print("gel")
elif temperature < 15 :
  print("froid")
elif temperature < 25 :
  print("doux")
else :
  print("chaud")


année = 1900
if année % 4 == 0 and année % 100 != 0 :
  print("bissextile")
elif année % 400 == 0 :
  print("bissextile")
else :
   print("non bissextile")


