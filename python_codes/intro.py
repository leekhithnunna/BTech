num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum = num1 + num2
print(sum)
#------------------------------------------------------------------------------------
import os

restart = input("Do you wish to restart your computer? (yes/no): ")
if restart.lower() == 'yes':
    os.system("shutdown /r /t 1")  # Restart the computer instantly
else:
    print("Computer restart canceled.")
