s="act"
t="catt"

def Anagram(s,t):
    arr=[]
    i=len(s)
    if len(s) != len(t):
        return False
    while i < len(s):
        arr.append(s[i])
        arr.remove(t[i])
    if not arr:
        return True
    else:
        return False

print(Anagram(s,t))