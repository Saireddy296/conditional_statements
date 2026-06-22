# Task 1: Take marks of 4 subjects and print Pass or Fail

sub1 = int(input("Enter marks in Subject 1: "))
sub2 = int(input("Enter marks in Subject 2: "))
sub3 = int(input("Enter marks in Subject 3: "))
sub4 = int(input("Enter marks in Subject 4: "))

if sub1 >= 35 and sub2 >= 35 and sub3 >= 35 and sub4 >= 35:
    print("PASS")
else:
    print("FAIL")


# Task 2: Calculate bill and discount using elif

bill = float(input("\nEnter bill amount: "))

if bill <= 1000:
    discount = bill * 0.10
elif bill <= 2000:
    discount = bill * 0.20
elif bill <= 3000:
    discount = bill * 0.30
elif bill <= 4000:
    discount = bill * 0.35
elif bill <= 5000:
    discount = bill * 0.40
else:
    discount = bill * 0.45

final_bill = bill - discount

print("\nBill Amount :", bill)
print("Discount    :", discount)
print("Final Bill  :", final_bill)