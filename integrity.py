import os
import hashlib
import json
from pathlib import Path
import argparse

def calculate_hash(file_path):
	sha256 = hashlib.sha256()

	with open(file_path, "rb") as file:

		for chunk in iter(lambda: file.read(4096), b""):
			sha256.update(chunk)

	return sha256.hexdigest()

def create_baseline(directory):

	baseline = {}

	directory = Path(directory)

	for file_path in directory.rglob("*"):

		if file_path.is_file():

			file_hash = calculate_hash(file_path)
			baseline[str(file_path)] = file_hash

	with open("baseline.json", "w") as file:
		json.dump(baseline, file, indent=4)

	print("Baseline Created successfully")

def verify_integrity(directory):

	with open("baseline.json", "r") as file:

		baseline = json.load(file)

	directory = Path(directory)

	current_files = set()

	for file_path in directory.rglob("*"):
		if file_path.is_file():
			current_files.add(str(file_path))
			current_hash = calculate_hash(file_path)

			if str(file_path) in baseline:

				if current_hash == baseline[str(file_path)]:

					print("UNCHANGED:", file_path)

				else:
					print("MODIFIED:", file_path)

			else:
				print("NEW FILE:", file_path)

	for old_file in baseline:

		if old_file not in current_files:

			print("DELETED:", old_file)

parser = argparse.ArgumentParser()

parser.add_argument(
	"action",
	choices=["create", "verify"]
	)

parser.add_argument(
	"directory"
)

args = parser.parse_args()

if args.action == "create":
	create_baseline(args.directory)

elif args.action == "verify":

	verify_integrity(args.directory)


