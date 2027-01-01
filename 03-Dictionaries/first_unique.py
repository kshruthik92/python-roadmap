word = "aabb"
occur = {}
for ch in word:
    occur[ch]=occur.get(ch,0)+1

for key in occur.keys():
    if occur[key]==1:
        print (key)
        break
else:
    print ("no unique number")

