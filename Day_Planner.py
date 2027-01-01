print(" ======= Day Planner ======")
print("I can make your whole day planner just answer me 3 questions! \n")

day = input("Enter the day (Monday-Sunday)").strip().capitalize()
weather = input("Enter today's weather").strip().lower()
homework = input("ENter today's homework").strip().lower()

print("")
print("Your plan for",day,": \n")

if day in("Saturday","Sunday"):
    print("It is the weekend enjoy it")
elif day in("Monday","Tuesday"):
    print("Read the library books")
elif day in("Wednesday","Thursday","Friday"):
    print("Play in the ground")
else:
    print("Do rest")

if weather == "sunny" and homework == "yes":
    print("After school : Head to the park - great weather and homework is done!")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip : Pack your umbrella - it may get wet outside.")

if not (homework == "yes"):
    print("Homework :  Not done yet. Finish it before going out!")

if weather == "rainy" and not(homework == "yes"):
    print("Best plan : Stay in, finish homework, then watch your favourite show.")
elif weather == "sunny" and homework == "yes" and not(day in ("Saturday", "Sunday")):
    print("Best plan : All set for a great school day - you are prepared!")
elif day in ("Saturday","Sunday") and weather == "sunny":
    print("Best plan : Perfect weekend weather - head outside and have fun !")
else:
    print("Best plan : Take it one step at a time - you have got this !")

print()
print("Plan complete ! Have a wonderful day!")