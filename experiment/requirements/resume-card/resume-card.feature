# Specification only: no step definitions or product implementation exist yet.
# Requirement revision: 1. Fixture transformations are local to each scenario.
Feature: Recover saved action context without changing commitments

  Background:
    Given a fresh copy of the synthetic resume-card fixture

  @TC-RESUME-001 @REQ-RESUME-001 @REQ-RESUME-005
  Scenario: Show current purpose and saved preparation in one view
    When the user opens the resume card for action "A1"
    Then the same view shows action "Compare backup options"
    And it shows project "Set up laptop backup"
    And it shows goal "Recover important files after device failure" at version 2
    And it shows contribution "A tested backup provides a recovery path for important files."
    And it shows next step "Open the comparison and check the restore procedure for option B."
    And it shows material "Comparison" with address "https://example.invalid/comparison"
    And reading these fields requires no navigation to another record
    And no material is opened automatically

  @TC-RESUME-002 @REQ-RESUME-002
  Scenario Outline: Select the newest action-specific note independently of input order
    Given notes are arranged in order <order>
    When the user opens the resume card for action "A1"
    Then the work note is "Compared prices; restore procedure for option B remains unchecked."
    And its date is "2026-09-08T10:00:00Z"
    Examples:
      | order     |
      | 10,20,30  |
      | 30,20,10  |
      | 20,10,30  |

  @TC-RESUME-003 @REQ-RESUME-002
  Scenario: Break equal note timestamps by numeric identifier
    Given note 21 is a copy of note 20 with text "Tie winner"
    And note 21 appears before note 20 in the input
    When the user opens the resume card for action "A1"
    Then the work note is "Tie winner"
    And its date is "2026-09-08T10:00:00Z"

  @TC-RESUME-004 @REQ-RESUME-003 @REQ-RESUME-005
  Scenario Outline: Show a specific absence without blocking the rest of the card
    Given <change>
    When the user opens the resume card for action "A1"
    Then the card identifies missing <information>
    And all remaining available sections are still readable without completing a form
    And the card contains neither invented replacement content nor a literal null value
    Examples:
      | change                                    | information  |
      | all A1 notes are removed                   | work note    |
      | A1 next_step is null                       | next step    |
      | A1 next_step text is empty                 | next step    |
      | A1 next_step text contains only whitespace | next step    |
      | A1 materials are empty                     | materials    |
      | P1 goal_contribution is null               | contribution |
      | P1 goal_contribution is empty              | contribution |
      | P1 goal_contribution is whitespace         | contribution |

  @TC-RESUME-005 @REQ-RESUME-003
  Scenario Outline: Handle missing and broken relationships
    Given <change>
    When the user opens the resume card for action "A1"
    Then the card identifies missing <information>
    And the action name and saved work note remain visible
    And unavailable names are not inferred from another record
    Examples:
      | change                     | information |
      | A1 project_id is null       | project     |
      | A1 project_id is UNKNOWN    | project     |
      | P1 goal_id is null          | goal        |
      | P1 goal_id is UNKNOWN       | goal        |

  @TC-RESUME-006 @REQ-RESUME-003
  Scenario: Reject an unknown action without showing another action's card
    When the user opens the resume card for action "UNKNOWN"
    Then the view reports that the action was not found
    And no action context is displayed

  @TC-RESUME-007 @REQ-RESUME-004
  Scenario Outline: Opening and closing are domain-state read operations
    Given <condition>
    And a deep snapshot of the entire domain state is recorded
    When the user opens the resume card for action "A1"
    And the user closes and reopens that card
    Then the entire domain state equals the snapshot
    And no work, progress, achievement or decision resolution is recorded
    Examples:
      | condition                                    |
      | the fixture is unchanged                     |
      | all A1 notes are removed                      |
      | G1 is paused and J1 is cancelled              |
      | J1 remains overdue and C1 remains open        |
      | A1 project_id is UNKNOWN                     |

  @TC-RESUME-008 @REQ-RESUME-001 @REQ-RESUME-006
  Scenario Outline: Display current context and label a historical note separately
    Given <change>
    When the user opens the resume card for action "A1"
    Then purpose fields match the current project and goal records
    And note 20 retains its text and date
    And note 20 is marked as requiring an actuality check
    And its recorded context is shown as project "P1", goal "G1", version 2
    And the view makes no claim that the current goal has been achieved
    Examples:
      | change                                    |
      | G1 current version is changed to 3         |
      | A1 is moved to P2 linked to G2 at version 2 |

  @TC-RESUME-009 @REQ-RESUME-005 @REQ-RESUME-006
  Scenario: Evaluate next-step context independently of the note
    Given A1 next_step context version is changed to 1
    When the user opens the resume card for action "A1"
    Then note 20 is not marked as having a context mismatch
    And the saved next step is visible but marked as requiring an actuality check
    And its recorded context is shown as project "P1", goal "G1", version 1
    And the saved next step is not presented as a confirmed current recommendation

  @TC-RESUME-010 @REQ-RESUME-006
  Scenario: Do not assert actuality when current context cannot be resolved
    Given A1 project_id is UNKNOWN
    When the user opens the resume card for action "A1"
    Then both the saved note and next step are marked as requiring an actuality check
    And their recorded project, goal and version remain visible

  @TC-RESUME-011 @REQ-RESUME-007
  Scenario: Access context despite a paused goal and unresolved work
    Given G1 is paused and J1 is cancelled with its missed deadline preserved
    And the inbox contains 40 unprocessed items
    And C1 remains open
    When the user selects action "A1" and requests its resume card
    Then the card opens without requiring inbox processing or case resolution
    And it shows goal status "paused"
    And G1 remains paused
    And C1 remains open and J1 remains cancelled with its original deadline
    And the card does not claim that work or goal activation has been authorized
