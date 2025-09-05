#!/bin/python3

import math
import os
import random
import re
import sys
import sympy


#
# Complete the 'balanceEquation' function below.
#
# The function is expected to return an list.
# The function accepts STRING chemical_equation as parameter.
#
from sympy import symbols, Eq, solve, Matrix, lcm
import math
from collections import defaultdict

def parse_molecule(molecule):
    tokens = re.findall(r'([A-Z][a-z]?)(\d*)', molecule)
    # print("tokens: ", tokens)
    
    counts = defaultdict(int)
    for e, cnt in tokens: 
        counts[e] += int(cnt) if cnt else 1
    # print("counts: ", counts)
    return dict(counts)

def parse_side(input_str):
    return [parse_molecule(m.strip()) for m in input_str.split('+')]
    
def extract_elements(lhs, rhs):
    elements = set()
    for molecule in lhs + rhs: 
        elements.update(molecule.keys())
    return sorted(elements)
    
def build_matrix(lhs, rhs, elements):
    matrix = []
    for e in elements: 
        row = []
        for mol in lhs: 
            row.append(mol.get(e, 0))
        for mol in rhs: 
            row.append(-mol.get(e, 0))
        
        matrix.append(row)
    print("substracted matrix: ", matrix)
    return Matrix(matrix)

def balanceEquation(chemicalEquation):
    # Write your code here
    lhs_str, rhs_str = chemicalEquation.split('-')
    
    lhs = parse_side(lhs_str)
    rhs = parse_side(rhs_str)
    # print("lhs: ", lhs)
    # print("rhs: ", rhs)
    elements = extract_elements(lhs, rhs)
    print("elements: ", elements)
    
    matrix = build_matrix(lhs, rhs, elements)
    print(matrix)
    
    nullspace = matrix.nullspace()
    if not nullspace: 
        raise ValueError("no solutioin found")
        
    coeffs = nullspace[0]
    # print("coeff: ", coeffs)
    denominators = [term.q for term in coeffs]
    # print("denominators: ", denominators)
    lcm_denominator = math.lcm(*denominators)
    
    result = coeffs * lcm_denominator
    normalized = [abs(int(x)) for x in result]
    return normalized
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    chemical_equation = input()

    result = balanceEquation(chemical_equation)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
