除了用双指针
```
stack = []
for char in s:
    stack.append(char)
for i in range(len(s)):
    s[i] = stack.pop()
```

```
n = len(s)        
for i in range(n // 2):
    s[i], s[n - i - 1] = s[n - i - 1], s[i]
```

```
s[:] = reversed(s)
```

```
s[:] = s[::-1]
```

```
# range(start, stop, step), stop is not included
s[:] = [s[i] for i in range(len(s) - 1, -1, -1)]    
```

```
s.reverse()
```
