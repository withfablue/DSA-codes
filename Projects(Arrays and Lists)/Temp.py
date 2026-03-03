#Calculate the Average Temperature

numDays = input("How many day's temperature? ") ### this input becomes a string
templist = []
for i in range(int(numDays)):
    temp = int(input(f"Day {i+1}'s high temp: "))
    templist.append(temp)

Avg = round(sum(templist) / len(templist), 2) ### round function
count = 0
for temp in templist:
    if temp > Avg:
        count += 1

print(f"\nAverage = {Avg}")
print(f"{count} day(s) above average")
