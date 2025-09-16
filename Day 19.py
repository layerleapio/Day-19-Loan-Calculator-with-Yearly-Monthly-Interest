print("Loan Calculator")
print()
loanLengthYears = int(input("Enter the length of the loan in years: "))
print()
loanAmount = int(input("Enter the loan amount: "))
print()
loanAPY = float(input("Enter the annual percentage yield: "))
print()
months = loanLengthYears * 12
monthlyRate = (loanAPY / 100) / 12
yearlyRate = (loanAPY / 100)

startAmount = loanAmount

for year in range(1, loanLengthYears + 1):
  loanAmount *= (1 + yearlyRate)
  print()
  print(f"Year {year}: ${loanAmount:.2f}")
  print()
  
print()
monthlyLoan = input("Would you like to calculate monthly interest? (yes/no): ")
if monthlyLoan == "yes":
  print()
  loanAmount = startAmount
  for month in range(1, months + 1):
    loanAmount *= (1 + monthlyRate)
    print(f"Month {month}: ${loanAmount:.2f}")
    print()
    
    
else:
  print()
  print("Thank you for using the Loan Calculator!")
  exit()