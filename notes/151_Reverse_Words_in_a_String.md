```
class Solution:
    def reverseWords(self, s: str) -> str:
        s_list = s.strip().split()
        s_list.reverse()
        return " ".join(s_list)
```

```
class Solution:
    def reverseWords(self, s: str) -> str:
        s = s[::-1]
        s = [word[::-1] for word in s.split()] 
        return " ".join(s)
```

```
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        left, right = 0, len(words) - 1
        while left < right:
            words[left], words[right] = words[right], words[left]
            left += 1
            right -= 1
        return " ".join(words)
```

```
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        words = words[::-1]
        return " ".join(words)
```


外层 while：负责找单词。 
内层 while：负责把整个单词复制出来。 
这是一种算法里非常经典的 扫描（Scan）→ 找到目标 → 提取/处理（Extract/Process）→ 继续扫描