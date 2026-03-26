import serial
import csv
import pandas as pd
 
ser = serial.Serial("COM5", 115200)
csvFile = "project.csv"
with open(csvFile, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["temperature", "soilMoisture","fRisk"])
    print("Collecting data from the Micro:bit ...\n")

    for i in range(25):
        myData = ser.readline().decode("utf-8", errors="ignore").strip()
        dataList = myData.split(",")
        temperature = float(dataList[0])
        soilMoisture = float(dataList[1])
        fRisk = str(dataList[2])
        print("Temperature:", temperature, "| Soil Moisture:", soilMoisture, "| Fire Risk:", fRisk)
        writer.writerow([temperature,soilMoisture,fRisk])

ser.close()


print("\ndata from the Micro:bit...\n")
 
# load csv
df = pd.read_csv(csvFile)
print(df)
# avg
averageTemp = df["temperature"].mean()
averageSoil = df["soilMoisture"].mean()

print("\nAverage Temperature:", round(averageTemp,1))
print("Average Soil Moisture:", round(averageSoil,1))
 

#This is my AR1
riskModel = round(abs((averageSoil - 500) * averageTemp) / 1000,1)
if riskModel > 15:
    riskLv= "(High Risk)"
elif riskModel >=10 and riskModel <=15:
    riskLv= "(Medium Risk)"
else:
    riskLv= "(Low Risk)"
print("Risk Value:", riskLv,riskModel )



#AR2 Scenario 1
print("Scenario 1: High soil moisture reading (dry soil) and High temperature")
tTemp=41
tsoil=995
riskModel = round(abs((tsoil - 500) * tTemp) / 1000,1)
if riskModel > 15:
    riskLv= "(High Risk)"
elif riskModel >=10 and riskModel <=15:
    riskLv= "(Medium Risk)"
else:
    riskLv= "(Low Risk)"
print("Temperature is:", tTemp, "| Soil Moisture is:", tsoil, "| Fire Risk:", riskLv,riskModel)



#AR2 Scenario 2
print("Scenario 2: Low soil moisture reading (wet soil) and High temperature")
tTemp=37
tsoil=661
riskModel = round(abs((tsoil - 500) * tTemp) / 1000,1)
if riskModel > 15:
    riskLv= "(High Risk)"
elif riskModel >=10 and riskModel <=15:
    riskLv= "(Medium Risk)"
else:
    riskLv= "(Low Risk)"
print("Temperature is:", tTemp, "| Soil Moisture is:", tsoil, "| Fire Risk:", riskLv,riskModel)

 