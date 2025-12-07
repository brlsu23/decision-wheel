import random
import time
wheel_frames = ["|", "/", "-", "\\"]

print("Decision Wheel!")
print("Enter the options with a comma between them ")
print("ex: blue, white\n")

choices_input = input("choises:")
choices = [c.strip() for c in choices_input.split (",") if c.strip()]


if len(choices) < 2:
 print("You must enter at least two options.")
 exit()


print("\nThe wheel is turning..")
delay = 0.05
 


for i in range(30):
  frame = wheel_frames[i % 4]
  print("\r" + frame,end="", flush=True)
  time.sleep(delay)
  delay += 0.015

print("\n")

result = random.choice(choices)
print("\n* RESULT:", result.upper(), "*")
  
    