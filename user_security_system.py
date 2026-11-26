# CYBERGUARD ACCOUNT SECURITY SYSTEM
print("===================================")
print("             CYBERGUARD v1.0"       )
print("       PERSONAL SECURITY MONITORING SYSTEM"   )
print("===================================")

# DISPLAY SYSTEM INTRODUCTION
print()
print("Welcome to CyberGuard!")
print()
print("Your task is to examine user accounts,")
print("monitor login activities and detect")
print("possible security risks.")
print()
print("Launching security check...")

# COLLECT ACCOUNT HOLDER INFORMATION
print()
print("==== ACCOUNT INFORMATION ====")

username = input("Enter your username: ")
email = input("Enter your email address: ")
password = input("Enter your password: ")
age = int(input("Enter your age: "))
ip_address = input("Enter your IP address: ")
failed_attempts = int(input("Enter failed login attempts: "))

# CONVERT ACCOUNT STATUS INTO BOOLEAN
account_status = input("Is the account Active or Inactive? ")

if account_status == "Active":
    account_status = True
else:
    account_status = False


if account_status == False:
    print("WARNING: Account access is currently disabled.")

else:
    if failed_attempts < 5:
        print("No critical login threat detected.")

print()
print("====== ACCOUNT DETAILS ======")

print("Username:", username)
print("Email:", email)
print("Age:", age)
print("IP Address:", ip_address)
print("Failed Login Attempts:", failed_attempts)
print("Account Status:", account_status)

# EXAMINE LOGIN ACTIVITY FOR SECURITY THREAT
print()
print("========== SECURITY THREAT ANALYSIS ==========")

if failed_attempts == 0:
    print("No failed login attempts detected.")

elif failed_attempts < 5:
    print("LOW SECURITY ALERT: Some failed login attempts detected.")

else:
    print("CRITICAL WARNING: Possible brute-force attack detected!")

# EVALUATE PASSWORD STRENGTH
print()
print("========== PASSWORD STRENGTH CHECK ==========")

password_length = len(password)

if password_length < 8:
    print("Password Strength: WEAK")

elif password_length <= 11:
    print("Password Strength: MODERATE")

else:
    print("Password Strength: STRONG")


# CYBERGUARD SECURITY ANALYST report
print()
print("===================================")
print("       CYBERGUARD SECURITY REPORT")
print("===================================")

print()
print("USER INFORMATION")
print(".................")

print("Username:", username)
print("Email:", email)
print("Age:", age)
print("IP Address:", ip_address)

if account_status == True:
    print("Account Status: ACTIVE")
else:
    print("Account Status: INACTIVE")

print()
print("SECURITY ANALYSIS")
print("..................")

print("Password Assessment:", password_strength)
print("Failed Login Attempts:", failed_attempts)

# PROVIDE SECURITY RECOMMENDATIONS
print()
print("FINAL SECURITY STATUS")
print(".....................")

if failed_attempts >= 5:
    print("THREAT LEVEL: HIGH")
    print("RECOMMENDATION: Investigate login activity immediately.")

elif account_status == False:
    print("ACCOUNT STATUS: INACTIVE")
    print("RECOMMENDATION: Verify the account status with the administrator.")

else:
    print("THREAT LEVEL: LOW")
    print("RECOMMENDATION: Continue monitoring account activity.")

# END OF CYBERGUARD S ANALYST PROGRAM
print()
print("===========================")
print("    END OF SECURITY REPORT")
print("===========================")
