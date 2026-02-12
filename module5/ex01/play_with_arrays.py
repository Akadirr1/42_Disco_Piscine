#!/usr/bin/env python3
org_arr=[2, 8, 9, 48, 8, 22, -12, 2]
mod_arr=[]
for i in range(len(org_arr)): #foru kaldır
	mod_arr.append(org_arr[i]+2)

print(f"Original array: {org_arr}")
print(f"New array: {mod_arr}")