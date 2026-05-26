from behave import given, when, then
from donation_system import DonationSystem

@given('the donation system is initialized')
def step_impl(context):
    context.system = DonationSystem()
    context.error_message = None
    context.success_message = None

@when('a donor named "{donor_name}" contributes ${amount:f}')
def step_impl(context, donor_name, amount):
    try:
        context.success_message = context.system.process_donation(donor_name, amount)
    except ValueError as e:
        context.error_message = str(e)

@when('a donor named "{donor_name}" attempts to contribute ${amount:f}')
def step_impl(context, donor_name, amount):
    try:
        context.success_message = context.system.process_donation(donor_name, amount)
    except ValueError as e:
        context.error_message = str(e)

@then('the donation should be accepted')
def step_impl(context):
    assert context.success_message is not None
    assert context.error_message is None

@then("the system's total donations should be ${amount:f}")
def step_impl(context, amount):
    assert context.system.get_total_donations() == amount

@then('the system should reject the donation with an error')
def step_impl(context):
    assert context.error_message == "Donation amount must be greater than zero."
    assert context.success_message is None

@then("the system's total donations should remain ${amount:f}")
def step_impl(context, amount):
    assert context.system.get_total_donations() == amount