cal = str(input("Skall vi komme i gang å regne :) ja/nei ")) #variabel for å kjøre programet.
historie = []
useold = "nei"

while cal == "ja":
    if useold == "ja":
        x = historie[-1]
    else:
        x = float(input("Gi meg et tall ")) # x er tall 1 y er tall 2 o er opperasjon
    o = str(input("Ka vil du gjør +,-,*,/,**,% "))
    y = float(input("Gi meg et til tall "))
    svar = 0
       
    if o == "+":
        print(x,o,y,"=",x+y)
        svar = x+y
    elif o == "-":
        print(x,o,y,"=",x-y)
        svar = x-y
    elif o == "*":
        print(x,o,y,"=",x*y)
        svar = x*y
    elif o == "/":
        print(x,o,y,"=",x/y)
        svar = x/y
    elif o == "%":
        print(x,o,y,"=",x/y*100,"%")
        svar = x/y*100 
    elif o == "**":
        print(x,o,y,"=",x**y)
        svar = x**y
    else:
        print("nåkka er feil prøv på nytt") #om du skriver nokka feil
    historie.append(svar)
    print(historie)
    
    cal = str(input("Klar for en til :) ja/nei "))
    if cal == "ja":
        useold = str(input("Vil du bruke forige svar? ja/nei "))

print("...")
print(":(") #den er trist da du avsluter



