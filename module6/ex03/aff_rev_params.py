#!/usr/bin/env python3

import sys
argss=sys.argv
if len(argss)<=2:
	print("none")
else:
	for i in range(len(argss)-1): #for yasakmış düzelt
		print(argss[-1-i])