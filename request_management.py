from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class Farmer:
	farmer_id: str
	name: str
	village: str
	crop: str
	phone: str


@dataclass
class Technician:
	technician_id: str
	name: str
	specialization: str
	phone: str


@dataclass
class ServiceRequest:
	request_id: str
	farmer_id: str
	issue: str
	status: str = "Open"
	technician_id: Optional[str] = None


class FarmerServiceRequestSystem:
	def __init__(self) -> None:
		self.farmers: Dict[str, Farmer] = {}
		self.technicians: Dict[str, Technician] = {}
		self.requests: Dict[str, ServiceRequest] = {}
		self._load_sample_data()

	def _load_sample_data(self) -> None:
		sample_farmers = [
			Farmer("F101", "Ramesh Kumar", "Nandgaon", "Wheat", "9876543210"),
			Farmer("F102", "Sita Devi", "Patan", "Rice", "9876543211"),
			Farmer("F103", "Arjun Singh", "Baramati", "Cotton", "9876543212"),
		]

		sample_technicians = [
			Technician("T201", "Amit Sharma", "Irrigation", "9123456780"),
			Technician("T202", "Neha Patil", "Pest Control", "9123456781"),
			Technician("T203", "Vikram Jadhav", "Soil Testing", "9123456782"),
		]

		sample_requests = [
			ServiceRequest("R301", "F101", "Drip irrigation leak", "Assigned", "T201"),
			ServiceRequest("R302", "F102", "Leaf pest infestation", "In Progress", "T202"),
			ServiceRequest("R303", "F103", "Soil nutrient check", "Open"),
		]

		for farmer in sample_farmers:
			self.farmers[farmer.farmer_id] = farmer

		for technician in sample_technicians:
			self.technicians[technician.technician_id] = technician

		for request_item in sample_requests:
			self.requests[request_item.request_id] = request_item

	def add_farmer(self, farmer_id: str, name: str, village: str, crop: str, phone: str) -> None:
		self.farmers[farmer_id] = Farmer(farmer_id, name, village, crop, phone)
		print(f"Farmer {name} added successfully.")

	def create_service_request(self, request_id: str, farmer_id: str, issue: str) -> None:
		if farmer_id not in self.farmers:
			print("Farmer ID not found.")
			return
		self.requests[request_id] = ServiceRequest(request_id, farmer_id, issue)
		print(f"Service request {request_id} created successfully.")

	def assign_request(self, request_id: str, technician_id: str) -> None:
		request_item = self.requests.get(request_id)
		technician = self.technicians.get(technician_id)

		if not request_item:
			print("Request ID not found.")
			return
		if not technician:
			print("Technician ID not found.")
			return

		request_item.technician_id = technician_id
		request_item.status = "Assigned"
		print(f"Request {request_id} assigned to {technician.name}.")

	def view_all_requests(self) -> None:
		if not self.requests:
			print("No service requests available.")
			return

		print("\nAll Service Requests")
		print("-" * 78)
		for request_item in self.requests.values():
			farmer = self.farmers.get(request_item.farmer_id)
			technician = self.technicians.get(request_item.technician_id) if request_item.technician_id else None
			print(f"Request ID      : {request_item.request_id}")
			print(f"Farmer          : {farmer.name if farmer else 'Unknown'} ({request_item.farmer_id})")
			print(f"Issue           : {request_item.issue}")
			print(f"Status          : {request_item.status}")
			print(f"Technician      : {technician.name if technician else 'Not Assigned'}")
			print("-" * 78)

	def update_request_status(self, request_id: str, status: str) -> None:
		request_item = self.requests.get(request_id)
		if not request_item:
			print("Request ID not found.")
			return

		request_item.status = status
		print(f"Request {request_id} status updated to {status}.")

	def display_technician_details(self) -> None:
		if not self.technicians:
			print("No technician records available.")
			return

		print("\nTechnician Details")
		print("-" * 78)
		for technician in self.technicians.values():
			print(f"Technician ID   : {technician.technician_id}")
			print(f"Name            : {technician.name}")
			print(f"Specialization   : {technician.specialization}")
			print(f"Phone           : {technician.phone}")
			print("-" * 78)

	def display_farmers(self) -> None:
		if not self.farmers:
			print("No farmer records available.")
			return

		print("\nFarmer Details")
		print("-" * 78)
		for farmer in self.farmers.values():
			print(f"Farmer ID       : {farmer.farmer_id}")
			print(f"Name            : {farmer.name}")
			print(f"Village         : {farmer.village}")
			print(f"Crop            : {farmer.crop}")
			print(f"Phone           : {farmer.phone}")
			print("-" * 78)


def get_input(prompt: str) -> str:
	return input(prompt).strip()


def show_menu() -> None:
	print("\nFarmer Service Request System")
	print("1. Add Farmer Details")
	print("2. Create Service Request")
	print("3. Assign Request to Local Technician")
	print("4. View All Service Requests")
	print("5. Update Request Status")
	print("6. Display Technician Details")
	print("7. Display Farmer Details")
	print("8. Exit")


def main() -> None:
	system = FarmerServiceRequestSystem()

	while True:
		show_menu()
		choice = get_input("Enter your choice (1-8): ")

		if choice == "1":
			farmer_id = get_input("Enter Farmer ID: ")
			name = get_input("Enter Farmer Name: ")
			village = get_input("Enter Village: ")
			crop = get_input("Enter Crop: ")
			phone = get_input("Enter Phone Number: ")
			system.add_farmer(farmer_id, name, village, crop, phone)

		elif choice == "2":
			request_id = get_input("Enter Request ID: ")
			farmer_id = get_input("Enter Farmer ID: ")
			issue = get_input("Enter Service Issue: ")
			system.create_service_request(request_id, farmer_id, issue)

		elif choice == "3":
			request_id = get_input("Enter Request ID: ")
			technician_id = get_input("Enter Technician ID: ")
			system.assign_request(request_id, technician_id)

		elif choice == "4":
			system.view_all_requests()

		elif choice == "5":
			request_id = get_input("Enter Request ID: ")
			print("Status options: Open, Assigned, In Progress, Completed, Closed")
			status = get_input("Enter New Status: ")
			system.update_request_status(request_id, status)

		elif choice == "6":
			system.display_technician_details()

		elif choice == "7":
			system.display_farmers()

		elif choice == "8":
			print("Exiting Farmer Service Request System.")
			break

		else:
			print("Invalid choice. Please select a number from 1 to 8.")


if __name__ == "__main__":
	main()
