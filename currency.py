sumadeneg=float(input("Сума в грн:"))                                                           #Запитує суму
kursdolar=float(43.34)                                                                          #Курс долара на той момент
denegdollar=sumadeneg/kursdolar                                                                 #Перкводить ваші кошти в долл
denegdollar=round(denegdollar,2)                                                                #Округлює Ваші грошівдолларах до 2чисел після коми
print(F"Ваші гроші:{sumadeneg}\nКурс долара:{kursdolar}\nГрошей в долларах:{denegdollar}")      #Виводить ваші кошти,курс долара і переводить ваші гроші в доллари