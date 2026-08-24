units=int(input("please enter number of units you consumed:"))
if(units<50):
    Amount=units*4.50
    surcharge=70
elif(units<100):
    Amounts=150+((units-50)*3.25)
    surcharge=55
elif(units<=200):
    Amounts=130+162.50+((units-100)*5.26)
    surcharge=60
else:
    Amount=130+162.50+526+((units-200)*8.45)
    surcharge=75
Total=Amounts+surcharge
print("\nElectricty Bill=%.28f" % Total)
