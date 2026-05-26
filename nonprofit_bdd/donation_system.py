class DonationSystem:
    def __init__(self):
        self.total_donations = 0.0
        self.donors = {}

    def process_donation(self, donor_name: str, amount: float) -> str:
        if amount <= 0:
            raise ValueError("Donation amount must be greater than zero.")

        self.total_donations += amount
        if donor_name in self.donors:
            self.donors[donor_name] += amount
        else:
            self.donors[donor_name] = amount

        return f"Thank you, {donor_name}! Your donation of ${amount:.2f} was successful."

    def get_total_donations(self) -> float:
        return self.total_donations