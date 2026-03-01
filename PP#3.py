#DECLARE time_hour AS INTEGER
#DECLARE time_morning AS BOOLEAN
#DECLARE day_weekend AS BOOLEAN
#DECLARE toll_rate AS FLOAT
import datetime
def calc_toll(time_hour,time_morning,day_weekend): #defining the function
    if day_weekend == False: #checking if day is a weekday
        if time_hour < 7:    #calculating toll rates according to the hour
            toll_rate = 6.15
        elif time_hour >= 7 and time_hour < 10:
            toll_rate = 7.95
        elif time_hour >= 10 and time_hour < 15:
            toll_rate = 6.90
        elif time_hour >= 15 and time_hour < 20:
            toll_rate = 8.95
        elif time_hour >= 20:
            toll_rate = 6.40
    elif day_weekend == True:  #checking if the day is a weekend
        if time_hour < 7:      #calculating toll rates according to the hour
            toll_rate = 6.05
        elif time_hour >= 7 and time_hour < 20:
            toll_rate = 7.15
        elif time_hour >= 20:
            toll_rate = 6.10
    return f"{toll_rate:.2f}"  #returning the toll rate with 2 decimal places

date = input('Enter the date in format: d/m/y or m/d/y')  #asking user for input of date
time = input('Enter time in format: hour:minute am or pm')  #asking user for input of time

#checking if the date format is d/m/y or m/d/y
spl = date.split("/")
if int(spl[1]) > 12: #checking if the month is greater than 12
    day = datetime.datetime.strptime(date, '%m/%d/%Y')
else:
    day = datetime.datetime.strptime(date, '%d/%m/%Y')
weekday = day.strftime('%A') #obtaining the day

#checking if the day is a weekday or weekend
weekdays = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
weekends = ["Saturday","Sunday"]
if weekday in weekdays:
    day_weekend = False
elif weekday in weekends:
    day_weekend = True
else:
    print('Error, Incorrect Date.')
    exit()

#checking if the time is am or pm (morning or night)
morning = time.split()
if morning[1] == "am":
    time_morning = True
    hour = int(time[0]) #obtaining the hour from time inputted
elif morning[1] == "pm":
    time_morning = False
    hour = int(time[0]) + 12 #obtaining the hour from time inputted and converting it into 24-hour format by adding 12 hours
else:
    print('Error, Incorrect Time.')
    exit()

toll = calc_toll(hour, time_morning, day_weekend) #calling the function with the appropriate parameters
print(toll) #outputting the toll rate