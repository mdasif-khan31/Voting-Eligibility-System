#Name = Md Asif Khan
#ERP = RU-26-02527
#Section = B2
#Email = md.asif.khan@rungta.org
#P.s no. = 2
#Topic =  VotingEligibilitySystem

def check_eligibility(name, age, citizen):
    # A person is eligible if they are at least 18 and an Indian citizen.
    if age >= 18 and citizen == "y":
        print(name, "is eligible to vote.")
    else:
        # Show this message when the person cannot vote.
        print(name, "is not eligible to vote.")

        # If the person is under 18, show how many years are left.
        if age < 18:
            print("Years left to become eligible:", 18 - age)

        # If the person is not an Indian citizen, explain the reason.
        if citizen != "y":
            print("Reason: Not an Indian citizen.")


# Keep checking voters until the user chooses to stop.
while True:
    # Ask for the voter's name.
    name = input("Enter name: ")

    try:
        # Convert the age entered by the user into a whole number.
        age = int(input("Enter age: "))

        # Age must be between 0 and 120.
        if age < 0 or age > 120:
            print("Invalid age. Age must be between 0 and 120.")
            continue  # Go back to the start and ask for voter details again.

        # Ask whether the person is an Indian citizen.
        citizen = input("Indian citizen (y/n): ").lower()

        # Accept only 'y' or 'n' for citizenship.
        if citizen != "y" and citizen != "n":
            print("Invalid citizenship input. Enter y or n.")
            continue  # Ask for voter details again.

        # Call the function to check voting eligibility.
        check_eligibility(name, age, citizen)

    except ValueError:
        # This runs if the age is not a valid whole number, e.g. 'abc'.
        print("Invalid input. Enter a whole number for age.")

    # Ask whether the user wants to check another voter.
    choice = input("Check another voter? (y/n): ").lower()

    # Stop the loop unless the user enters 'y'.
    if choice != "y":
        break

# Program ends here.
