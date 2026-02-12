#!/usr/bin/env python3

import sys
argss=sys.argv
if len(argss)!=2:
	print("none")
	sys.exit()
string=input("What was the parameter? ")
if argss[1]==string:
	
	print("Good job!")
else:
	print("Nope, sorry...")