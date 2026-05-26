from donation_system import DonationSystem


def main():
    # Initialize our existing core donation logic
    system = DonationSystem()

    print("========================================")
    print("  Non-Profit Donation Management System ")
    print("========================================")
    print("Type 'exit' at any time to close the program.\n")

    while True:
        # 1. Ask for the Donor's Name
        donor_name = input("Enter donor name: ").strip()
        if donor_name.lower() == 'exit':
            break
        if not donor_name:
            print("Error: Name cannot be blank.\n")
            continue

        # 2. Ask for the Donation Amount
        amount_input = input(f"Enter donation amount for {donor_name}: $").strip()
        if amount_input.lower() == 'exit':
            break

        # 3. Process inputs and handle potential errors safely
        try:
            # Convert the text input into a decimal number
            amount = float(amount_input)

            # Pass it to our core business logic
            receipt_msg = system.process_donation(donor_name, amount)
            print(f"\n✅ {receipt_msg}")
            print(f"📈 Total Fundraiser Balance: ${system.get_total_donations():.2f}\n")

        except ValueError as e:
            # This catches non-numeric inputs (like 'abc') AND negative amounts from our core class
            print(f"\n❌ Input Error: {e}")
            print("Please try again with a valid positive number.\n")

    print("\nThank you for using the Donation Management System. Goodbye!")


if __name__ == "__main__":
    main()