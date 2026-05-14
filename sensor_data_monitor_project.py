import random

sensor_values = []
clean_data = []
anomalies = []
for i in range(1, 11):
    datum = random.randint(1, 100)
    print(datum)
    sensor_values.append(datum)
print(sensor_values)

for val in sensor_values:
    if (val > 80):
        print("Anlomy dedected:", val)
        anomalies.append(val)
    else:
        print("Normal Data:", val)
        clean_data.append(val)
print(clean_data)
print(anomalies)

f = open("clean_sensor_data.txt", "w")
for val in clean_data:
    f.write(str(val) + "\n")

f.close()
