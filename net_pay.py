
def calculate_net_pay(base_salary, incentives, total_deductions):
    earnings = base_salary + incentives
    net_pay = earnings - total_deductions
    return net_pay


def calculate_total_compensation(base_salary, bonus, benefits):
    compensation = base_salary + bonus + benefits
    return compensation
