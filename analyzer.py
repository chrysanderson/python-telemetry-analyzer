#---Flight Data Analyzer---

#list of speeds from data
speeds = []
altitudes = []

#------PROCESS DATA
#open file in read mode
with open('flight_data.txt', 'r') as file:
    #skip the header
    next(file)

    #loop through each line in the file
    for line in file:
        #remove extra spaces and seperate data
        data_points = line.strip().split(',')

        try:
            #convert string data back into numbers we can work with
            timestamp = float(data_points[0])
            altitude = float(data_points[1])
            speed = float(data_points[2])

            #adds converted speed string data to the list of speeds
            speeds.append(speed)

            altitudes.append(altitude)

            print(f"Timestamp:{timestamp} Altitude:{altitude} Speed:{speed}")

        except ValueError:
            print("-" * 30)
            print(f"Skipping bad data line: {data_points}")
            print("-" * 30)
            
#------CALCULATE AVERAGE SPEED
#all speeds combined for average speed calculation
total_speed = sum(speeds)
#number of different speeds
number_of_speeds = len(speeds)

#average speed of drone
average_speed = total_speed / number_of_speeds

#------CALCULATE AVERAGE ALTITUDE
total_altitude = sum(altitudes)
number_of_altitudes = len(altitudes)

average_altitude = total_altitude / number_of_altitudes
#------OUTPUT AVERAGES
print("\n---Flight Data Analysis---")
print(f"The average speed of this trip was {average_speed:.2f} m/s \nThe average altitude of this trip was {average_altitude:.2f}.")
print("-" * 30)