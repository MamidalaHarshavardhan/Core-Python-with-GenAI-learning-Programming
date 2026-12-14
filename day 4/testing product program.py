import json
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from uuid import uuid4


DATA_FILE = Path(__file__).with_name("compliance_log.json")


def load_data():
	if not DATA_FILE.exists():
		return {"vendors": [], "products": [], "tests": []}
	with DATA_FILE.open("r", encoding="utf-8") as file:
		data = json.load(file)
	for key in ("vendors", "products", "tests"):
		if not isinstance(data.get(key), list):
			raise ValueError(f"Invalid data file: {key} must be a list")
	return data


def save_data(data):
	# Replace the log only after the complete updated JSON has been written.
	temporary = DATA_FILE.with_suffix(".tmp")
	with temporary.open("w", encoding="utf-8") as file:
		json.dump(data, file, indent=2, ensure_ascii=False)
	temporary.replace(DATA_FILE)


def required_input(prompt):
	while True:
		value = input(prompt).strip()
		if value:
			return value
		print("A value is required.")


def select_item(items, label):
	if not items:
		print(f"No {label} available.")
		return None
	for number, item in enumerate(items, 1):
		print(f"{number}. {item.get('name', item['id'])}")
	while True:
		choice = input(f"Select {label} number (or press Enter to cancel): ").strip()
		if not choice:
			return None
		if choice.isdigit() and 1 <= int(choice) <= len(items):
			return items[int(choice) - 1]
		print("Invalid selection.")


def register_vendor(data):
	vendor = {
		"id": str(uuid4()),
		"name": required_input("Vendor name: "),
		"contact": required_input("Vendor contact details: "),
	}
	data["vendors"].append(vendor)
	save_data(data)
	print("Vendor registered.")


def add_product(data):
	product = {
		"id": str(uuid4()),
		"name": required_input("Product name: "),
		"description": input("Description: ").strip(),
	}
	data["products"].append(product)
	save_data(data)
	print("Product added.")


def share_product(data):
	product = select_item(data["products"], "product")
	if product is None:
		return
	vendor = select_item(data["vendors"], "vendor")
	if vendor is None:
		return
	data["tests"].append({
		"id": str(uuid4()),
		"product_id": product["id"],
		"product_name": product["name"],
		"vendor_id": vendor["id"],
		"vendor_name": vendor["name"],
		"shared_at": datetime.now(timezone.utc).isoformat(),
		"status": "pending",
		"report": None,
		"cost": None,
		"completed_at": None,
	})
	save_data(data)
	print("Product shared for compliance testing.")


def record_result(data):
	pending = [test for test in data["tests"] if test["status"] == "pending"]
	if not pending:
		print("No pending tests.")
		return
	for number, test in enumerate(pending, 1):
		print(f"{number}. {test['product_name']} - {test['vendor_name']} ({test['id']})")
	while True:
		choice = input("Select test number (or press Enter to cancel): ").strip()
		if not choice:
			return
		if choice.isdigit() and 1 <= int(choice) <= len(pending):
			test = pending[int(choice) - 1]
			break
		print("Invalid selection.")
	while True:
		status = input("Result (pass/fail): ").strip().lower()
		if status in ("pass", "fail"):
			break
		print("Enter pass or fail.")
	report = required_input("Report: ")
	while True:
		try:
			cost = Decimal(input("Cost: ").strip())
			if cost.is_finite() and cost >= 0:
				break
		except InvalidOperation:
			pass
		print("Enter a valid non-negative cost.")
	test.update({
		"status": status,
		"report": report,
		"cost": str(cost),
		"completed_at": datetime.now(timezone.utc).isoformat(),
	})
	save_data(data)
	print("Test result recorded.")


def main():
	try:
		data = load_data()
		actions = {
			"1": register_vendor,
			"2": add_product,
			"3": share_product,
			"4": record_result,
		}
		while True:
			print("\n1. Register vendor\n2. Add product\n3. Share product"
				  "\n4. Record test result\n5. View test log\n0. Exit")
			choice = input("Choice: ").strip()
			if choice == "0":
				break
			if choice in actions:
				actions[choice](data)
			elif choice == "5":
				print(json.dumps(data["tests"], indent=2, ensure_ascii=False))
			else:
				print("Invalid choice.")
	except (OSError, ValueError, json.JSONDecodeError) as error:
		print(f"Unable to process the compliance log: {error}")
	except (EOFError, KeyboardInterrupt):
		print("\nExiting.")


if __name__ == "__main__":
	main()
