import random
target = random.randint(1,100)
attempt = 1
while(True):
  print(f"Attempt Number : {attempt}")
  num = int(input("Enter a number between 1 to 100 : "))
  if num > target:
    print("Target is lower")
  elif num < target:
    print("Target is higher")
  else:
    print("You're the predictor)
    print(f"You found it in {attempt} attempts")
    break
    attempt+=1
