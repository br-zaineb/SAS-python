"""def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -3
print("tout va bien")"""

note=float(input("Note sur 20 : "))

def mention(note):
  if note<0 or note>20 :
    return "Note invalide"
  elif note >=16 :
    return "Très bien"
  elif note >=14:
    return "Bien"
  elif note >=12:
    return "Assez bien"
  elif note>=10 :
    return "Passable"
  else:
    return "Non admis"
print (mention(note))
