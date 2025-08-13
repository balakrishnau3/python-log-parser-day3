import csv

# Read CSV file
with open("sample.csv") as file:
	reader = csv.reader(file)
	#skip headr line
	next(reader)
	print(reader)
	#loop through each row
	for row in reader:
		if len(row) < 3:
			print("no more rows", row)
			continue
		protocol = row[0]
		speed = float(row[1])
		pass_count = int(row[2])
		print(f"Protocol: {protocol}, and speed is : {speed}Gbps, passCount is : {pass_count}")

x=10
y=5.2
z="PCIe"
w={8.0,2.0}
v=[0,1]
u=[1,2,3,4,5]

print(type(x))
print(type(y))
print(type(z))
print(type(w))
print(type(u))
print(type(v))

		
