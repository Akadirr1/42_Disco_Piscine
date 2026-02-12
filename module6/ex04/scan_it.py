#!/usr/bin/env python3

import sys
import re
if len(sys.argv)!=3:
	print("none")
else:
	num=len(re.findall(sys.argv[1],sys.argv[2]))
	if num==0:
		print("none")
	else:
		print(num)