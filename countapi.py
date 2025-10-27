import requests
import random
import math
import json
import numpy as np

# Settings
ca_namespace = "krustini-un-nullites2"

ca_path = "https://abacus.jasoncameron.dev/{endpoint}/{namespace}/___id{key}"
ca_create = (
	"https://abacus.jasoncameron.dev/create/{namespace}/___id{key}?initializer=0"
)


# Create game
def createGame():
	# Generate id
	id = random.randint(100, 999)
	data = requests.get(ca_create.format(namespace=ca_namespace, key=id))
	print("New game created. ID: ", id)
	return (id, data.json()["admin_key"])


# Get grid
def getGrid(id):
	data = requests.get(
		ca_path.format(endpoint="get", namespace=ca_namespace, key=id)
	).json()
	return intToGrid(int(data["value"]))


# Set grid
def setGrid(id, grid, admin_key):
	header = {"Authorization": f"Bearer {admin_key}"}

	data = requests.post(
		ca_path.format(endpoint="set", namespace=ca_namespace, key=id)
		+ "?value={}".format(gridToInt(grid)),
		headers=header,
	)

	return


# increasing by 1
def increase(id):
	requests.get(ca_path.format(endpoint="hit", namespace=ca_namespace, key=id))
	return


# get value
def getVal(id):
	data = requests.get(
		ca_path.format(endpoint="get", namespace=ca_namespace, key=id)
	).json()
	return int(data["value"])

# set value
def setVal(id, val, admin_key):
	header = {"Authorization": f"Bearer {admin_key}"}

	data = requests.post(
		ca_path.format(endpoint="set", namespace=ca_namespace, key=id)
		+ "?value={}".format(val),
		headers=header,
	)
	return


# Convert grid to int
def gridToInt(input):
	output = 0
	for i in range(0, 3):
		for j in range(0, 3):
			output += input[i, j] * math.pow(3, i * 3 + j)
	return int(output)


# Convert int to grid
def intToGrid(input):
	output = np.full((3, 3), 0)
	for i in range(0, 3):
		for j in range(0, 3):
			output[i, j] = input % 3
			input /= 3
	return output
