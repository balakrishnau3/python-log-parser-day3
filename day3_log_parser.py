import re
# Regex pattern to match protocol+speed
pattern = r"(PCIe|USB|UFS).*?(\d+)"

#open and read file 
with open("device_logs.txt", "r") as file:
	logs = file.readlines()
#parse each line
for log_line in logs:
	match = re.search(pattern, log_line)
	if match:
		protocol = match.group(1)
		speed = match.group(2)
		print(f"The Link speed detected for {protocol} is {speed} GT/s")
	else:
		print(f"No match found in {log_line}")

