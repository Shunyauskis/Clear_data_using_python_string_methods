medical_data = \
"""Marina Allison   ,27   ,   31.1 , 
#7010.0   ;Markus Valdez   ,   30, 
22.4,   #4050.0 ;Connie Ballard ,43 
,   25.3 , #12060.0 ;Darnell Weber   
,   35   , 20.6   , #7500.0;
Sylvie Charles   ,22, 22.1 
,#3022.0   ;   Vinay Padilla,24,   
26.9 ,#4620.0 ;Meredith Santiago, 51   , 
29.3 ,#16330.0;   Andre Mccarty, 
19,22.7 , #2900.0 ; 
Lorena Hodson ,65, 33.1 , #19370.0; 
Isaac Vu ,34, 24.8,   #7045.0"""

print(medical_data)

updated_medical_data = medical_data.replace("#", "$")
print(updated_medical_data)

num_records = 0
for i in updated_medical_data:
  if i == "$":
    num_records = num_records+1

def num_record(num_records):
  return "There are {num_records} medical records in the data".format(num_records=num_records)
print(num_record(num_records))

medical_data_split = updated_medical_data.split(';')
print(medical_data_split)

medical_records = []

for i in medical_data_split:
  i = i.split(',')
  medical_records.append(i)
print(medical_records)

medical_records_clean = []
for record in medical_records:
  record_clean = []
  for item in record:
    record_clean.append(item.strip())
  medical_records_clean.append(record_clean)

  print(medical_records_clean)

for record in medical_records_clean:
  print(record[0].upper())

names = []
ages = []
bmis = []
insurance_costs = []

for value in medical_records_clean:
  names.append(value[0])
  ages.append(value[1])
  bmis.append(value[2])
  insurance_costs.append(value[3])

print(names)
print(ages)
print(bmis)
print(insurance_costs)

total_bmi = 0.0
for i in bmis:
  total_bmi = float(total_bmi+float(i))
print(total_bmi)

average_bmi = total_bmi/len(bmis)

def resulted(average_bmi):
  return "Average BMI: {average_bmi}".format(average_bmi=average_bmi)
print(resulted(average_bmi))

total_insurance_cost = 0.0
for i in insurance_costs:
  total_insurance_cost = total_insurance_cost + float(i.replace("$",""))
average_insurance_cost = total_insurance_cost/len(insurance_costs)
print(average_insurance_cost)

for i in range(len(medical_records_clean)):
  print("{names} is {ages} years old with a BMI of {bmis} and an insurance cost of {insurance_costs}".format(names=names[i].split()[0], ages=ages[i], bmis=bmis[i], insurance_costs=insurance_costs[i]))
