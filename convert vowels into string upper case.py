s="AbCEij"
res=" "
for c in s:
    if c in 'aeiou'and ord(c) in range(97,123):
        c=chr(ord(c)-32)
    if c in 'AEIOUaeiou' and ord(c) in range(65,91):
        c=chr(ord(c)+32)
    res+=c
print(res)
        
    
