
def estimate_monthly_tax(yearly_income, tax_percentage):
    monthly_income = yearly_income / 12
    tax = monthly_income * tax_percentage / 100
    return tax


def calculate_yearly_tax(income, tax_percentage):
    yearly_tax = income * (tax_percentage / 100)
    return yearly_tax
