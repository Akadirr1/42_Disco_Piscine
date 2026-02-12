#!/usr/bin/env python3

temp=int(input("Please tell me your age: "))
for i in range(4): #foru kaldır
	if i==0:
		print(f"You are currently {temp} years old.")
	else:
		print(f"In {i}0 years, you'll be {temp+(i*10)} years old.")