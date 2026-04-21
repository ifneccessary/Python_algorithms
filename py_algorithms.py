# Python compiler

import re

class Compiler(object):
    
    def compile(self, program):
        return self.pass3(self.pass2(self.pass1(program)))
        
    def tokenize(self, program):
        """Turn a program string into an array of tokens. Each token
           is either '[', ']', '(', ')', '+', '-', '*', '/', a variable
           name or a number (as a string)"""
        token_iter = (m.group(0) for m in re.finditer(r'[-+*/()[\]]|[A-Za-z]+|\d+', program))
        return [int(tok) if tok.isdigit() else tok for tok in token_iter]


    def pass1(self, program):
        """Parse tokens into an AST"""
        self.tokens = self.tokenize(program)
        self.pos = 0
        args = self.parse_args()
        ast = self.parse_expression(args)
        return ast

    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self):
        tok = self.current()
        self.pos += 1
        return tok

    def parse_args(self):
        if self.current() != '[':
            raise SyntaxError("Expected '[' at start of function")
        self.eat()  # eat '['
        args = []
        while isinstance(self.current(), str) and self.current().isalpha():
            args.append(self.eat())
        if self.current() != ']':
            raise SyntaxError("Expected ']' after argument list")
        self.eat()  # eat ']'
        return args


    def parse_expression(self, args):
        node = self.parse_term(args)
        while self.current() in ('+', '-'):
            op = self.eat()
            node = {'op': op, 'a': node, 'b': self.parse_term(args)}
        return node

    def parse_term(self, args):
        node = self.parse_factor(args)
        while self.current() in ('*', '/'):
            op = self.eat()
            node = {'op': op, 'a': node, 'b': self.parse_factor(args)}
        return node

    def parse_factor(self, args):
        tok = self.current()
        if isinstance(tok, int):
            self.eat()
            return {'op': 'imm', 'n': tok}
        elif isinstance(tok, str) and tok.isalpha():
            self.eat()
            return {'op': 'arg', 'n': args.index(tok)}
        elif tok == '(':
            self.eat()
            node = self.parse_expression(args)
            if self.current() != ')':
                raise SyntaxError("Expected ')'")
            self.eat()
            return node
        else:
            raise SyntaxError(f"Unexpected token {tok}")


    def pass2(self, ast):
        if ast['op'] in ('imm', 'arg'):
            return ast
        a = self.pass2(ast['a'])
        b = self.pass2(ast['b'])
        if a['op'] == 'imm' and b['op'] == 'imm':
            x, y = a['n'], b['n']
            if ast['op'] == '+': n = x + y
            elif ast['op'] == '-': n = x - y
            elif ast['op'] == '*': n = x * y
            elif ast['op'] == '/': n = x // y
            return {'op': 'imm', 'n': n}
        else:
            return {'op': ast['op'], 'a': a, 'b': b}


    def pass3(self, ast):
        return self.emit(ast)

    def emit(self, node):
        if node['op'] == 'imm':
            return [f"IM {node['n']}"]
        if node['op'] == 'arg':
            return [f"AR {node['n']}"]
        code = []
        code += self.emit(node['a'])
        code.append("PU")
        code += self.emit(node['b'])
        code.append("SW")
        code.append("PO")
        op_map = {'+': 'AD', '-': 'SU', '*': 'MU', '/': 'DI'}
        code.append(op_map[node['op']])
        return code
    

# format durtion
def format_duration(seconds):
    if seconds == 0:
        return "now"

    time_units = [
        ("year", 31536000),
        ("day", 86400),
        ("hour", 3600),
        ("minute", 60),
        ("second", 1)
    ]

    parts = []
    for name, value in time_units:
        count = seconds // value
        if count:
            parts.append(f"{count} {name}{'s' if count > 1 else ''}")
            seconds %= value

    if len(parts) == 1:
        return parts[0]
    else:
        return ", ".join(parts[:-1]) + " and " + parts[-1] 
    
