#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'NegativeValueError' class and 'validate_positive' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER value as parameter.
#

class NegativeValueError(ValueError):
    # Write your code here
    def __init__(self, message="Input value is negative"):
        super().__init__(message)

def validate_positive(value):
    # Write your code here
    if value < 0: 
        raise NegativeValueError("Input value is negative")
    # print("positive")
    return value

if __name__ == "__main__":
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    value = input()
    value = int(value)

    try: 
        result = validate_positive(value)
    except NegativeValueError as e: 
        result = str(e)
        
    if isinstance(result, str):
        fptr.write(result)
    else: 
        fptr.write(str(result))
    fptr.write('\n')
    fptr.close()