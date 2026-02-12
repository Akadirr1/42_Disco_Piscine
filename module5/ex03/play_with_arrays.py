#!/usr/bin/env python3

arr=[2, 8, 9, 48, 8, 22, -12, 2]
newset=set()
for i in range(len(arr)): #foru kaldır
	if arr[i]>5:
		newset.add(arr[i]+2)
print(arr)
print(newset)