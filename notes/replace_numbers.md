分析时间复杂度和空间复杂度
> count = sum(1 for char in s if char.isdigit())
Time: O(n)
Space: O(1) (the generator doesn't store all characters)

> res = [''] * expand_len
The result array has size at most 6n.
Time: O(n)
Space: O(n)

> while
Inside each iteration:
res[new_index] = ... or res[new_index-5:new_index+1] = "number"
Time: O(n)
Space: O(1) no additional memory

> return "".join(res)
visit every element of list once.
TIme: O(n)
Space: O(n)