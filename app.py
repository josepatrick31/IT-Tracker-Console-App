import json
import os

# File used to persist data
FILE_NAME = "inventory_data.json"

# Default inventory (used if no file exists yet)
inventory = [
]


def save_inventory():
    """Writes the current inventory list to a JSON file."""
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(inventory, f, indent=2)
        print(f"Inventory saved successfully to {FILE_NAME}.")
    except Exception as e:
        print(f"ERROR saving file: {e}")


def load_inventory():
    """Reads the inventory data from the file, if it exists."""
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as f:
                data = f.read().strip()
                if data:
                    global inventory
                    inventory = json.loads(data)
                    print(f"Loaded {len(inventory)} assets from {FILE_NAME}.")
        except Exception as e:
            print(f"ERROR loading file: {e}")
    else:
        # First run: no file yet
        print("No existing inventory file found. Starting with default data.")


def display_inventory():
    """Prints every asset currently in the inventory list."""
    print("\n--- Current IT Inventory ---")
    if not inventory:
        print("Inventory is currently empty.")
        return

    for asset in inventory:
        print(
            f"Tag: {asset['asset_tag']} | "
            f"Type: {asset['type']:<10} | "
            f"Location: {asset['location']:<12} | "
            f"Status: {asset['status']}"
        )
    print("---------------------------\n")


def add_asset():
    """Prompts user for details and adds a new asset to the inventory list."""
    print("\n--- Add New Asset ---")
    tag = input("Enter Asset Tag (e.g., PC-005): ").upper()
    location = input("Enter Location: ")
    asset_type = input("Enter Type (Desktop, Monitor, etc.): ")
    status = input("Enter Status (In Use, Available, Maintenance): ")

    # --- NEW LINE USING THE SAFE FUNCTION ---
    item_count = get_safe_integer("Enter Quantity/Count (must be a number): ")

    new_asset = {
        "asset_tag": tag,
        "location": location,
        "type": asset_type,
        "status": status,
        "count": item_count  # <-- Use the safe count here
    }

    inventory.append(new_asset)
    print(f"SUCCESS: {item_count} of Asset {tag} has been added.")


def search_asset():
    """Searches the inventory for an asset by its tag and prints the details."""
    print("\n--- Search Inventory ---")
    search_tag = input("Enter the Asset Tag to search for: ").upper().strip()

    for asset in inventory:
        if asset["asset_tag"] == search_tag:
            print("\n--- Asset Found ---")
            print(f"Tag: {asset['asset_tag']}")
            print(f"Location: {asset['location']}")
            print(f"Type: {asset['type']}")
            print(f"Status: {asset['status']}\n")
            return

    print(f"ERROR: Asset with tag {search_tag} not found.\n")


def update_asset():
    """Searches for an asset by tag and allows the user to update its status or location."""
    print("\n--- Update Asset Details ---")
    search_tag = input("Enter the Asset Tag to update: ").upper()

    found = False

    # 1. Loop through the inventory list to find the matching asset
    for asset in inventory:
        if asset["asset_tag"] == search_tag:
            # We found the asset!

            print(
                f"\nFound Tag: {asset['asset_tag']} | Current Status: {asset['status']} | Current Location: {asset['location']}")

            # 2. Get the new information from the user
            new_status = input(
                "Enter NEW Status (leave blank to keep current status): ")
            new_location = input(
                "Enter NEW Location (leave blank to keep current location): ")

            # 3. Use conditional statements (if/else) to apply changes only if input was provided
            if new_status:  # Checks if the user typed anything
                # .capitalize() makes the first letter upper case
                asset["status"] = new_status.capitalize()
                print(f"Status updated to: {asset['status']}")

            if new_location:
                asset["location"] = new_location
                print(f"Location updated to: {asset['location']}")

            found = True
            break  # Stop the loop since we found the one we needed

    if not found:
        print(f"ERROR: Asset with tag {search_tag} not found.")


def delete_asset():
    print("\n--- Delete Asset")
    search_tag = input("Enter the asset tag to delete: ").upper()

    found = False

    for i, asset in enumerate(inventory):
        if asset["asset_tag"] == search_tag:

            print(
                f"\n WARNING!!! Found asset tag: {asset['asset_tag']} at Location: {asset['location']}")

            confirm = input(
                "Are you sure you want to delete this asset? (yes/no): ").lower()

            if confirm == 'yes':

                inventory.pop(i)
                print(f"SUCESS!!!: Asset {search_tag} has been deleted.")
                found = True
            else:
                print("Deletion cancelled by user.")
                found = True

            break

    if not found:
        print(f"Error: Asset with tag {search_tag} not found.")


def get_safe_integer(prompt):
    """Safely asks the user for a whole number and handles errors."""
    while True:  # Loop until we get valid input
        user_input = input(prompt)
        try:
            # 1. TRY to turn the input string into an integer (int)
            number = int(user_input)
            return number  # If it works, we exit the function and return the number
        except ValueError:
            # 2. EXCEPT: If the int() conversion failed (because it's text),
            # we print an error and the loop repeats.
            print("⚠️ Error: Please enter a valid whole number only.")


def main_menu():
    """The main loop for the application."""
    while True:
        print("\n===== IT INVENTORY TRACKER =====")
        print("1. Display All Assets")
        print("2. Add New Asset")
        print("3. Search by Asset Tag")
        print("4. **Update Asset Status/Location**")
        print("5. Delete asset")
        print("6. Exit Program")

        # Optional: pressing Enter defaults to option 1
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            display_inventory()
        elif choice == '2':
            add_asset()
        elif choice == '3':
            search_asset()
        elif choice == '4':
            update_asset()
        elif choice == '5':
            delete_asset()
        elif choice == '6':
            save_inventory()
            print("Thank you for using the tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


# Entry point: define functions first, then call them
if __name__ == "__main__":
    load_inventory()
    main_menu()
