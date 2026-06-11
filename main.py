first_term = int(input("Enter your First Term Score: "))
second_term = int(input("Enter your Second Term Score: "))
third_term = int(input("Enter your Third Term Score: "))

total = first_term + second_term + third_term
print(f"Total score: {total}")

# Grade evaluation
if total >= 200:
    print("Excellent!")
elif total >= 150:  # This means 150-199 (since 200+ is already caught above)
    print("Pass!")
else:  # 149 and below
    print("Fail!")