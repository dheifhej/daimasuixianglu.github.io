"""
题目: Reverse Words in a String
来源: Leetcode 151
算法: 扫描+提取
思路：将整个字符串反转，再将每个单词反转，中间需要移除多余空格和补足空格
举个例子，源字符串为："the sky is blue "
移除多余空格 : "the sky is blue"
字符串反转："eulb si yks eht"
单词反转："blue is sky the"
时间复杂度: O(n^2)
空间复杂度: 限制在O(1)的额外空间复杂度下
"""
class Solution:
    def single_word_reverse(self, word: list, start: int, end: int) -> str:
        while start < end:
            word[start], word[end] = word[end], word[start]
            start += 1
            end -= 1
        return word


    def reverseWords(self, s: str) -> str:
        result = ""
        fast = 0
        s = list()
        s.reverse()
        # 最大的问题：空格全丢了
        # while fast < len(s):
        #     if s[fast] == " ":
        #         fast += 1
        #     while s[fast] != " " and fast < len(s):   # 执行顺序有问题
        #         result += s[fast]
        while fast < len(s):
            if s[fast] != " ":
                if result != "":
                    result += " "   # 手动补空格
                while fast < len(s) and s[fast] != " ": # 因为while所以再写一遍条件
                    result += s[fast]
            else:
                fast += 1

        slow = 0
        fast = 0
        result = list(result)
        while fast <= len(result):
            if result[fast] == " " or fast == len(result):
                self.single_word_reverse(result, slow, fast)
                slow = fast +1
                fast += 1
            fast += 1

        return "".join(result)

        
                    
