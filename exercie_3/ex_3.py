temperatures = [12.5, 14, 17, 21, 19.5, 11]
moyenne = sum(temperatures) / len(temperatures)
min = min(temperatures)
max = max(temperatures)

for i in temperatures : 
    if i > 15 :
        print(i)

for i in temperatures :
    fahrenheit = i * 9 / 5 + 32
    print (fahrenheit)

for jour, i in enumerate(temperatures, start=1) :
    print(f"Jour {jour} = temperatures : {i}")