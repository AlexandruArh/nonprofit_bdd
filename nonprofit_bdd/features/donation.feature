Feature: Non-Profit Donation Management
  As a non-profit administrator
  I want to process donations accurately
  So that we can fund our community services transparently

  Scenario: Successful donation processing (Normal Case)
    Given the donation system is initialized
    When a donor named "Alice" contributes $50.00
    Then the donation should be accepted
    And the system's total donations should be $50.00

  Scenario: Rejecting an invalid donation amount (Edge Case)
    Given the donation system is initialized
    When a donor named "Bob" attempts to contribute -$10.00
    Then the system should reject the donation with an error
    And the system's total donations should remain $0.00