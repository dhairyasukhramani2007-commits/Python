body=float(input("Body's Weight in kgs: "))
payload=float(input("Payload's Weight in kgs: "))
total=body+payload
print("Total Weight:", total)
if total > 2:
 print("The total weight is greater than 2kgs.")
elif total==2:
  print("The total weight is 2kgs.")
else:
  print("The total weight is less than 2kgs.")