# CORD INTERPRETER

# LOADING FILE
from os import system
import sys
import ast
from time import sleep
if len(sys.argv) < 2:
	print("Please provide a .cord file.")
else:
	filename = sys.argv[1]
	if filename.endswith(".cord"):
		try:
			with open(filename, "r") as file:
				contents = file.read().strip().splitlines()
		except FileNotFoundError:
			print(f"File not found, {filename}")
	else:
		print("Please provice a .cord file.")

# MAIN

var = {}

try:
	for line in contents:
		lineparts = line.split(",")
		command = lineparts[0]
		args = lineparts[1:]
		match command:
			case "out":
				handler = []
				for value in args:
					handler.append(eval(value))
				print(' '.join(handler))
			case "wipe":
				system("clear")
			case "create":
				var[args[0]] = eval(args[1])
			case "pause":
				sleep(float(args[0]))
			case "source":
				exec(args[0])
			case "info":
				handler = []
				for value in args:
					handler.append(eval(value))
				input(' '.join(handler))
			case "EXTRA COMMAND":
				pass
			case "EXTRA COMMAND 2":
				pass
except Exception:
	print(f"Something went wrong, line {contents.index(line) + 1}")