# snail array
def circle(dbl_arr: list, res: list) -> list:
    if not dbl_arr:
        return res
    res.extend(dbl_arr.pop(0))
    for i in range(0, len(dbl_arr)-1):
        if dbl_arr[i]: 
            res.append(dbl_arr[i].pop())
    if dbl_arr:
        last_row = dbl_arr.pop()
        for z in reversed(last_row):
            res.append(z)
    for j in range(len(dbl_arr)-1, -1, -1):
        if dbl_arr[j]:  
            res.append(dbl_arr[j].pop(0))
    return res


def snail(snail_map):
        snailed = []
        while len(snail_map)>=1:
            circle(snail_map,snailed)
        return snailed


# next bigger num with same digits
def next_bigger(n):
    digits = list(str(n))
    i = len(digits) - 2
    while i >= 0 and digits[i] >= digits[i + 1]:
        i -= 1
    if i < 0:
        return -1
    j = len(digits) - 1
    while digits[j] <= digits[i]:
        j -= 1
    digits[i], digits[j] = digits[j], digits[i]
    digits[i+1:] = sorted(digits[i+1:])
    return int("".join(digits))


# most frequently used word in text
import re
def top_3_words(s:str):
   stat=dict()
   words = re.findall(r"[a-z']+",s.lower()) 
   ws = [w for w in words if any(chrct.isalpha() for chrct in w)]
   for w in ws:
      c=0
      for w2 in ws:
         if w==w2:c+=1
      if not stat.get(w):stat[f"{w}"]=c   
   srtd=sorted(stat.items(),key=lambda x:x[1],reverse=True)[:3]
   return [w for w,_ in srtd]


# sum strings as nums

def add_arrs(x:list,y:list)->list:
   diff = len(x)-len(y)
   if diff > 0: y=[0]*diff+y
   elif diff < 0: x=[0]*abs(diff)+x

   sum_arr=[]   
   remain=0
   
   for j in range(len(x)-1,-1,-1):
      local_sum=x[j]+y[j]+remain
      remain= local_sum // 10
      sum_arr.append(str(local_sum % 10))
   
   if remain>0: 
      sum_arr.append(str(remain))   
   
   return sum_arr[::-1]

def sum_strings(x:str, y:str):
  num1,num2 = [int(char) for char in x],[int(char) for char in y]
  arr_sum = add_arrs(num1,num2)
  fin =  "".join(arr_sum).lstrip("0")
  return fin if fin else "0"

# scrambles
import collections
def scramble(s1:str, s2:str)->bool:
    counter1,counter2 = collections.Counter(s1),collections.Counter(s2)
    for lett in s2:
     if counter1[lett]<counter2[lett]:return False
    return True


#range extraction
def solution(args:list)->str:
 updated=[]
 starting_index=0
 while starting_index < len(args):
    seq=[args[starting_index]]
    j=starting_index+1
    
    while j < len(args) and abs(args[j]-seq[-1])==1:
      seq.append(args[j])
      j+=1
     
    starting_index=j
    
    if len(seq)<3:
      for n in seq:
       updated.append(f"{str(n)}")
    else:
        updated.append(f"{seq[0]}-{seq[-1]}")   

 return ",".join(updated)


# permutations
from itertools import permutations as perm
def permutations(s:str):
 perms=perm(s)
 return sorted(set("".join(p) for p in perms))


# weight 4 weight

def order_weight(strng:str):
 if not strng:
  return ""
 strng=strng.lstrip().rstrip()
 nums:list=strng.split(" ")
 key_val=list()
 for n in nums:
  d_sum=0
  for digit in n:
   d_sum+=int(digit)
  key_val.append((n,d_sum))
 fin=[]
 for tpl in sorted(key_val,key=lambda k:(k[1],k[0])):
  fin.append(tpl[0])
 return " ".join(fin) 



