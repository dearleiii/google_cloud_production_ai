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
        # print("negative")
        # return 
        raise NegativeValueError("Input value is negative")
    print("positive")
    return value

if __name__ == "__main__":
    try: 
        result = validate_positive(1)
        print(f"validated value: {result}")
    except NegativeValueError as e: 
        print(f"error: {e}")
