r''' 1.	Single Number: Given a non-empty array of integers nums, every element appears twice except for one. Find that single one. You must implement a solution with a linear runtime complexity and use only constant extra space. 
 
Constraints: 
•	1 <= nums.length <= 3 * 104 
•	-3 * 104 <= nums[i] <= 3 * 104 
•	Each element in the array appears twice except for one element which appears only once. 
  
Example 1: 
Input: nums = [2,2,1] 
Output: 1 
 
Example 2: 
Input: nums = [4,1,2,1,2] 
Output: 4 
 
Example 3: 
Input: nums = [1] 
Output: 1 
'''
def singleNumber(nums):
     result = 0
     for num in nums:
         result ^= num
     return result

nums = [4,4, -1,1, 2, 1, 2]
print(singleNumber(nums))

r''' 2.	Find Palindromes in a Given Range 
•	You are given two integers m and n representing a range. 
•	Your task is to find and return all numbers within the range [m, n] that are palindromes. 
•	A number is a palindrome if it reads the same forward and backward. 
Constraints: 
•	0 ≤ m ≤ n ≤ 10⁶ 
 
Example 1: 
Input: m = 10, n = 50 
Output: [11, 22, 33, 44] Explanation: 
These numbers remain the same when reversed. 
 
Example 2: 
Input: m = 100, n = 150 Output: [101, 111, 121, 131, 141] Explanation: 
Each number reads the same from both directions. 
 
Example 3: 
Input: m = 1, n = 9 Output: [1,2,3,4,5,6,7,8,9] Explanation: 
All single-digit numbers are palindromes. 
''' 

def findPalindromes(m, n):
 result = []
 for i in range(m, n + 1):
         num = i
         rev = 0

         while num > 0:
             digit = num % 10
             rev = rev * 10 + digit
             num //= 10

         if i == rev:
             result.append(i)
             return result


 m = 10
 n = 50

 print(findPalindromes(m, n))


''' 3. Regular Expression Matching 
Given an input string s and a pattern p, implement regular expression matching with support for '.' and '*' where: 
•	'.' Matches any single character. 
•	'*' Matches zero or more of the preceding elements. 
Return a boolean indicating whether the matching covers the entire input string (not partial). 
 
Constraints: 
•	1 <= s.length <= 20 
•	1 <= p.length <= 20 
•	s contains only lowercase English letters. 
•	p contains only lowercase English letters, '.', and '*'. 
•	It is guaranteed for each appearance of the character '*', there will be a previous valid character to match. 
  
Example 1: 
Input: s = "abcd" 
p = ".*" Output: true 
Explanation: 
'.' matches any character, '' allows repetition. So "." can match any string, including "abcd". 
 
Example 2: 
Input: 
s = "mississippi" p = "misisp*." Output: false Explanation: 
The pattern fails to fully match the string due to incorrect placement of '*'. 
 
Example 3: 
Input: s = "aa" p = "a" Output: false 
Explanation:  
"a" does not match the entire string "aa". 
'''

def isMatch(s, p):

     def check(i, j):

         if j == len(p):
             return i == len(s)

         match = i < len(s) and (s[i] == p[j] or p[j] == '.')

         if j + 1 < len(p) and p[j + 1] == '*':
             return check(i, j + 2) or (match and check(i + 1, j))

         return match and check(i + 1, j + 1)

     return check(0, 0)


print(isMatch("abcd", ".*"))
print(isMatch("mississippi", "misisp*."))
print(isMatch("aa", "a"))

r''' 4. Decode Ways with Pattern Generation 
You have intercepted a secret message encoded as a string s containing only digits. 
The message is decoded using the mapping: 
	• 	"1" → 'A', "2" → 'B', …, "26" → 'Z'  
A message can be decoded in multiple ways because: 
•	A single digit can map to a letter  
•	Two digits together can also form a valid letter (if between 10 and 26)  Your Task: 
1.	Compute the total number of ways to decode the string  
2.	Also print all possible decoded strings (patterns)  A decoding is valid only if: 
•	No segment starts with '0'  
•	Valid numbers are from 1 to 26 only  
Constraints: 
•	1 ≤ s.length ≤ 100 
•	s contains only digits 
•	Output fits in 32-bit integer 
 
Input: s = "12" Output: 
Total Ways: 2 Decoded Strings: 
 	AB 
 	L 
Explanation: 
Possible groupings: 
•	"1" + "2" → A B → AB  
•	"12" → L → L  
Total = 2 
 
Example 2: Input: s = "226" Output: 
Total Ways: 3 Decoded Strings: 
 	BBF 
 	BZ 
 	VF 
Explanation: 
•	"2" + "2" + "6" → B B F → BBF  
•	"2" + "26" → B Z → BZ  
•	"22" + "6" → V F → VF  
Total = 3 
 
Example 3: Input: s = "11106" Output: 
Total Ways: 2 
Decoded Strings: 
 	AAJF 
 	KJF 
Explanation: 
Valid decodings: 
•	(1,1,10,6) → A A J F → AAJF  
•	(11,10,6) → K J F → KJF  Invalid: 
•	(1,11,06) →   "06" not valid  
 
Example 4 (Invalid Case): 
Input: s = "06" Output: 
Total Ways: 0 Decoded Strings: 
None 
Explanation: 
•	"06" is invalid because leading zero is not allowed 
''' 

def decode(s):
    result = []

    def backtrack(i, current):

        if i == len(s):
            result.append(current)
            return

        if s[i] == '0':
            return

        num = int(s[i])
        backtrack(i + 1, current + chr(64 + num))

      
        if i + 1 < len(s):
            num = int(s[i:i+2])

            if 10 <= num <= 26:
                backtrack(i + 2, current + chr(64 + num))

    backtrack(0, "")

    print("Total Ways:", len(result))
    print("Decoded Strings:")

    if result:
        for word in result:
            print(word)
    else:
        print("None")


decode("226")

''' 5.	Balanced Binary Tree 
Given a binary tree, determine if it is height-balanced. 
 Constraints: 
•	The number of nodes in the tree is in the range [0, 5000]. 
•	-104 <= Node.val <= 104 
 
Example 1: 
  
Input: root = [3, 9, 20, null, null, 15, 7] 
Output: true 
 
Example 2: 
  
Input: root = [1, 2, 2, 3, 3, null, null, 4, 4] 
Output: false 
 
Example 3: 
Input: root = [4] 
Output: true 
#  '''
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def isBalanced(root):

    def height(node):
        if node is None:
            return 0

        left = height(node.left)
        right = height(node.right)

        if abs(left - right) > 1:
            return -1

        if left == -1 or right == -1:
            return -1

        return 1 + max(left, right)

    return height(root) != -1


# Example 1
root = Node(3)
root.left = Node(9)
root.right = Node(20)
root.right.left = Node(15)
root.right.right = Node(7)

print(isBalanced(root))

''' 6.Reverse Integer: Given a signed 32-bit integer x, return x 	. If 
reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0. Assume the environment does not allow you to store 64-bit integers (signed or unsigned). Constraints: 
•	-231 <= x <= 231 - 1 
 
Example 1: 
Input: x = 123 
Output: 321 
 
Example 2: 
Input: x = -123 
Output: -321 
 
Example 3: 
Input: x = 120 
Output: 21 
''' 
def reverseInteger(x):
    sign = -1 if x < 0 else 1
    num = abs(x)
    rev = 0

    limit = 2147483648 if x < 0 else 2147483647

    while num > 0:
        digit = num % 10

        if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
            return 0

        rev = rev * 10 + digit
        num //= 10

    return rev * sign


# Example
x = 123
print("Input:", x)
print("Output:", reverseInteger(x))

'''
7.	Minimize Maximum Consecutive Zeros with Construction You are given two integers: 
•	L 	 length of a binary string  
•	K 	 number of ones (1s) in the string  
The remaining positions (L − K) are filled with zeros (0s). 
Your tasks are: 
1.	Generate all possible binary strings of length L containing exactly K ones.  
2.	For each string, determine the length of the longest contiguous block of zeros.  
3.	Identify the optimal arrangement(s) such that this maximum zero block is minimized.  
Output Requirements: 
•	Print all possible valid binary strings  
•	For each string, print its maximum consecutive zero length  
•	Print the optimal string(s) that achieve the minimum possible longest zero block  
•	Finally, print that minimum length  
 
Constraints: 
•	1 ≤ L ≤ 15 	 
•	0 ≤ K ≤ L 
Input Format: 
A single line containing two integers: 
L K 
Output Format: 
•	List all possible binary strings  • 	For each string:  string 	 max zero block  
•	Then print:  Optimal string(s) 
 Minimum longest zero block  
 
Example 1: 
Input: 4 2 Output: 
Possible Strings: 
1100 → max zeros = 2 
1010 → max zeros = 1 
1001 → max zeros = 2 
0110 → max zeros = 1 
0101 → max zeros = 1 
0011 → max zeros = 2 
Optimal Arrangement(s): 1010, 0110, 0101 Minimum Longest Zero Block: 1 Explanation: 
Strings where zeros are evenly distributed have the smallest maximum zero block. 
 
Example 2: 
Input: 5 0 Output: 
Possible Strings: 
00000 → max zeros = 5 
Optimal Arrangement(s): 00000 Minimum Longest Zero Block: 5 Explanation: 
All positions are zeros, so the longest block is the full length. 
 
Example 3: 
Input: 5 5 
Output: 
Possible Strings: 
11111 → max zeros = 0 
Optimal Arrangement(s): 11111 Minimum Longest Zero Block: 0 Explanation: 
No zeros present. 
'''
def maxZeros(s):
    count = 0
    maximum = 0

    for ch in s:
        if ch == '0':
            count += 1
            maximum = max(maximum, count)
        else:
            count = 0

    return maximum


def generateStrings(L, K):
    result = []

    def generate(s, ones):
        if len(s) == L:
            if ones == K:
                result.append(s)
            return

        if ones < K:
            generate(s + '1', ones + 1)

        if len(s) - ones < L - K:
            generate(s + '0', ones)

    generate("", 0)
    return result


L = 4
K = 2

strings = generateStrings(L, K)

minimum = L
optimal = []

print("Possible Strings:")

for s in strings:
    zeros = maxZeros(s)
    print(s, "-> max zeros =", zeros)

    if zeros < minimum:
        minimum = zeros
        optimal = [s]
    elif zeros == minimum:
        optimal.append(s)

print("Optimal Arrangement(s):", ", ".join(optimal))
print("Minimum Longest Zero Block:", minimum)

''' 
8. Merge Triplets to Form Target Triplet 
A triplet is an array of three integers. You are given a 2D integer array triplets, where triplets[i] = [ai, bi, ci] describes the ith triplet. You are also given an integer array target = [x, y, z] that describes the triplet you want to obtain. 
To obtain target, you may apply the following operation on triplets any number of times (possibly zero): 
•	Choose two indices (0-indexed) i and j (i != j) and update triplets[j] to become [max(ai, aj), max(bi, bj), max(ci, cj)]. 
•	For example, if triplets[i] = [2, 5, 3] and triplets[j] = [1, 7, 5], triplets[j] will be updated to [max(2, 1), max(5, 7), max(3, 5)] = [2, 7, 5]. 
Return true  target  [x, y, z]    triplets  false 	. 
 Constraints: 
•	1 <= triplets.length <= 105 
•	triplets[i].length == target.length == 3 
•	1 <= ai, bi, ci, x, y, z <= 1000 
 
Example 1: 
Input: triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5] 
Output: true 
The merging triplet to reach the target = [[2,5,3],[1,8,4]] 
Target = [2,7,5] 
Explanation: Perform the following operations: 
- Choose the first and last triplets [[2,5,3],[1,8,4],[1,7,5]].  
Update the last triplet to be [max(2,1), max(5,7), max(3,5)] = [2,7,5].  
triplets = [[2,5,3],[1,8,4],[2,7,5]] 
The target triplet [2,7,5] is now an element of triplets. 
 
Example 2: 
Input: triplets = [[3,4,5],[4,5,6]], target = [3,2,5] 
Output: false 
The merging triplet to reach the target = [[3,4,5],[4,5,6]] 
Target = none 
Explanation: It is impossible to have [3,2,5] as an element because there is no 2 in any of the triplets. 
 
Example 3: 
Input: triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5] 
Output: true 
The merging triplet to reach the target = [[2,5,5],[5,2,3]] 
Target = [5,5,5] 
Explanation: Perform the following operations: 
-	Choose the first and third triplets [[2,5,3],[2,3,4],[1,2,5],[5,2,3]].  Update the third triplet to be [max(2,1), max(5,2), max(3,5)] = [2,5,5].  
triplets = [[2,5,3],[2,3,4],[2,5,5],[5,2,3]]. 
-	Choose the third and fourth triplets [[2,5,3],[2,3,4],[2,5,5],[5,2,3]].  Update the fourth triplet to be [max(2,5), max(5,2), max(5,3)] = [5,5,5].  
triplets = [[2,5,3],[2,3,4],[2,5,5],[5,5,5]]. 
The target triplet [5,5,5] is now an element of triplets. 
 '''
def mergeTriplets(triplets, target):
    found = [False, False, False]

    for t in triplets:

        if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
            continue

        for i in range(3):
            if t[i] == target[i]:
                found[i] = True

    return all(found)


# Example
triplets = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]
target = [2, 7, 5]

print("Triplets:", triplets)
print("Target:", target)
print("Output:", mergeTriplets(triplets, target))

'''
9. Palindromic Substrings with Pattern Listing 
You are given a string s consisting of lowercase English letters. 
A palindrome is a string that reads the same forward and backward. 
A substring is a contiguous sequence of characters within the string. 
Your Task: 
1.	Count the total number of palindromic substrings in the string  
2.	Also print all palindromic substrings (patterns)  
Duplicate substrings at different positions should be counted separately Constraints: 
•	1 ≤ s.length ≤ 1000 
•	s consists only of lowercase English letters 
 
Example 1: Input: s = "ababa" Output: 
Total Count: 9 
Palindromic Substrings: 
a b a b 
a aba bab aba ababa 
Explanation: 
Let’s identify all palindromic substrings: 
Step 1: Single character palindromes (always valid) 
	 	"a", "b", "a", "b", "a" → 5 substrings  
Step 2: Length 3 palindromes 
 	"aba" (from index 0–2)   	"bab" (from index 1–3)  
 	"aba" (from index 2–4)  → 3 substrings 
Step 3: Length 5 palindrome 
 	"ababa"  → 1 substring 
Total = 5 + 3 + 1 = 9 
 
Example 2: Input: s = "racecar" Output: 
Total Count: 10 Palindromic Substrings: 
r a c e c a r cec aceca racecar 
Explanation: 
	 	Single characters → 7  
	 	"cec" → 1  
	 	"aceca" → 1  
	 	"racecar" → 1  
Total = 10 
 
Example 3: Input: s = "level" Output: 
Total Count: 7 Palindromic Substrings: 
l e v e 
l 
eve level 
Explanation: 
	 	Single characters → 5  
	 	"eve" → 1  
	 	"level" → 1  
Total = 7 
'''
def findPalindromes(s):
    result = []

    for length in range(1, len(s) + 1):

        for i in range(len(s) - length + 1):

            sub = s[i:i + length]

            if sub == sub[::-1]:
                result.append(sub)

    return result


# Example
s = "ababa"

palindromes = findPalindromes(s)

print("Input:", s)
print("Total Count:", len(palindromes))
print("Palindromic Substrings:")

for p in palindromes:
    print(p)

'''
10. Kth Smallest Element in a BST 
Given the root of a binary search tree, and an integer k, return 	 kth 
. 
Constraints: 
	 	The number of nodes in the tree is n. 
	 	1 <= k <= n <= 104 
	 	0 <= Node.val <= 104 
 
Example 1: 
Tree Structure 
          8 
        /   \ 
3	10 
      / \        \ 
    1   6      14 
        / \      / 
4	7   13 
Input: root = [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13], k = 5 
Output: 5th smallest element = 7 
 
Example 2: 
        5 
       / \ 
     3   6 
    / \ 
  2   4 
  / 
1 
Input: root = [5,3,6,2,4,null,null,1], k = 3 
Output: 3 

 ''' 

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def kthSmallest(root, k):
    values = []

    def inorder(node):
        if node is None:
            return

        inorder(node.left)
        values.append(node.val)
        inorder(node.right)

    inorder(root)

    return values[k - 1]


# Example
root = Node(8)

root.left = Node(3)
root.right = Node(10)

root.left.left = Node(1)
root.left.right = Node(6)

root.left.right.left = Node(4)
root.left.right.right = Node(7)

root.right.right = Node(14)
root.right.right.left = Node(13)

k = 5

print("K:", k)
print("Output:", kthSmallest(root, k))

''' 11. Missing Number: Given an array nums containing n distinct numbers in the range [0, n], 
return 	 
 Constraints:  	n == nums.length  	1 <= n <= 104 
	 	0 <= nums[i] <= n 
	 	All the numbers of nums are unique. 
 
Example 1: 
Input: nums = [3,0,1] Output: 2 Explanation: n = 3 since there are 3 numbers, so all numbers are in the range [0,3]. 2 is the missing number in the range since it does not appear in nums. 
 
Example 2: 
Input: nums = [0,1] Output: 2 
Explanation: 
 
n = 2 since there are 2 numbers, so all numbers are in the range [0,2]. 2 is the missing number in the range since it does not appear in nums. 
 
Example 3: 
Input: nums = [9,6,4,2,3,5,7,0,1] 
Output: 8 Explanation: n = 9 since there are 9 numbers, so all numbers are in the range [0,9]. 8 is the missing number in the range since it does not appear in nums. 
'''  

def missingNumber(nums):
    n = len(nums)
    total = n * (n + 1) // 2
    return total - sum(nums)


nums = [3, 0, 1]

print("Input:", nums)
print("Output:", missingNumber(nums))



'''12.	Coin Change: You are given an integer array coin representing coins of different denominations and an integer amount representing a total amount of money. 
Return 	. If that amount of money cannot be made up by any combination of the coins, return -1. 
You may assume that you have an infinite number of each kind of coin. 
 Constraints: 
	 	1 <= coins.length <= 12 
	 	1 <= coins[i] <= 231 - 1 
0	<= amount <= 104 
 
Example 1: 
Input: coins = [1,2,5], amount = 11 
Output: 3 
Explanation: 11 = 5 + 5 + 1 
 
Example 2: 
Input: coins = [2], amount = 3 
Output: -1 
 
Example 3: 
Input: coins = [1], amount = 0 
Output: 0 
'''  

def coinChange(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == amount + 1:
        return -1

    return dp[amount]


coins = [1, 2, 5]
amount = 11

print("Coins:", coins)
print("Amount:", amount)
print("Output:", coinChange(coins, amount))


'''13.	There are n cities connected by some number of flights. You are given an 
array flight where flights[i] = [fromi, toi, pricei] indicates that there is a flight from city fromi to city toi with cost pricei. 
You are also given three integers src, dst, and k, return 	 	 src 	 dst  k 	 If there is no such route, return -1. 
 Constraints: 
	 	2 <= n <= 100 
0	<= flights.length <= (n * (n - 1) / 2)  	flights[i].length == 3  	0 <= fromi, toi < n  	fromi != toi 
1	<= pricei <= 104 
	 	There will not be any multiple flights between two cities. 
 	0 <= src, dst, k < n  	src != dst 
 
Example 1: 
  
Input:  
n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1 
Output: 700 
Explanation: 
The graph is shown above. 
The optimal path with at most 1 stop from city 0 to 3 is marked in red and has cost 100 + 600 = 700. 
Note that the path through cities [0,1,2,3] is cheaper but is invalid because it uses 2 stops. 
 
Example 2: 
  
Input:  
n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1 
Output: 200 
Explanation: 
The graph is shown above. 
The optimal path with at most 1 stop from city 0 to 2 is marked in red and has cost 100 + 100 = 200. 
 
Example 3: 
  
Input:  
n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0 
Output: 500 
Explanation: 
The graph is shown above. 
The optimal path with no stops from city 0 to 2 is marked in red and has cost 500. 
'''
def cheapestFlight(n, flights, src, dst, k):
    cost = [float('inf')] * n
    cost[src] = 0

    for i in range(k + 1):
        temp = cost.copy()

        for u, v, price in flights:
            if cost[u] != float('inf'):
                temp[v] = min(temp[v], cost[u] + price)

        cost = temp

    if cost[dst] == float('inf'):
        return -1

    return cost[dst]


n = 4
flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100],
           [1, 3, 600], [2, 3, 200]]

src = 0
dst = 3
k = 1

print("Source:", src)
print("Destination:", dst)
print("Maximum Stops:", k)
print("Output:", cheapestFlight(n, flights, src, dst, k))


'''14. Merge k Sorted Lists 
You are given an array of k linked-lists lists, each linked-list is sorted in ascending order. 
 
Constraints: 
k == lists.length 
	 	0 <= k <= 104 
 	0 <= lists[i].length <= 500  	-104 <= lists[i][j] <= 104  	lists[i] is sorted in ascending order. 
	 	The sum of lists[i].length will not exceed 104. 
  
Example 1: 
Input: lists = [[1,4,5],[1,3,4],[2,6]] 
Output: [1,1,2,3,4,4,5,6] 
Explanation: The linked-lists are: 
[ 1->4->5, 
  1->3->4, 
  2->6 ] merging them into one sorted linked list: 
1->1->2->3->4->4->5->6 
 
Example 2: 
Input: lists = [[4,5],[1,6]] 
Output: [1,4,5,6] 
''' 
import heapq

def mergeKLists(lists):
    result = []

    for lst in lists:
        result.extend(lst)

    heapq.heapify(result)

    merged = []

    while result:
        merged.append(heapq.heappop(result))

    return merged


lists = [[1, 4, 5], [1, 3, 4], [2, 6]]

print("Input:", lists)
print("Output:", mergeKLists(lists))


'''15. Reverse Bits: Reverse bits of a given 32 bits signed integer. 
Constraints:  	0 <= n <= 231 - 2  	n is even. 
 
Example 1: 
Input: n = 43261596 
Output: 964176192 
Explanation: 
Integer 	Binary 
43261596 	00000010100101000001111010011100
964176192	 00111001011110000010100101000000
 
Example 2: 
Input: n = 2147483644 Output: 1073741822 Explanation: 
Integer 	Binary 
2147483644	 01111111111111111111111111111100
1073741822	 00111111111111111111111111111110'''


def reverseBits(n):
    result = 0

    for i in range(32):
        result = result * 2 + n % 2
        n = n // 2

    return result


n = 43261596

print("Input:", n)
print("Output:", reverseBits(n))

''' 
16. Separate Letters and Numbers from a String 
You are given a string consisting of lowercase alphabets and digits. 
Your task is to: 
1.	Extract all letters from the string (in the same order of appearance)  
2.	Extract all digits from the string (in the same order of appearance)  Return the result as a list containing: 
	 	First: concatenated letters string  
Second: concatenated digits string  
Constraints: 
•	1 ≤ length of string ≤ 10⁵ 
•	String contains only lowercase English letters and digits (0–9) Input Format: 
•	A single string s Output Format: 
•	Return a list of two strings: 
•	[letters, digits] 
 
Example 1: 
Input: 
s = "a1b2c3d4" Output: ["abcd", "1234"] Explanation: 
Letters extracted: a, b, c, d → "abcd" 
Digits extracted: 1, 2, 3, 4 → "1234" 
 
Example 2: 
Input: 
s = "x9y8z7" Output: 
["xyz", "987"] Explanation: 
Letters → x, y, z → "xyz" 
Digits → 9, 8, 7 → "987" 
 
Example 3: 
Input: 
s = "12345" Output: 
["", "12345"] 
Explanation: 
No letters present, so letters string is empty. 
 
Example 4: 
Input: 
s = "abcdef" Output: 
["abcdef", ""] 
Explanation: 
No digit’s present, so digits string is empty. 
''' 

def separate(s):
    letters = ""
    digits = ""

    for ch in s:
        if ch.isalpha():
            letters += ch
        else:
            digits += ch

    return [letters, digits]


s = "a1b2c3d4"

print("Input:", s)
print("Output:", separate(s))



'''17. Merge Intervals 
Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return 	. 
 Constraints: 
 	1 <= intervals.length <= 104  	intervals[i].length == 2 
0 <= starti <= endi <= 104 
 
Example 1: 
Input: intervals = [[1,3],[2,6],[8,10],[15,18]] 
Output: [[1,6],[8,10],[15,18]] 
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6]. 
 
Example 2: 
Input: intervals = [[1,4],[4,5]] 
Output: [[1,5]] 
Explanation: Intervals [1,4] and [4,5] are considered overlapping. 
 
Example 3: 
Input: intervals = [[4,7],[1,4]] 
Output: [[1,7]] 
Explanation: Intervals [1,4] and [4,7] are considered overlapping. 
'''

def mergeIntervals(intervals):
    intervals.sort()

    result = []

    for start, end in intervals:

        if not result or start > result[-1][1]:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)

    return result


intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

print("Input:", intervals)
print("Output:", mergeIntervals(intervals))


'''18.	Maximum Product Subarray: Given an integer array nums, find a subarray that has the largest product, and return 	. 
The test cases are generated so that the answer will fit in a 32-bit integer. 
Note that the product of an array with a single element is the value of that element. 
 Constraints: 
	 	1 <= nums.length <= 2 * 104 
	 	-10 <= nums[i] <= 10 
	 	The product of any subarray of nums is guaranteed to fit in a 32-bit integer. 
 
Example 1: 
Input: nums = [2,3,-2,4] 
Output: 6 
Explanation: [2,3] has the largest product 6. 
 
Example 2: 
Input: nums = [-2,0,-1] 
Output: 0 
Explanation: The result cannot be 2, because [-2,-1] is not a subarray. 
'''  

def maxProduct(nums):
    maximum = nums[0]
    minimum = nums[0]
    result = nums[0]

    for i in range(1, len(nums)):

        if nums[i] < 0:
            maximum, minimum = minimum, maximum

        maximum = max(nums[i], maximum * nums[i])
        minimum = min(nums[i], minimum * nums[i])

        result = max(result, maximum)

    return result


nums = [2, 3, -2, 4]

print("Input:", nums)
print("Output:", maxProduct(nums))


'''19.	Minimum Team Selection to Cover Required Skills You are given: 
1.	A list of required technical skills for a project  
2.	A list of N candidates, where each candidate possesses a subset of these skills  Your task is to select the smallest possible team (minimum number of candidates) such that all required skills are covered. 
Return the indices of selected candidates (0-based indexing) forming the smallest team. 
 
Constraints: 
•	1 ≤ number of required skills ≤ 16 
•	1 ≤ N ≤ 60 
•	Each candidate has at least one skill 
•	Skills are strings (e.g., "Python", "SQL") 
•	There is at least one valid team Input Format: 
	 	First line: space-separated required skills  
	 	Second line: integer N  
	 	Next N lines: space-separated skills of each candidate  
 
Output Format: 
Print indices of selected candidates (in any order) forming the minimum team. 
 
Example 1: 
Input: 
 	Skills: Python SQL MachineLearning DataStructures 
 	N = 4 
Candidates: 
0	→ Python SQL 
1	→ SQL MachineLearning 
2	→ MachineLearning DataStructures 
3	→ DataStructures Output: 0 2 Explanation: 
	 	Candidate 0 → Python, SQL  
	 	Candidate 2 → MachineLearning, DataStructures 
Together they cover all required skills with minimum team size = 2.  
 
Example 2: 
Input: 
Skills: Java Python SQL N = 3 
Candidates: 
0	→ Java 
1	→ Python SQL 
2	→ SQL 
Output: 0 1 Explanation: 
	 	Candidate 0 → Java  
	 	Candidate 1 → Python, SQL 
All skills are covered with minimum 2 candidates.  
 
Example 3: 
Input: 
Skills: C++ Python DataStructures N = 4 
Candidates: 
0	→ C++ 
1	→ Python 
2	→ DataStructures 
3	→ C++ Python DataStructures 
 
Output: 3 
Explanation: 
Candidate 3 alone covers all required skills → optimal solution. 
''' 

def smallestTeam(reqSkills, people):
    n = len(reqSkills)

    skillMap = {skill: i for i, skill in enumerate(reqSkills)}

    dp = {0: []}

    for i, person in enumerate(people):

        mask = 0

        for skill in person:
            if skill in skillMap:
                mask |= 1 << skillMap[skill]

        for oldMask, team in list(dp.items()):

            newMask = oldMask | mask

            if newMask not in dp or len(dp[newMask]) > len(team) + 1:
                dp[newMask] = team + [i]

    return dp[(1 << n) - 1]


reqSkills = ["Python", "SQL", "MachineLearning", "DataStructures"]

people = [
    ["Python", "SQL"],
    ["SQL", "MachineLearning"],
    ["MachineLearning", "DataStructures"],
    ["DataStructures"]
]

print("Output:", smallestTeam(reqSkills, people))


'''20.	You are given:  	A string s  
 	A dictionary of strings wordDict  Your task is to: 
1.	Determine whether the string s can be segmented into a space-separated sequence of one or more dictionary words  
2.	If possible, also print all valid segmentations (patterns)  
You are allowed to reuse words from the dictionary multiple times 
 
Constraints: 
•	1 ≤ s.length ≤ 300 
•	1 ≤ wordDict.length ≤ 1000 
•	1 ≤ wordDict[i].length ≤ 20 
•	All words consist of lowercase English letters 
•	All dictionary words are unique 
 
Example 1: 
Input: 
s = "AmritaMysuru" 
wordDict = ["Amrita", “Rita”, "Mysuru"] Output: 
Can Segment: true 
Segmentations: Amrita rita Mysuru Explanation: 
	 	" AmritaMysuru" → "Amrita" + "rita" + " Mysuru" 
✔	Valid segmentation exists  
 
Example 2: 
Input: s = "applepenapple" wordDict = ["apple","pen"] Output: 
Can Segment: true 
Segmentations: apple pen apple Explanation: 
	 	"applepenapple" → "apple" + "pen" + "apple" 
✔	Word reuse is allowed  
 
Example 3: 
Input: 
s = "catsanddog" 
wordDict = ["cat","cats","and","sand","dog"] Output: 
Can Segment: true 
Segmentations:  cats and dog  
 	 	cat sand dog 
Explanation: 
Two valid segmentations: 
	 	"cats" + "and" + "dog"  
	 	"cat" + "sand" + "dog"  
 
Example 4 (Invalid Case): 
Input: 
s = "catsandog" wordDict = ["cats","dog","sand","and","cat"] Output: 
Can Segment: false Segmentations: 
None 
Explanation: 
	 	No valid way to fully segment the string 
 Return false  
'''
def wordBreak(s, wordDict):
    result = []

    def backtrack(start, current):

        if start == len(s):
            result.append(" ".join(current))
            return

        for word in wordDict:

            if s.startswith(word, start):
                backtrack(start + len(word), current + [word])

    backtrack(0, [])

    print("Can Segment:", len(result) > 0)
    print("Segmentations:")

    if result:
        for sentence in result:
            print(sentence)
    else:
        print("None")


s = "catsanddog"
wordDict = ["cat", "cats", "and", "sand", "dog"]

wordBreak(s, wordDict)

''' 
21. Number of 1 Bits:  
Given a positive integer n, write a function that returns the number of set bits in its binary representation (also known as the Hamming weight). 
Constraints: 
	 	1 <= n <= 231 - 1 
 
Example 1: 
Input: n = 11 
Output: 3 
Explanation: 
The input binary string 1011 has a total of three set bits. 
 
Example 2: 
Input: n = 128 Output: 1 
Explanation: 
The input binary string 10000000 has a total of one set bit. 
 
Example 3: 
Input: n = 2147483645 Output: 30 
Explanation: 
The input binary string 1111111111111111111111111111101 has a total of thirty set bits. 
 ''' 

def hammingWeight(n):
    count = 0
    while n:
        n = n & (n - 1)
        count += 1
    return count

n = 128
print(hammingWeight(n))


'''
22. Midpoint of Line Segment 
You are given the coordinates of two endpoints of a line segment: (x₁, y₁) and (x₂, y₂). Your task is to compute the midpoint of the line segment. Return the midpoint as a pair of coordinates (mx, my). 
Constraints: 
• −10⁴ ≤ x₁, y₁, x₂, y₂ ≤ 10⁴ 
 
Example 1: 
Input: 
Point 1: (0,0) 
Point 2: (4,4) 
Output: (2,2) Explanation: 
Midpoint formula: 
mx = (x₁ + x₂)/2 = (0 + 4)/2 = 2 
my = (y₁ + y₂)/2 = (0 + 4)/2 = 2 
 
Example 2: 
Input: 
Point 1: (1,3) 
Point 2: (5,7) 
Output: (3,5) Explanation: mx = (1 + 5)/2 = 3 
my = (3 + 7)/2 = 5 
 
Example 3: 
Input: 
Point 1: (-2,4) 
Point 2: (2,0) 
Output: (0,2) Explanation: 
mx = (-2 + 2)/2 = 0 
my = (4 + 0)/2 = 2 
'''

def midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return (mx, my)

print(midpoint(0, 0, 4, 4))
print(midpoint(1, 3, 5, 7))
print(midpoint(-2, 4, 2, 0))


'''
23. Sum of Cubes in a Given Range 
You are given two integers a and b representing a range. 
Your task is to compute the sum of cubes of all integers from a to b (inclusive). 
Mathematically, you need to calculate: 
𝒂𝟑+(𝒂+𝟏)𝟑+(𝒂+𝟐)𝟑+⋯+𝒃𝟑 
Constraints: 	
 	 	 
Input Format:  	1 ≤ a ≤ b ≤ 10⁵ 
 	 	 
Output Format:  	Two integers: a b 
 	 	 	Print a single integer representing the sum of cubes from a to b. 
 
Example 1: 
Input: 4 9 Output: 1989 Explanation: 
We compute cubes of each number from 4 to 9: 
Number 	Cube
4 	64 
5 	125 
6 	216 
7 	343 
8 	512 
9 	729 
Now sum them: 64+125+216+343+512+729=1989 
 
Example 2: 
Input: 1 3 
Output: 36 
Explanation: 13+23+33 =1+8+27=36 
 
Example 3: 
Input: 5 5 
Output: 125 
Explanation: Only one number:53 =125 
'''

def sumOfCubes(a, b):
    def cubeSum(n):
        return (n * (n + 1) // 2) ** 2

    return cubeSum(b) - cubeSum(a - 1)

a = 4
b = 9
print(sumOfCubes(a, b))


'''
24. Closest Pair of Points 
You are given a list of n points in a 2D plane, where each point is represented as (x, y). 
Your task is to determine the minimum Euclidean distance between any two distinct points. Return the minimum distance between any pair of points. 
 
Constraints: 
•	2 ≤ n ≤ 10⁴ 
•	−10⁴ ≤ x, y ≤ 10⁴ 
 
Example 1: 
Input: points = [(0,0), (1,1)] 
Output: √2 
Explanation: 
Distance between (0,0) and (1,1): 
√((1−0)² + (1−0)²) = √(1 + 1) = √2 
 
Example 2: 
Input: points = [(1,1), (2,2), (5,5)] 
Output: √2 
Explanation: 
Distances: 
Between (1,1) and (2,2) → √2 
Between (2,2) and (5,5) → √18 
Between (1,1) and (5,5) → √32 Minimum distance is √2. 
 
Example 3: 
Input: points = [(0,0), (3,4), (6,8)] 
Output: 5 
Explanation: 
Distances: 
(0,0) to (3,4) → √(9+16) = 5 
(3,4) to (6,8) → 5 
(0,0) to (6,8) → 10 
Minimum distance = 5. 
'''

import math

def closestPair(points):
    px = [(x, y, i) for i, (x, y) in enumerate(points)]
    px.sort()
    py = sorted(px, key=lambda p: p[1])

    def distance(p1, p2):
        return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

    def solve(px, py):
        n = len(px)

        if n <= 3:
            return min(
                (distance(px[i], px[j])
                 for i in range(n)
                 for j in range(i + 1, n)),
                default=float('inf')
            )

        mid = n // 2
        left = px[:mid]
        right = px[mid:]

        left_ids = {p[2] for p in left}
        left_y = [p for p in py if p[2] in left_ids]
        right_y = [p for p in py if p[2] not in left_ids]

        d = min(solve(left, left_y), solve(right, right_y))

        strip = [p for p in py if abs(p[0] - px[mid][0]) < d]

        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                d = min(d, distance(strip[i], strip[j]))

        return d

    return solve(px, py)

points = [(0, 0), (1, 1)]
print(closestPair(points))




'''
25. Count Trailing Zeros in Binary:  
Trailing zeros are counted from the rightmost side until the first ‘1’ appears. 
 
Example 1: 
Input: n = 8 
Output: 3 Binary: 1000 
Explanation: 
Binary: 1000 → three zeros after last ‘1’. 
 
Example 2: 
Input: n = 12 
Output: 2 Binary: 1100 
Explanation: 
Binary: 1100 → two trailing zeros. 
'''

def trailingZeros(n):
    count = 0

    while n > 0 and n % 2 == 0:
        count += 1
        n //= 2

    return count

print(trailingZeros(8))
print(trailingZeros(12))

''' 
26. Sum of unique elements 
Given an array of integers, find the sum of unique elements in the array. An element is considered unique if it appears only once in the array. In addition to the sum, also print the elements that contributed to the sum. 
 
Example 1: 
Input: array = [1, 3, 2, 3, 2, 4] Output:  
Unique Elements: 1 4 Sum: 5 Explanation: 
	 	Elements appearing once: 1 and 4  
	 	Elements appearing more than once: 2 and 3  
Sum = 1 + 4 = 5 
 
Example 2: 
Input: array = [10, 20, 10, 30, 40, 30] Output: 
Unique Elements: 20 40 Sum: 60 Explanation: 
	 	Unique elements: 20 and 40  
	 	Repeated elements: 10 and 30  
Sum = 20 + 40 = 60 
 
Example 3: 
Input: array = [5, 5, 5, 5] Output: 
Unique Elements: None Sum: 0 Explanation: 
	 	No element appears exactly once  
	 	All elements are repeated  
Sum = 0 
'''

from collections import Counter

def sumOfUnique(nums):
    freq = Counter(nums)
    unique = [num for num in nums if freq[num] == 1]

    print("Unique Elements:", *unique if unique else ["None"])
    print("Sum:", sum(unique))

sumOfUnique([1, 3, 2, 3, 2, 4])



'''
27.	Invert Binary Tree: Given the root of a binary tree, invert the tree, and return 	. 
 Constraints: 
	 	The number of nodes in the tree is in the range [0, 100]. 
	 	-100 <= Node.val <= 100 
 
Example 1: 
  
Input: root = [4,2,7,1,3,6,9] 
Output: [4,7,2,9,6,3,1] 
 
Example 2: 
  
Input: root = [2,1,3] 
Output: [2,3,1] '''

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invertTree(root):
    if root is None:
        return None

  
    root.left, root.right = root.right, root.left

  
    invertTree(root.left)
    invertTree(root.right)

    return root



root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)


result = invertTree(root)



def printTree(root):
    if root is None:
        print([])
        return

    queue = [root]
    output = []

    while queue:
        node = queue.pop(0)
        output.append(node.val)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    print(output)


printTree(result)
 
'''28.	Valid Anagram 
You are given two strings: s and t  
Your task is to determine whether t is an anagram of s. 
 
An anagram is a word or phrase formed by: 
	 	Rearranging the letters of another word 
	 	Using all original characters exactly once 
Without adding or removing any characters 
 
Examples of Anagrams: 
	 	"listen" 	 "silent"  
	 	"triangle" 	 "integral"  
	 	"anagram" 	 "nagaram"  
 
Not Anagrams: 
	 	"rat" 	 "car" (different letters)  
	 	"hello" 	 "helloo" (extra character)  
 
Constraints: 
•	1 ≤ s.length, t.length ≤ 5 × 10⁴ 
•	Strings contain only lowercase English letters 
 
Example 1: 
Input: 
s = "anagram" t = "nagaram" Output: true 
Explanation: 
Count characters in both strings: 
Character 	s Count 	t Count
a 	3 	3 
n 	1 	1 
g 	1 	1 
r 	1 	1 
m 	1 	1 
All characters match exactly 
Therefore, "nagaram" is an anagram of "anagram" 
 
Example 2: Input: s = "rat" t = "car" Output: false Explanation: 
Compare characters:  	s → r, a, t   	t → c, a, r  
 Character 't' is missing 
 Character 'c' is extra 
 Not the same set of characters 
 Hence, not an anagram 
'''



class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def invertTree(root):
    if root is None:
        return None

    root.left, root.right = root.right, root.left

    invertTree(root.left)
    invertTree(root.right)

    return root

def levelOrder(root):
    if root is None:
        return []

    queue = [root]
    result = []

    while queue:
        node = queue.pop(0)
        result.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result

root = Node(4)
root.left = Node(2)
root.right = Node(7)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(6)
root.right.right = Node(9)

invertTree(root)
print(levelOrder(root))



'''
29. Happy Number:  
Write a program to determine if a number n is happy. 
A happy number is a number defined by the following process: 
 	Starting with any positive integer, replace the number by the sum of the squares of its digits. 
 	Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle which does not include 1. 
	 	Those numbers for which this process ends in 1 are happy. 
Return true  n 	 false 	. 
Constraints: 
	 	1 <= n <= 231 - 1 
 
Example 1: 
Input: n = 19 
Output: true Explanation: 
12 + 92 = 82 
82 + 22 = 68 
62 + 82 = 100 
12 + 02 + 02 = 1 
 
Example 2: 
Input: n = 2 
Output: false 
'''



from collections import Counter

def isAnagram(s, t):
    return Counter(s) == Counter(t)

print(isAnagram("anagram", "nagaram"))
print(isAnagram("rat", "car"))


def isHappy(n):
    seen = set()

    while n != 1:
        if n in seen:
            return False

        seen.add(n)
        total = 0

        while n > 0:
            digit = n % 10
            total += digit * digit
            n //= 10

        n = total

    return True

print(isHappy(19))
print(isHappy(2))




'''
30.	Set Matrix Zeroes: Given an m x n integer matrix, if an element is 0, set its entire row and column to 0's. You must do it in place. 
 Constraints: 
 	m == matrix.length  	n == matrix[0].length 
	 	1 <= m, n <= 200 
	 	-231 <= matrix[i][j] <= 231 - 1 
 
Example 1: 
  
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]] 
Output: [[1,0,1],[0,0,0],[1,0,1]] 
 
Example 2: 
  
Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]] 
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]] 
'''

def setZeroes(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    firstRow = any(matrix[0][j] == 0 for j in range(cols))
    firstCol = any(matrix[i][0] == 0 for i in range(rows))

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    if firstRow:
        for j in range(cols):
            matrix[0][j] = 0

    if firstCol:
        for i in range(rows):
            matrix[i][0] = 0

    return matrix

matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
print(setZeroes(matrix))

''' 

31.	You are given a list of drawn cards from a standard 52-card deck. Each card is represented as a string (e.g., "AH", "10D", "KS"). 
Your task is to: 
1.	Calculate the probability of drawing each category:  
o	Ace  
o	Face card (J, Q, K)  
o	Red card (Hearts, Diamonds)  
2.	Identify the most frequent category among the above  
3.	Compute the probability of drawing a black card  Constraints: 
•	1 ≤ N ≤ 10⁵ 
•	Valid cards from standard deck 
•	Cards may repeat (sampling with replacement) 
 
Input:  
cards = ["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"] Output: 
P(Ace)=0.125 P(Face)=0.50 P(Red)=0.50 
Most Frequent Category: Face P(Black)=0.50 Explanation: 
Step 1: Count occurrences 
	 	Ace → AH → 1  
	 	Face → KC, QS, JD, KH → 4  
	 	Red → AH, 10D, 2H, JD → 4  
	 	Black → KC, QS, 7C, KH → 4  
Total cards = 8 
 
Step 2: Compute probabilities 
	 	P(Ace) = 1/8 = 0.125  
	 	P(Face) = 4/8 = 0.50  
	 	P(Red) = 4/8 = 0.50  
	 	P(Black) = 4/8 = 0.50  
 
Step 3: Most frequent category 
Face cards = highest frequency 
'''

def cardProbability(cards):
    total = len(cards)

    ace = 0
    face = 0
    red = 0
    black = 0

    for card in cards:
        rank = card[:-1]
        suit = card[-1]

        if rank == "A":
            ace += 1

        if rank in ["J", "Q", "K"]:
            face += 1

        if suit in ["H", "D"]:
            red += 1
        else:
            black += 1

    print("P(Ace) =", ace / total)
    print("P(Face) =", face / total)
    print("P(Red) =", red / total)

    categories = {"Ace": ace, "Face": face, "Red": red}
    mostFrequent = max(categories, key=categories.get)

    print("Most Frequent Category:", mostFrequent)
    print("P(Black) =", black / total)

cards = ["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"]
cardProbability(cards)



'''
32. Toggle K-th Bit:  
XOR flips the selected bit. 
 
Example 1: 
Input: n = 5, k = 1 
Output: 7 
Explanation: 
5 → 101 
Toggle bit1 → 111 = 7 
 
Example 2: 
Input: n = 4, k = 2 
Output: 0 Explanation: 
4 → 100 
Toggle bit2 → 000 = 0 
'''


def toggleBit(n, k):
    return n ^ (1 << k)

print(toggleBit(5, 1))
print(toggleBit(4, 2))


'''
33. Plus One:  
You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading 0's. 
Increment the large integer by one and return 	. 
 Constraints: 
 	1 <= digits.length <= 100  	0 <= digits[i] <= 9  	digits do not contain any leading 0's. 
 
Example 1: 
Input: digits = [1,2,3] 
Output: [1,2,4] 
Explanation: The array represents the integer 123. 
Incrementing by one gives 123 + 1 = 124. 
Thus, the result should be [1,2,4]. 
 
Example 2: 
Input: digits = [4,3,2,1] 
Output: [4,3,2,2] 
Explanation: The array represents the integer 4321. 
Incrementing by one gives 4321 + 1 = 4322. 
Thus, the result should be [4,3,2,2]. 
 
Example 3: 
Input: digits = [9] 
Output: [1,0] 
Explanation: The array represents the integer 9. 
Incrementing by one gives 9 + 1 = 10. 
Thus, the result should be [1,0]. 
'''


def plusOne(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits

        digits[i] = 0

    return [1] + digits

print(plusOne([1, 2, 3]))
print(plusOne([4, 3, 2, 1]))
print(plusOne([9]))


'''
34. String Transformation with Given Substring You are given: 
	 	A string s consisting of lowercase English letters  
 	A substring sub which is guaranteed to be a contiguous part of s  You must perform the following operation: 
 	Replace each character in the substring with its previous character in the English alphabet  
 	'b' 	 'a', 'c' 	 'b', …, 'a' 	 'z'  Your task is to: 
1.	Apply the transformation only on the given substring  
2.	Return the resulting string  Constraints: 
•	1 ≤ length of s ≤ 10⁵ 
•	sub is a valid substring of s 
•	s contains only lowercase English letters 
 
Example 1: 
Input: 
s = "hackerrank"   sub = "hack" Output: gzbjerrank Explanation: 
Step 1: Identify substring "hack" in s Step 2: Transform each character: 
 	h → g   	a → z   	c → b   	k → j  
Step 3: Replace substring in original string 
Original: hackerrank 
Updated: gzbjerrank 
 
Example 2: 
Input: 
s = "programming"   sub = "gram" Output: profqzlming  Explanation:  	g → f   	r → q   	a → z  
	 	m → l  
Final string → profqzlming 
 
Example 3: 
Input: 
s = "apple"   sub = "a" Output: zpple Explanation:  	a → z 
Only first character changes 
 '''

def transformString(s, sub):
    start = s.index(sub)
    result = list(s)

    for i in range(start, start + len(sub)):
        result[i] = chr((ord(result[i]) - ord('a') - 1) % 26 + ord('a'))

    return "".join(result)

print(transformString("hackerrank", "hack"))
print(transformString("programming", "gram"))
print(transformString("apple", "a"))




 '''
35. Trapping Rain Water  
You are given an array height of n non-negative integers where: 
	 	Each value represents the height of a bar  
	 	Each bar has width = 1  
After raining, water gets trapped between the bars. 
Your Task: Compute the total amount of water that can be trapped. 
 
Core Idea: Water trapped at any index depends on: 
	Water at i	left max right max	 
Intuition 
 At each position: 
	 	Look left 	 highest wall  
	 	Look right 	 highest wall  
 	Water level is limited by the shorter of the two  Constraints: 
 	n == height.length  	1 <= n <= 2 * 104 
0	<= height[i] <= 105 
 
Example 1 
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1] 
Output: 6 
 
Step-by-Step Explanation 
  
Let’s analyze each index: 
Index 	Height 	Left Max 	Right Max 	Water 
0 	0 	0 	3 	0 
1 	1 	1 	3 	0 
2 	0 	1 	3 	1 
3 	2 	2 	3 	0 
4 	1 	2 	3 	1 
5 	0 	2 	3 	2 
6 	1 	2 	3 	1 
7 	3 	3 	3 	0 
8 	2 	3 	2 	0 
9 	1 	3 	2 	1 
10 	2 	3 	2 	0 
11 	1 	3 	1 	0 
 
Water Accumulated 
1	+ 1 + 2 + 1 + 1 = 6 
Total trapped water = 6 units 
 
Key Observation 
	 	Water is trapped only in valleys  
	 	Higher bars on both sides act as boundaries  
 
Example 2 
Input: height = [4,2,0,3,2,5] 
Output: 9
'''

def trap(height):
    left = 0
    right = len(height) - 1
    leftMax = 0
    rightMax = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            if height[left] >= leftMax:
                leftMax = height[left]
            else:
                water += leftMax - height[left]
            left += 1
        else:
            if height[right] >= rightMax:
                rightMax = height[right]
            else:
                water += rightMax - height[right]
            right -= 1

    return water

print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
print(trap([4, 2, 0, 3, 2, 5]))

''' 

36.	Generate Parentheses 
Given n pairs of parentheses, write a function to 
. 
 Constraints: 
	 	1 <= n <= 8 
 
Example 1: 
Input: n = 3 
Output: ["((()))","(()())","(())()","()(())","()()()"] 
 
Example 2: 
Input: n = 1 
Output: ["()"] 
 '''

def generateParenthesis(n):
    result = []

    def backtrack(current, openCount, closeCount):
        if len(current) == 2 * n:
            result.append(current)
            return

        if openCount < n:
            backtrack(current + "(", openCount + 1, closeCount)

        if closeCount < openCount:
            backtrack(current + ")", openCount, closeCount + 1)

    backtrack("", 0, 0)
    return result

print(generateParenthesis(3))
print(generateParenthesis(1))

'''
37.	Spiral Matrix:  
Given an m x n matrix, return 	 matrix 	. 
Constraints: 
 	m == matrix.length  	n == matrix[i].length  	1 <= m, n <= 10 
	 	-100 <= matrix[i][j] <= 100 
 
Example 1: 
  
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]] 
Output: [1,2,3,6,9,8,7,4,5] 
 
Example 2: 
  
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]] 
Output: [1,2,3,4,8,12,11,10,9,5,6,7] 
'''
def spiralOrder(matrix):
    result = []

    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1

    while top <= bottom and left <= right:

        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1

        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1

        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1

        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1

    return result

matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(spiralOrder(matrix))

matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
print(spiralOrder(matrix))








'''
38.	Container With Most Water 
You are given an integer array height of length n. 
 	Each element represents a vertical line at position i   	The height of the line is height[i]  
 	Two lines together with the x-axis form a container  Your Task: 
Find two lines such that the container formed between them holds the maximum amount of water. 
Important Rule: 
	 	The container cannot be tilted  
	 	The water level is determined by the shorter of the two lines  
Formula Used: 
	Area	right index	left index	 
Constraints: 
•	2 ≤ n ≤ 10⁵ 
•	0 ≤ height[i] ≤ 10⁴ 
 
Example 1 
Input: height = [1,8,6,2,5,4,8,3,7] 
Output: 49 
Explanation: 
  
Choose: 
	 	Left = index 1 → height = 8  
 	Right = index 8 → height = 7  width = 8 - 1 = 7 height = min(8, 7) = 7 
area = 7 × 7 = 49 
Maximum area = 49 
 
Example 2 
Input: height = [1,1] Output: 1 Explanation: width = 1 height = min(1,1) = 1 
area = 1 × 1 = 1 
 
Example 3  
Input height = [4,3,2,1,4] 
Output: 16 
 
Explanation: 
Choose: 
	 	Left = index 0 → height = 4  
	 	Right = index 4 → height = 4  
 
Step 1: Width width = 4 - 0 = 4 Step 2: Height min(4, 4) = 4 Step 3: Area area = 4 × 4 = 16 
 
Why this is optimal? 
Check another pair: 
	 	index (0,3) → heights (4,1)  
width = 3 height = 1 area = 3 × 1 = 3 	 Much smaller than 16 
 Maximum area = 16 
 '''
def maxArea(height):
    left = 0
    right = len(height) - 1
    maximum = 0

    while left < right:
        width = right - left
        h = min(height[left], height[right])
        maximum = max(maximum, width * h)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maximum

print(maxArea([1,8,6,2,5,4,8,3,7]))
print(maxArea([1,1]))
print(maxArea([4,3,2,1,4]))

'''

39. Matrix Chain Multiplication  
You are given a sequence of matrices: 	 
Each matrix 	has dimensions: 	 
Goal: Determine the minimum number of scalar multiplications needed to multiply the entire chain of matrices. 
Important Note: 
	 	Matrix multiplication is associative  
 	But the order of multiplication affects cost  Your Task: 
1.	Return the minimum multiplication cost  
2.	Also print:  
	 	Optimal parenthesization (order of multiplication)  
 	Step-by-step multiplication sequence  Constraints: 
•	1 ≤ n ≤ 100 
•	Matrix dimensions are positive integers 
Key Idea: We try all possible split points: 	 
Approach 
1.	Use DP table  
2.	Try all partition points  
3.	Store minimum cost  
4.	Track split to reconstruct solution 
 
Example 1 
Input: Dimensions = [10, 30, 5, 60] Matrices: 
A1 = 10×30 
A2 = 30×5 
A3 = 5×60 
 
Output: Minimum Cost: 4500 
Optimal Parenthesization: ((A1 × A2) × A3) Multiplication Sequence: 
Step 1: (A1 × A2) → cost = 10×30×5 = 1500 
Step 2: (Result × A3) → cost = 10×5×60 = 3000 Total Cost: 1500 + 3000 = 4500 Explanation: 
Two possible ways: 
1.	→ cost = 4500  
2.	→ cost = 27000  
 Choose minimum 
 
Example 2 
Input: Dimensions = [40, 20, 30, 10, 30] 
Output: Minimum Cost: 26000 
Optimal Parenthesization: ((A1 × (A2 × A3)) × A4) Multiplication Sequence: 
Step 1: (A2 × A3) → cost = 20×30×10 = 6000 
Step 2: (A1 × Result) → cost = 40×20×10 = 8000 
Step 3: (Result × A4) → cost = 40×10×30 = 12000 Total Cost: 6000 + 8000 + 12000 = 26000 Explanation: 
We try all possible splits and pick the minimum cost 
Dynamic Programming avoids recomputation 
'''

 def matrixChain(dims):
    n = len(dims) - 1

    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (
                    dp[i][k] +
                    dp[k + 1][j] +
                    dims[i] * dims[k + 1] * dims[j + 1]
                )

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    def parenthesize(i, j):
        if i == j:
            return f"A{i + 1}"

        k = split[i][j]
        return "(" + parenthesize(i, k) + " × " + parenthesize(k + 1, j) + ")"

    def steps(i, j):
        if i == j:
            return

        k = split[i][j]

        steps(i, k)
        steps(k + 1, j)

        left = parenthesize(i, k)
        right = parenthesize(k + 1, j)

        print(f"{left} × {right} -> cost = {dims[i] * dims[k + 1] * dims[j + 1]}")

    print("Minimum Cost:", dp[0][n - 1])
    print("Optimal Parenthesization:", parenthesize(0, n - 1))
    print("Multiplication Sequence:")
    steps(0, n - 1)


matrixChain([10, 30, 5, 60])
matrixChain([40, 20, 30, 10, 30])


'''
40. Validate and complete a 9×9 Sudoku Board 
You are given a partially filled 9 × 9 Sudoku board, where: 
	 	Each cell contains:  
	 	A digit '1' to '9', or  
 	'.' representing an empty cell  Your Task: 
1.	Validate whether the given Sudoku board is valid based on Sudoku rules  
2.	If the board is valid, fill all empty cells (.) to generate a complete valid Sudoku solution  
3.	Print the completed Sudoku board in proper table format  
4.	If the board is invalid, return false and specify the reason  Sudoku Rules: 
1.	Each row must contain digits 1–9 without repetition  
2.	Each column must contain digits 1–9 without repetition  
3.	Each 3 × 3 sub-box must contain digits 1–9 without repetition  Important Notes: 
	 	Only filled cells need to be validated initially  
 	You must ensure the final board is fully valid and complete   	You may assume that:  
 	The input has at least one valid solution  Constraints: 
•	board.length == 9 
•	board[i].length == 9 
•	board[i][j]  {'1'–'9', '.'} 
 
Example 1 (Valid Case): Input: board =  
[["5","3",".",".","7",".",".",".","."], 
["6",".",".","1","9","5",".",".","."], 
[".","9","8",".",".",".",".","6","."], 
["8",".",".",".","6",".",".",".","3"], 
["4",".",".","8",".","3",".",".","1"], 
["7",".",".",".","2",".",".",".","6"], 
[".","6",".",".",".",".","2","8","."], 
[".",".",".","4","1","9",".",".","5"], 
[".",".",".",".","8",".",".","7","9"]] 
 
Output: Valid Sudoku: true Completed Sudoku: 
5	3  4 | 6  7  8 | 9  1  2 
6	7  2 | 1  9  5 | 3  4  8 
1  9  8 | 3  4  2 | 5  6  7 
--------------------------- 8  5  9 | 7  6  1 | 4  2  3 
4  2  6 | 8  5  3 | 7  9  1 
7  1  3 | 9  2  4 | 8  5  6 
--------------------------- 9  6  1 | 5  3  7 | 2  8  4 
2	8  7 | 4  1  9 | 6  3  5 
3	4  5 | 2  8  6 | 1  7  9 
 
Explanation: 
Step 1: Validation  Check all filled cells: 
	 	No duplicate in any row  
	 	No duplicate in any column  
	 	No duplicate in any 3×3 sub-grid  
Board is valid 
Step 2: Completion 
	 	Fill each empty cell (.) such that:  
	 	It satisfies row, column, and sub-grid constraints  
	 	Continue until all cells are filled  
 Final board satisfies all Sudoku rules 
 
Example 2 (Invalid Case): Input: board =  
[["8","3",".",".","7",".",".",".","."], 
["6",".",".","1","9","5",".",".","."], 
[".","9","8",".",".",".",".","6","."], 
["8",".",".",".","6",".",".",".","3"], 
["4",".",".","8",".","3",".",".","1"], 
["7",".",".",".","2",".",".",".","6"], 
[".","6",".",".",".",".","2","8","."], 
[".",".",".","4","1","9",".",".","5"], 
[".",".",".",".","8",".",".","7","9"]] 
Output: Valid Sudoku: false 
Reason: Duplicate '8' found in the top-left 3×3 sub-grid 
'''
def printBoard(board):
    for i in range(9):
        print(" ".join(board[i][:3]), "|",
              " ".join(board[i][3:6]), "|",
              " ".join(board[i][6:9]))

        if i in [2, 5]:
            print("-------------------------")


board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

valid, reason = validateSudoku(board)

print("Valid Sudoku:", valid)

if valid:
    if solveSudoku(board):
        print("Completed Sudoku:")
        printBoard(board)
    else:
        print("No solution exists")
else:
    print("Reason:", reason)



def validateSudoku(board):
    for i in range(9):
        values = [x for x in board[i] if x != '.']
        if len(values) != len(set(values)):
            return False, f"Duplicate found in row {i + 1}"

    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            values = []

            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    if board[r][c] != '.':
                        values.append(board[r][c])

            if len(values) != len(set(values)):
                return False, f"Duplicate found in 3x3 box ({i // 3 + 1}, {j // 3 + 1})"

    for j in range(9):
        values = [board[i][j] for i in range(9) if board[i][j] != '.']

        if len(values) != len(set(values)):
            return False, f"Duplicate found in column {j + 1}"

    return True, "Sudoku is valid"


def solveSudoku(board):
    for i in range(9):
        for j in range(9):

            if board[i][j] == '.':
                for num in "123456789":

                    if num not in board[i]:
                        if all(board[r][j] != num for r in range(9)):

                            boxRow = (i // 3) * 3
                            boxCol = (j // 3) * 3

                            valid = True

                            for r in range(boxRow, boxRow + 3):
                                for c in range(boxCol, boxCol + 3):
                                    if board[r][c] == num:
                                        valid = False

                            if valid:
                                board[i][j] = num

                                if solveSudoku(board):
                                    return True

                                board[i][j] = '.'

                return False

    return True

''' 
41. Find All Words in Grid You are given: 
	 	A 2D grid board (m × n) of characters  
	 	A list of words words[]  
Goal: Return all words that can be formed in the grid. 
Rules: 
	 	Move in 4 directions: up, down, left, right  
	 	Cannot reuse the same cell in a word  
 	Words must match exact sequence  Constraints: 
•	1 ≤ m, n ≤ 12 
•	1 ≤ words.length ≤ 3 × 10⁴ 
•	1 ≤ word.length ≤ 10 Key Idea 
Use Trie + Backtracking (DFS) 
	 	Trie 	 fast prefix checking  
	 	DFS 	 explore board paths  
 
Example 1 
  
Input: board =  
[ ["o","a","a","n"], 
  ["e","t","a","e"], 
  ["i","h","k","r"],   ["i","f","l","v"] ] 
words = ["oath","pea","eat","rain"] Output:  
["eat","oath"] 
Explanation: 
Found words: 
	 	"oath" 
Path: (0,0) → (0,1) → (1,1) → (2,1) 
	 	"eat" 
Path: (1,3) → (1,2) → (1,1) Not found: 
	 	"pea" → no valid path  
	 	"rain" → cannot form sequence  
 
Example 2: 
  
Input: board =  [ ["a","b"],   ["c","d"] ] 
words = ["abcb"] Output: [] Explanation: 
 	"abcb" requires reuse of 'b' cell   	Reusing cells is not allowed  
Hence, no valid words  
'''

def findWords(board, words):
    trie = {}

    for word in words:
        node = trie
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word

    rows = len(board)
    cols = len(board[0])
    result = []

    def dfs(r, c, parent):
        ch = board[r][c]

        if ch not in parent:
            return

        node = parent[ch]

        if "$" in node:
            result.append(node.pop("$"))

        board[r][c] = "#"

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if board[nr][nc] != "#":
                    dfs(nr, nc, node)

        board[r][c] = ch

        if not node:
            parent.pop(ch)

    for i in range(rows):
        for j in range(cols):
            dfs(i, j, trie)

    return result


board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]

words = ["oath", "pea", "eat", "rain"]

print(findWords(board, words))


'''
42.	House Robber: You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night. 
Given an integer array nums representing the amount of money of each house, return 
	 	. 
 Constraints: 
	 	1 <= nums.length <= 100 
	 	0 <= nums[i] <= 400 
 
Example 1: 
Input: nums = [1,2,3,1] 
Output: 4 
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3). Total amount you can rob = 1 + 3 = 4. 
 
Example 2: 
Input: nums = [2,7,9,3,1] 
Output: 12 
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1). Total amount you can rob = 2 + 9 + 1 = 12. 
'''
def rob(nums):
    prev2 = 0
    prev1 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current

    return prev1


print(rob([1, 2, 3, 1]))
print(rob([2, 7, 9, 3, 1]))



'''
43.	Find Euler Path 
You are given an undirected graph with:  	n vertices labeled from 0 to n-1   	A list of edges edges[i] = [u, v]  
Goal: Determine whether the graph contains an Euler Path. 
Your Task: 
1.	Check if an Euler Path exists  
2.	Print:  
	 	Degree of each node  
	 	Odd degree nodes  
	 	Starting node  
	 	Euler Path sequence (if exists)  
Definition: Euler Path: A path that visits every edge exactly once 
Conditions (Undirected Graph) 
 Graph must be connected 
 Number of vertices with odd degree: 
	 	0 	 Euler Circuit (also valid path)  
	 	2 	 Euler Path  
 	Otherwise 	 Not possible  Constraints: 
•	1 ≤ n ≤ 1000 
Key Idea 
•	Count degrees 	 check conditions 	 build path 
 
Example 1 Input: n = 4 
edges = [[0,1],[1,2],[2,0],[1,3]] Output: 
Euler Path Exists: true Node Degrees: 
0	→ 2 
1	→ 3 
2	→ 2 
3	→ 1 
 
Odd Degree Nodes: [1, 3] 
Start Node: 1 
Euler Path: 1 → 0 → 2 → 1 → 3 Explanation: 
	 	Node 1 and 3 have odd degree 
 Exactly 2 odd nodes → valid  
Start from node 1 
Traverse all edges once 
 
Example 2 Input: n = 4 
edges = [[0,1],[1,2],[2,3]] Output: 
Euler Path Exists: true Node Degrees: 
0	→ 1 
1	→ 2 
2	→ 2 
3	→ 1 
Odd Degree Nodes: [0, 3] 
Start Node: 0 
Euler Path: 0 → 1 → 2 → 3 
Explanation: 
	 	Nodes 0 and 3 are odd 
 Euler Path exists  
 
Example 3  Input: n = 4 
edges = [[0,1],[2,3]] Output: 
Euler Path Exists: false Node Degrees: 
0	→ 1 
1	→ 1 
2	→ 1 
3	→ 1 
Odd Degree Nodes: [0, 1, 2, 3] 
Reason: More than 2 nodes have odd degree and graph is disconnected 
'''


def findEulerPath(n, edges):
    graph = [[] for _ in range(n)]
    degree = [0] * n

    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
        degree[u] += 1
        degree[v] += 1

    odd = [i for i in range(n) if degree[i] % 2 == 1]

    print("Node Degrees:")
    for i in range(n):
        print(i, "->", degree[i])

    print("Odd Degree Nodes:", odd)

    active = [i for i in range(n) if degree[i] > 0]

    if not active:
        print("Euler Path Exists: True")
        print("Start Node: 0")
        print("Euler Path: []")
        return

    visited = set()
    stack = [active[0]]

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)

        for neighbor, edge_id in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)

    if len(visited.intersection(active)) != len(active) or len(odd) not in [0, 2]:
        print("Euler Path Exists: False")
        return

    start = odd[0] if len(odd) == 2 else active[0]

    print("Euler Path Exists: True")
    print("Start Node:", start)

    used = set()
    path = []
    stack = [start]

    while stack:
        node = stack[-1]

        while graph[node] and graph[node][-1][1] in used:
            graph[node].pop()

        if not graph[node]:
            path.append(stack.pop())
        else:
            neighbor, edge_id = graph[node].pop()
            if edge_id not in used:
                used.add(edge_id)
                stack.append(neighbor)

    path.reverse()

    print("Euler Path:", " -> ".join(map(str, path)))


findEulerPath(4, [[0, 1], [1, 2], [2, 0], [1, 3]])



'''
44.	Rotate Image: You are given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise). You have to rotate the image in-place, which means you have to modify the input 2D matrix directly. DO NOT allocate another 2D matrix and do the rotation. 
Constraints:  	n == matrix.length == matrix[i].length 
	 	1 <= n <= 20 
	 	-1000 <= matrix[i][j] <= 1000 
 
 
Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]] 
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]] 
'''
def rotate(matrix):
    n = len(matrix)

  
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

   
    for row in matrix:
        row.reverse()

    return matrix



matrix = [
    [5, 1, 9, 11],
    [2, 4, 8, 10],
    [13, 3, 6, 7],
    [15, 14, 12, 16]
]


rotate(matrix)


print(matrix)
  
'''45.	You are climbing a staircase. It takes n steps to reach the top. 
Each time, you can either: 
	 	Climb 1 step, or  
 	Climb 2 steps  Your Task: 
1.	Determine the total number of distinct ways to reach the top  
2.	Also print all possible patterns of steps used to reach the top  Each pattern should clearly show how steps are combined Constraints: 
• 1 ≤ n ≤ 45 
 
Example 1: Input: n = 2 Output: Total Ways: 2 Patterns: 
1 + 1 
2 
Explanation: 
There are two ways to climb: 
1	step + 1 step  
2	steps  
 
Example 2: Input: n = 3 Output: 
Total Ways: 3 
Patterns: 
1 + 1 + 1 
1	+ 2 
2	+ 1 
Explanation: 
Ways to reach step 3: 
	 	1 + 1 + 1  
1	+ 2  
2	+ 1  
 
Example 3: Input: n = 4 Output: Total Ways: 5 
Patterns: 
1 + 1 + 1 + 1 
1 + 1 + 2 
1	+ 2 + 1 
2	+ 1 + 1 
2 + 2 
Explanation: 
All valid combinations using steps of 1 and 2 that sum to 4 are listed above. 
'''
def rotate(matrix):
    n = len(matrix)

    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    for row in matrix:
        row.reverse()

    return matrix


matrix = [
    [5, 1, 9, 11],
    [2, 4, 8, 10],
    [13, 3, 6, 7],
    [15, 14, 12, 16]
]

print(rotate(matrix))



def climbStairs(n):
    result = []

    def backtrack(remaining, current):
        if remaining == 0:
            result.append(current[:])
            return

        if remaining >= 1:
            current.append(1)
            backtrack(remaining - 1, current)
            current.pop()

        if remaining >= 2:
            current.append(2)
            backtrack(remaining - 2, current)
            current.pop()

    backtrack(n, [])

    print("Total Ways:", len(result))
    print("Patterns:")

    for pattern in result:
        print(" + ".join(map(str, pattern)))


climbStairs(2)
climbStairs(3)
climbStairs(4)
 
''' 
46. Filter Characters from a String You are given two strings: 
	 	A target string  
	 	A reference string  
Your task is to remove all characters from the target string that are present in the reference string. 
Return the resulting string after removal. 
 
Constraints: 
•	1 ≤ target.length ≤ 10⁵ 
•	1 ≤ reference.length ≤ 10⁵ 
•	Strings contain only lowercase English letters 
 
Example 1: 
Input: target = "programming" reference = "grm" Output: "poain" Explanation: 
Characters to remove: g, r, m 
"programming" → remove all g, r, m → "poain" 
 
Example 2: 
Input: target = "hello world" reference = "lo" Output: 
"he wrd" 
Explanation: 
Characters 'l' and 'o' are removed from the target string. 
 
Example 3: 
Input: 
target = "abcdef" reference = "xyz" Output: 
"abcdef" Explanation: 
No characters from the reference string are present in the target string, so the original string remains unchanged. 
'''


def filterCharacters(target, reference):
    ref = set(reference)
    result = ""

    for ch in target:
        if ch not in ref:
            result += ch

    return result

print(filterCharacters("programming", "grm"))
print(filterCharacters("hello world", "lo"))
print(filterCharacters("abcdef", "xyz"))



'''
47. Sum of Odd Numbers in a List 
You are given a list of integers containing both odd and even numbers. Your task is to calculate the sum of all odd numbers present in the list. 
Write a Python program to find the sum of all odd numbers in the given list using the following approaches: 
1.	Using a regular function parameter. 
2.	Using list comprehension. 
3.	Using a user-defined function. 
Given: An integer list nums containing positive and negative integers. 
Return: The sum of all odd numbers in the list. 
Constraints: 
	 	1 <= nums.length <= 100 
	 	-1000 <= nums[i] <= 1000 
 
Example 1: 
Input: 
nums = [1, 2, 3, 4, 5, 6] 
Output: 9 
Explanation: The odd numbers in the list are 1, 3, and 5. Sum = 1 + 3 + 5 = 9. 
 
Example 2: 
Input: nums = [10, 15, 20, 25, 30, 35] 
Output: 75 
Explanation: The odd numbers in the list are 15, 25, and 35. Sum = 15 + 25 + 35 = 75. 
 
Example 3: 
Input: 
nums = [2, 4, 6, 8] 
Output: 0 
Explanation: The list does not contain any odd numbers. Therefore, the sum is 0. 
'''

def sumOdd(nums):
    total = 0

    for num in nums:
        if num % 2 != 0:
            total += num

    return total

print(sumOdd([1, 2, 3, 4, 5, 6]))




'''
48. Palindrome Number Using a Decorator Function 
A decorator is a function that takes another function as an argument and extends its functionality without modifying its original code. 
Write a Python program to check whether a given integer is a palindrome number using a decorator function. 
A palindrome number is a number that remains the same when its digits are reversed. 
Given: An integer num representing a number. 
Return: Display whether the given number is a palindrome or not using a decorator function. Constraints: 
	 	0 <= num <= 109 
	 	The input must be a non-negative integer. 
 
Example 1: 
Input: num = 121 Output: 
121 is a Palindrome 
Explanation: The reverse of 121 is 121. Since the original number and its reverse are the same, it is a palindrome. 
 
Example 2: 
Input: 
num = 1234 Output: 
1234 is Not a Palindrome 
Explanation: The reverse of 1234 is 4321. Since the original number and its reverse are different, it is not a palindrome. 
'''

def palindromeDecorator(func):
    def wrapper(num):
        reverse = int(str(num)[::-1])

        if num == reverse:
            print(num, "is a Palindrome")
        else:
            print(num, "is Not a Palindrome")

        return func(num)

    return wrapper

@palindromeDecorator
def checkPalindrome(num):
    return num

checkPalindrome(121)
checkPalindrome(1234)

'''
49. Cumulative Average Using a Closure Function in Python 
A closure is a function that remembers and accesses variables from its enclosing function even after the enclosing function has finished execution. 
Write a Python program to calculate the cumulative average of numbers entered by the user one by one using a closure function. 
 
The program should: 
1.	Define an outer function that initializes an empty list. 
2.	Define an inner function that accepts a number as an argument. 
3.	Use the append() function to add each entered number to the list. 
4.	Calculate and display the cumulative average after every insertion. 
5.	Use the closure concept to retain the list and its values between function calls. 
 
Input: A sequence of integers entered by the user one at a time. 
Output: Display the cumulative average after each number is added. 
Constraints: 
	 	1 <= n <=100 
	 	-1000 <=num <=1000 
 
Example 1: Input: n =	4 
Enter number:	10 
Enter number:	20 
Enter number:	30 
Enter number:Output: 	40 

Cumulative Average: 10.0 
Cumulative Average: 15.0 
Cumulative Average: 20.0 
Cumulative Average: 25.0 Explanation: 
	 	After entering 10: Average = 10 / 1 = 10.0 
	 	After entering 20: Average = (10 + 20) / 2 = 15.0 
	 	After entering 30: Average = (10 + 20 + 30) / 3 = 20.0 
	 	After entering 40: Average = (10 + 20 + 30 + 40) / 4 = 25.0 
 
Example 2: 
Input: n = 3 
Enter number: 5 
Enter number: 15 
Enter number: 25 
Output: 
Cumulative Average: 5.0 
Cumulative Average: 10.0 
Cumulative Average: 15.0 
Note: The solution must use a closure function and the list append() method. 
'''

def cumulativeAverage():
    numbers = []

    def calculate(num):
        numbers.append(num)
        return sum(numbers) / len(numbers)

    return calculate

average = cumulativeAverage()

print("Cumulative Average:", average(10))
print("Cumulative Average:", average(20))
print("Cumulative Average:", average(30))
print("Cumulative Average:", average(40))




'''
50.	Remove Elements Greater Than 20 Using Decorator and Filter Problem Statement: 
Given a list of integers [5, 10, 23, 40, 8], write a Python program to remove all elements whose values are greater than 20 and return the filtered list. 
Implement the solution using a decorator function and Python's built-in filter() function. 
Requirements: 
1.	Define a user-defined function to filter the list elements. 
2.	Use a decorator to extend the functionality of the function. 
3.	Use the filter() function to select elements whose values are less than or equal to 20. 
4.	Return the resulting list after removing elements greater than 20. 
Constraint: 
	 	1 ≤ nums.length ≤ 100 
	 	0 ≤ nums[i] ≤ 1000 
	 	The solution must use both a decorator function and filter(). 
 
Input: 
nums = [5, 10, 23, 40, 8] Output: 
[5, 10, 8] 
Explanation: 
	 	5 ≤ 20 → Retained 
	 	10 ≤ 20 → Retained 
	 	23 > 20 → Removed 
	 	40 > 20 → Removed 
	 	8 ≤ 20 → Retained 
The resulting list is [5, 10, 8]. 
'''

def filterDecorator(func):
    def wrapper(nums):
        return list(filter(lambda x: x <= 20, func(nums)))

    return wrapper

@filterDecorator
def removeElements(nums):
    return nums

nums = [5, 10, 23, 40, 8]

print(removeElements(nums))

'''51. File and Directory Management Using Python's os and time Modules

You are developing a Python Assignment Management System to organize student assignments. Write a Python program using the built-in os and time modules to create directories, manage files, and retrieve file and directory information. Your program should perform the following operations:

1. Create Directories: Create a nested directory structure named My_Project/assignments/task1 using os.makedirs(). Ensure that the program does not generate an error if the directories already exist.

2. Display Directory Information: Display the current working directory using os.getcwd() and its byte-string representation using os.getcwdb().

3. Create and Write a File: Create a Python file named sample.py inside the task1 directory and write the statement print('Python Assignment') into it.

4. Check Directory: Verify whether the specified directory exists using os.path.isdir().

5. Calculate Total File Size: Use os.walk() to traverse the directory structure and calculate the total size of all files using os.path.getsize().

6. Retrieve File Timestamps: Retrieve the file's access time and last modification time using os.path.getatime() and os.path.getmtime(). Convert these timestamps into a readable format using time.ctime().

7. List Directory Contents: Display all files and directories present in the specified directory using os.listdir().

Note:
• Use appropriate functions from the os, os.path, and time modules.
• The file size and timestamps may vary depending on the system.
• The program should create the directory and file before retrieving their information.

Output:

Current Working Directory: C:\Users\Student
Byte String Format: b'C:\\Users\\Student'
True
total_size: 25 bytes
access time: ...
Last modified time: ...
list of files in the directory: ['sample.py']
'''

import os
import time

path = "PYTHON code 3rd sem/assignments"

os.makedirs(path, exist_ok=True)

print("Current Working Directory:", os.getcwd())
print("Byte String Format:", os.getcwdb())

file_path = os.path.join(path, "sample.py")

with open(file_path, "w") as f:
    f.write("print('Python Assignment')")

print(os.path.isdir(path))

total_size = 0

for root, dirs, files in os.walk("My_Project"):
    for file in files:
        total_size += os.path.getsize(os.path.join(root, file))

print("total_size:", total_size, "bytes")

print("access time:", time.ctime(os.path.getatime(file_path)))
print("Last modified time:", time.ctime(os.path.getmtime(file_path)))

print("list of files in the directory:", os.listdir(path))

'''
52. CSV Data Cleaning and JSON File Conversion Using Python

You are given a CSV dataset containing employee information, including their names, ages, salaries, and joining dates. However, the dataset contains missing values, extra whitespace, and invalid entries.

Write a Python program using the built-in csv and json modules to clean the dataset, validate the records, and convert the cleaned data into a structured JSON file.

Given: A raw CSV dataset containing employee details.

Your program should perform the following operations:

1. Read CSV Data: Store the given CSV data as a multiline string and use split() to separate it into lines.

2. Read Records: Use csv.DictReader() to read the CSV data as dictionary records.

3. Remove Whitespace: Remove leading and trailing whitespace from all string fields using strip().

4. Handle Missing and Invalid Values: Skip records containing missing age or salary values, or salary values marked as "Unknown".

5. Type Conversion: Convert the age field into an integer using int() and the salary field into a floating-point number using float().

6. Handle Exceptions: Use try-except to handle ValueError exceptions that may occur during type conversion. Skip invalid records.

7. Reconstruct the Schema: Create a dictionary for each valid employee record with the keys name, age, salary, and join_date.

8. Store Cleaned Records: Append all valid employee records into a list named cleaned_records.

9. Generate JSON File: Use json.dump() to write the cleaned records into a file named cleaned_data.json with an indentation of 2 spaces.

Constraints:
• The input must be in CSV format.
• Age must be a valid integer.
• Salary must be a valid numeric value.
• Records with missing or invalid age/salary values must be skipped.
• The cleaned output must be stored in JSON format.

Input:

raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""

Output:

The cleaned records should contain only valid employee entries.

Contents of cleaned_data.json:

[
  {
    "name": "Alice",
    "age": 30,
    "salary": 95000.0,
    "join_date": "2015-03-01"
  },
  {
    "name": "Diana",
    "age": 40,
    "salary": 110000.0,
    "join_date": "2021-11-03"
  }
]

Explanation:
• Alice: Valid record; retained.
• Bob: Age is missing; skipped.
• Charlie: Salary is "Unknown"; skipped.
• Diana: Valid record; retained.
'''

import csv
import json

raw_data = """Name,Age,Salary,Join Date
Alice, 30, 95000, 2015-03-01
Bob, , 60000, 2018-07-15
Charlie, 35, Unknown, 2024-02-01
Diana, 40, 110000, 2021-11-03"""

lines = raw_data.splitlines()

reader = csv.DictReader(lines)

cleaned_records = []

for row in reader:
    row = {k.strip(): v.strip() for k, v in row.items()}

    if not row["Age"] or not row["Salary"] or row["Salary"] == "Unknown":
        continue

    try:
        employee = {
            "name": row["Name"],
            "age": int(row["Age"]),
            "salary": float(row["Salary"]),
            "join_date": row["Join Date"]
        }

        cleaned_records.append(employee)

    except ValueError:
        continue

with open("cleaned_data.json", "w") as f:
    json.dump(cleaned_records, f, indent=2)

print("Cleaned Records:")
print(json.dumps(cleaned_records, indent=2))

print("\nContents of cleaned_data.json:")

with open("cleaned_data.json", "r") as f:
    print(f.read())

'''
53. Longest Substring Without Repeating Characters Using Sliding Window Technique

Problem Statement:

You are given a string s. Your task is to find the length of the longest substring that contains no repeating characters.

Write a Python program using the Sliding Window Technique and a Boolean visited array to identify the longest substring without duplicate characters.

Your program should perform the following operations:

1. Input: Read a string from the user.

2. Initialize Variables: Initialize two pointers, left and right, to represent the boundaries of the sliding window.

3. Visited Array: Create a Boolean array of size 26 to keep track of the characters present in the current window.

4. Expand the Window: Move the right pointer to include the next character in the substring.

5. Handle Repeated Characters: If a character is already present in the current window, move the left pointer forward and mark the removed characters as unvisited until the duplicate character is removed.

6. Calculate Maximum Length: Update the maximum substring length whenever a valid window is obtained.

7. Return Result: Display the length of the longest substring without repeating characters.

Input: A string s containing lowercase English alphabet characters.

Output: An integer representing the length of the longest substring without repeating characters.

Constraints:
• 0 ≤ s.length ≤ 105
• The string contains only lowercase English letters (a-z).
• The solution should use the sliding window technique.

Example 1:

Input:
s = "abcabcbb"

Output:
Length of the longest unique substring: 3

Explanation:
The longest substrings without repeating characters include "abc", "bca", and "cab". Their maximum length is 3.

Example 2:

Input:
s = "bbbbb"

Output:
Length of the longest unique substring: 1

Explanation:
Each character is repeated. Therefore, the longest substring without repeating characters is "b", with length 1.

Example 3:

Input:
s = "pwwkew"

Output:
Length of the longest unique substring: 3

Explanation:
The longest substring without repeating characters is "wke", with length 3.

Note: The program should return the length of the substring, not the substring itself.
'''

s = input("Enter string: ")

visited = [False] * 26

left = 0
max_length = 0

for right in range(len(s)):
    index = ord(s[right]) - ord('a')

    while visited[index]:
        left_index = ord(s[left]) - ord('a')
        visited[left_index] = False
        left += 1

    visited[index] = True

    max_length = max(max_length, right - left + 1)

print("Length of the longest unique substring:", max_length)

r'''
54. Generator Function to Extract Vowels from a Given Name

Problem Statement:

Write a Python program to create a generator function that accepts a person's name as input and returns only the vowels present in the name.

Your program should perform the following operations:

1. Define a generator function named getvowels() that accepts a name as an argument.

2. Initialize a string containing all vowels (aeiouAEIOU).

3. Iterate through each character in the given name using a for loop.

4. Check whether each character is a vowel.

5. Use the yield statement to return only the vowel characters one at a time.

6. Call the generator function and display the vowels using a for loop.

Input:

Enter name: Priyanka

Output:

i
a
a

Explanation:

The given name is Priyanka.

P – Consonant (ignored)
r – Consonant (ignored)
i – Vowel (returned)
y – Consonant (ignored)
a – Vowel (returned)
n – Consonant (ignored)
k – Consonant (ignored)
a – Vowel (returned)
'''

def getvowels(name):
    vowels = "aeiouAEIOU"

    for ch in name:
        if ch in vowels:
            yield ch


name = input("Enter name: ")

for vowel in getvowels(name):
    print(vowel)

'''
55. Create a User-Defined Iterator to Generate a Sequence of Decimal Values

Problem Statement:

Write a Python program to create a user-defined iterator that generates a sequence of decimal values starting from 0.0 and ending at 1.0 with an increment of 0.25.

The iterator should accept three parameters: start, stop, and step, and return all values in the specified range.

Your program should perform the following operations:

1. Define a class named NumberIterator.

2. Initialize the iterator with start = 0.0, stop = 1.0, and step = 0.25.

3. Implement the __iter__() method to return the iterator object.

4. Implement the __next__() method to generate the next decimal value.

5. Use StopIteration to terminate the iteration when the stopping condition is reached.

6. Display all generated values using a for loop.

Input:

start = 0.0
stop = 1.0
step = 0.25

Output:

0.0
0.25
0.5
0.75
1.0

Explanation:

• The sequence starts at 0.0.
• Each iteration increases the value by 0.25.
• The iterator generates values up to and including 1.0.
• Once the stopping condition is reached, StopIteration terminates the iterator.

Note: The solution must implement a user-defined iterator using __iter__() and __next__() methods.
'''

class NumberIterator:

    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.stop:
            raise StopIteration

        value = self.current
        self.current = round(self.current + self.step, 10)

        return value


obj = NumberIterator(0.0, 1.0, 0.25)

for num in obj:
    print(num)

'''
56. Move All Zeros to the End of a List While Maintaining the Order of Non-Zero Elements

Problem Statement:

You are given a list of integers containing both zeros and non-zero elements. Your task is to move all zeros to the end of the list while maintaining the original relative order of the nonzero elements.

Write a Python program to rearrange the elements using list comprehension.

Your program should perform the following operations:

1. Initialize a list of integers containing zero and non-zero elements.
2. Use list comprehension to extract all non-zero elements from the original list.
3. Use another list comprehension to extract all zero elements.
4. Concatenate both lists to move all zeros to the end.
5. Display the resulting list.

Constraints:
• 1 ≤ len(l) ≤ 100
• List elements are integers.
• Maintain the original relative order of all non-zero elements.
• Use list comprehension to perform the rearrangement.

Input:
l = [0, 1, 0, 2, 0, 3]

Output:
[1, 2, 3, 0, 0, 0]

Explanation:
• Non-zero elements: [1, 2, 3]
• Zero elements: [0, 0, 0]
• Concatenate both lists to obtain [1, 2, 3, 0, 0, 0].

Example 2:

Input:
l = [4, 0, 5, 0, 2, 0, 8]

Output:
[4, 5, 2, 8, 0, 0, 0]
'''

l = [0, 1, 0, 2, 0, 3]

non_zero = [i for i in l if i != 0]

zeros = [i for i in l if i == 0]

result = non_zero + zeros

print(result)

'''
57. Student Performance Analyzer

Use multiple standard-library modules to build a small student performance analyzer.

Requirements:

Given student marks:

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

The program should:

1. Calculate each student's average.
2. Find the highest average.
3. Randomly select one student.
4. Display the current date.
5. Use Counter to classify grades.
6. Use reduce() to calculate total marks.
'''

import random
from datetime import date
from collections import Counter
from functools import reduce

students = {
    "Mohan": [82, 91, 78],
    "Arya": [65, 72, 68],
    "A": [91, 95, 89],
    "B": [76, 81, 79],
    "C": [88, 84, 92]
}

averages = {}

for name, marks in students.items():
    total = reduce(lambda a, b: a + b, marks)
    averages[name] = total / len(marks)

    print(name, "Average:", averages[name])

topper = max(averages, key=averages.get)

print("Highest Average:", topper, averages[topper])

selected = random.choice(list(students.keys()))

print("Random Student:", selected)

print("Current Date:", date.today())

grades = []

for avg in averages.values():
    if avg >= 90:
        grades.append("A")
    elif avg >= 75:
        grades.append("B")
    elif avg >= 60:
        grades.append("C")
    else:
        grades.append("D")

print("Grade Classification:", Counter(grades))

total_marks = reduce(
    lambda a, b: a + b,
    [mark for marks in students.values() for mark in marks]
)

print("Total Marks:", total_marks)

'''
58. Automated Course Project Team Allocation

Imagine that your MCA department is organizing a semester-end industry-oriented project. There are 12 students from different departments:

• CSE students
• Data Science students
• AI students
• Cyber Security students

The department wants to automatically create project teams instead of manually assigning students.

Real-world situation:

The coordinator enters the required team size from the command line:

python allocation.py 3

Here, 3 means each project team should contain 3 students.

The program then performs the following operations:

1. Group students by department

• CSE students are grouped together.
• AI students are grouped together.
• Data Science students are grouped together.
• This can be handled using defaultdict.

2. Generate possible teams

The program generates different combinations of students.

For example, from 4 students:

(Anita, Rahul, Priya)
(Anita, Rahul, Kiran)
(Anita, Priya, Kiran)
(Rahul, Priya, Kiran)

itertools.combinations() is useful here.

3. Randomly select a team

• Instead of always selecting the first combination, the system randomly chooses a team.
• random.sample() can be used.

4. Calculate the team's total marks

Suppose the selected students have marks:

Anita → 85
Rahul → 78
Priya → 92

Total: 85 + 78 + 92 = 255

functools.reduce() performs this calculation.

5. Calculate average marks

Using the total and number of students:

Average = 255 / 3 = 85

math can be used for mathematical processing.

6. Record the allocation date

The system records when the team was created:

Allocation Date: 25-09-2026

datetime is used.

7. Accept team size from the command line

Instead of modifying the program every time, the coordinator enters:

python allocation.py 3

sys.argv retrieves 3.

Output:

===== PROJECT TEAM ALLOCATION =====

Team Size: 3

Allocation Date: 25-09-2026

Department: CSE

Selected Team:
1. Anita - 85
2. Rahul - 78
3. Priya - 92

Total Marks: 255
Average Marks: 85.00
'''

import sys
import random
import math
from datetime import datetime
from collections import defaultdict
from itertools import combinations
from functools import reduce

students = [
    ("Mohan V", "CSE", 85),
    ("Arya", "CSE", 78),
    ("A", "CSE", 92),
    ("B", "CSE", 80),
    ("C", "AI", 88),
    ("KarDthik", "AI", 75),
    ("E", "AI", 90),
    ("F", "AI", 82),
    ("G", "Data Science", 95),
    ("H", "Data Science", 84),
    ("U", "Data Science", 89),
    ("I", "Cyber Security", 79)
]

team_size = int(sys.argv[1]) if len(sys.argv) > 1 else 3

groups = defaultdict(list)

for student in students:
    groups[student[1]].append(student)

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)
print("Allocation Date:", datetime.now().strftime("%d-%m-%Y"))

for department, members in groups.items():

    possible_teams = list(combinations(members, team_size))

    if not possible_teams:
        continue

    selected_team = random.choice(possible_teams)

    marks = [student[2] for student in selected_team]

    total = reduce(lambda a, b: a + b, marks)

    average = total / len(marks)

    print("\nDepartment:", department)
    print("Selected Team:")

    for i, student in enumerate(selected_team, 1):
        print(i, student[0], "-", student[2])

    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))

'''
59. Student Marks Management System

A university examination department wants to develop a Student Marks Management System to store student marks electronically.

The examination staff should be able to enter the student's name and marks. Since the data is entered manually, the system must handle possible errors and invalid inputs.

Requirements:

1. The student's name cannot be empty. Use an assert statement to validate the name.

2. The marks must be numeric. If the user enters a character or string such as ABC, the program should handle the ValueError.

3. Marks must be between 0 and 100.

4. Create a user-defined exception called InvalidMarksError.

5. If the marks are less than 0 or greater than 100, raise InvalidMarksError.

6. Valid student records should be stored in a file named student_records.txt.

7. The program should use try, except, and finally blocks to handle exceptions and ensure that the record-processing operation is completed.

8. The user should be allowed to enter details for multiple students using a loop.

9. After processing each student, ask whether the user wants to enter another record.

Develop a Python-based Student Marks Management System for a university examination department. The system should accept a student's name and marks, validate the input using assertions and exception handling, raise a user-defined exception for marks outside the range 0–100, store valid records in a text file, and allow multiple student records to be processed until the user chooses to exit.
'''

class InvalidMarksError(Exception):
    pass


while True:

    try:
        name = input("Enter student name: ")

        assert name.strip() != "", "Name cannot be empty"

        marks = float(input("Enter marks: "))

        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        with open("student_records.txt", "a") as f:
            f.write(f"Name: {name}, Marks: {marks}\n")

        print("Record saved successfully")

    except AssertionError as e:
        print("Error:", e)

    except ValueError:
        print("Error: Enter valid numeric marks")

    except InvalidMarksError as e:
        print("Error:", e)

    finally:
        print("Record processing completed")

    choice = input("Do you want to add another record? (yes/no): ")

    if choice.lower() != "yes":
        break

print("Student Marks Management System Closed")

'''
60. Insert a Valid Integer into a NumPy Array Using Exception Handling

A smart industrial monitoring system stores numerical sensor readings, such as temperature values, in a NumPy array:

[10, 20, 30, 40, 50]

An operator needs to insert a new sensor reading at a specific position in the array. Since the system is designed to store only numerical integer values, the operator must not enter characters or text such as:

A
Hello
25.5

The system should validate the entered element using the isdigit() method.

Develop a Python program that:

1. Creates a NumPy array containing numerical sensor readings.

2. Displays the original array.

3. Accepts the insertion position from the user.

4. Accepts a new element as input.

5. Uses isdigit() to check whether the entered element contains only digits.

6. Raises a ValueError if the user enters a character, string, decimal value, or any non-digit input.

7. Checks whether the insertion position is valid.

8. Raises an IndexError for an invalid position.

9. Inserts the valid numerical element into the NumPy array.

10. Uses try, except, and finally blocks for exception handling.

A smart industrial monitoring system stores sensor readings in a NumPy array. Develop a Python program that allows an operator to insert a new sensor reading at a specified position. The program should ensure that only integer numerical values are inserted by validating the input using isdigit(). Handle invalid numerical input using ValueError and invalid insertion positions using IndexError. Display a completion message using the finally block.
'''

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

try:
    pos = int(input("Enter insertion position: "))

    element = input("Enter new element: ")

    if not element.isdigit():
        raise ValueError("Only integer values are allowed")

    if pos < 0 or pos > len(arr):
        raise IndexError("Invalid insertion position")

    arr = np.insert(arr, pos, int(element))

    print("Updated Array:", arr)

except ValueError as e:
    print("Value Error:", e)

except IndexError as e:
    print("Index Error:", e)

finally:
    print("Program execution completed")


'''
61. Precious Metal Loan Management

A financial institution provides loans against Gold, Silver, and Platinum ornaments. The interest rate is determined based on the type of metal and its purity.

The loan officer must provide the following details to calculate the interest:

1. Metal type – Gold, Silver, or Platinum
2. Purity –
   Gold: 18K, 22K, or 24K
   Silver: 925, 950, or 999
   Platinum: 900, 950, or 999
3. Loan amount
4. Loan tenure in years

The bank wants to develop a Python program using a function:
calculate_interest(metal, purity, amount, tenure)

However, during loan processing, the loan officer may sometimes forget to provide one or more required details.

For example:
• The metal type may be missing.
• The purity/carat may be missing.
• The loan amount may be missing.
• The loan tenure may be missing.
• More than one argument may be missing.
• An invalid metal type or unsupported purity may be entered.

The program should use exception handling to identify and handle these situations without terminating abruptly.

Required Tasks

Write a Python program that:

1. Defines a function calculate_interest(metal, purity, amount, tenure).
2. Determines the applicable interest rate based on the metal type and purity.
3. Calculates the interest using the provided loan amount and tenure.
4. Handles missing function arguments using TypeError.
5. Handles invalid metal types or unsupported purity values using ValueError.
6. Uses try, except, else, and finally blocks appropriately.

Sample Missing Argument Cases

Case                         Function Call

Missing metal type           calculate_interest()
Missing purity               calculate_interest("gold")
Missing amount               calculate_interest("gold", 22)
Missing tenure               calculate_interest("gold", 22, 500000)
Missing multiple arguments   calculate_interest("silver")
Invalid metal                calculate_interest("diamond", 999, 100000, 2)
Invalid purity               calculate_interest("gold", 15, 100000, 2)
'''

def calculate_interest(metal, purity, amount, tenure):

    rates = {
        "gold": {18: 8, 22: 7, 24: 6},
        "silver": {925: 9, 950: 8, 999: 7},
        "platinum": {900: 10, 950: 9, 999: 8}
    }

    metal = metal.lower()

    if metal not in rates:
        raise ValueError("Invalid metal type")

    if purity not in rates[metal]:
        raise ValueError("Invalid purity")

    rate = rates[metal][purity]

    interest = (amount * rate * tenure) / 100

    print("Metal:", metal)
    print("Purity:", purity)
    print("Interest Rate:", rate, "%")
    print("Interest Amount:", interest)
    print("Total Amount:", amount + interest)


try:
    calculate_interest("gold", 22, 500000, 2)

except TypeError as e:
    print("Missing Argument:", e)

except ValueError as e:
    print("Invalid Input:", e)

else:
    print("Loan calculation completed successfully")

finally:
    print("Loan processing completed")

'''
62. Rat in a Maze Using Backtracking

A rat is placed at the top-left corner of an N × N maze. The rat needs to reach the destination at the bottom-right corner of the maze.

The maze is represented by a binary matrix where:

• 1 represents an open path through which the rat can move.
• 0 represents a blocked cell through which the rat cannot move.

Write a Python program using the Backtracking technique to find a valid path from the starting position (0, 0) to the destination (N-1, N-1).

The rat can move in four directions: Up, Down, Left, and Right.

Your program should perform the following operations:

1. Initialize an N × N maze containing open and blocked cells.
2. Start the rat from position (0, 0).
3. Check whether the current cell is safe to visit (within maze boundaries, open, and not already visited).
4. Mark the current cell as part of the solution path.
5. Recursively explore the available directions.
6. If a path leads to a dead end, backtrack by unmarking the current cell and exploring another possible path.
7. Display the solution path if the destination is reached.
8. If no valid path exists, display an appropriate message.

Constraints:
• 2 ≤ N ≤ 10
• maze[i][j] can contain either 0 or 1.
• The starting and destination cells must be open.
• A cell cannot be visited more than once in a single path.

Understanding Backtracking

Backtracking follows three main steps:

1. Choose
Select a valid cell and mark it as visited.

2. Explore
Recursively explore the next possible movements.

3. Backtrack
If no valid movement is possible, unmark the cell and try another path.

Example 1

Input:

maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

Output:

Solution Path:

1 0 0 0
1 1 0 0
0 1 0 0
0 1 1 1

Explanation:

The rat starts at (0, 0) and reaches the destination (3, 3) by following the path:

(0,0) → (1,0) → (1,1) → (2,1) → (3,1) → (3,2) → (3,3)

The cells marked 1 in the solution matrix represent the path taken by the rat.

Example 2

Input:

maze = [
    [1, 0, 0],
    [0, 0, 0],
    [0, 0, 1]
]

Output:

No solution exists

Explanation:

The rat cannot reach the destination because all possible paths are blocked.
'''

def solve_maze(maze, n, x, y, solution):

    if x == n - 1 and y == n - 1:
        solution[x][y] = 1
        return True

    if (0 <= x < n and 0 <= y < n
            and maze[x][y] == 1
            and solution[x][y] == 0):

        solution[x][y] = 1

        if solve_maze(maze, n, x + 1, y, solution):
            return True

        if solve_maze(maze, n, x, y + 1, solution):
            return True

        if solve_maze(maze, n, x - 1, y, solution):
            return True

        if solve_maze(maze, n, x, y - 1, solution):
            return True

        solution[x][y] = 0

    return False


maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

n = len(maze)

solution = [[0] * n for _ in range(n)]

if solve_maze(maze, n, 0, 0, solution):
    print("Solution Path:")

    for row in solution:
        print(*row)
else:
    print("No solution exists")


'''
63. Debugging a Coin-Toss Game

You are developing a Coin Toss Prediction Game for an online gaming application.

The program asks the player to predict whether a randomly tossed coin will result in heads or tails.

The application is giving unexpected results during testing.

As a programmer, you need to use Python debugging techniques to examine the program execution, identify the values of variables at runtime, and verify that the game logic is working correctly.

Debugging Techniques Demonstrated

Technique                 Application in the scenario to inspect

Breakpoint                breakpoint() pauses execution

Variable inspection       p guess, p toss, p result

Type inspection            p type(guess)

Step execution             n executes the next statement

Continue                   c resumes execution

Logical debugging          Verify result == guess

Runtime analysis            Observe randomly generated values
'''

import random

guess = input("Predict the coin toss (heads (H) /tails (T) ): ").lower()

breakpoint()

toss = random.choice(["h", "t"])

result = toss

print("Your Guess:", guess)
print("Coin Toss:", toss)

if result == guess:
    print("Congratulations! You won.")
else:
    print("Sorry! You lost.")

print("Game completed")


r'''
64. Create a printer class and create three printer objects holding the details of printers such as print capacity, color/mono tone, type of printer:

- printer1
- printer2
- printer3

Display their object identities.
'''

class Printer:

    def __init__(self, capacity, color, printer_type):
        self.capacity = capacity
        self.color = color
        self.printer_type = printer_type

    def display(self):
        print("Print Capacity:", self.capacity)
        print("Color:", self.color)
        print("Printer Type:", self.printer_type)


printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(30, "Mono", "Laser")
printer3 = Printer(25, "Color", "Laser")

print("Printer 1")
printer1.display()
print("Object Identity:", id(printer1))

print("\nPrinter 2")
printer2.display()
print("Object Identity:", id(printer2))

print("\nPrinter 3")
printer3.display()
print("Object Identity:", id(printer3))


'''
65. Create a MovieTicket class with a constructor accepting:

- movie_name
- theatre
- seat_number

Create three ticket objects.



'''


class MovieTicket:

    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def display(self):
        print("Movie Name:", self.movie_name)
        print("Theatre:", self.theatre)
        print("Seat Number:", self.seat_number)


ticket1 = MovieTicket("Batman Begins", "PVR", "B2")
ticket2 = MovieTicket("Batman The Dark Knigh", "INOX", "A1")
ticket3 = MovieTicket("Batman The Dark Knight Rises", "Cinepolis", "C3")

print("Ticket 1")
ticket1.display()

print("\nTicket 2")
ticket2.display()

print("\nTicket 3")
ticket3.display()

 git commit -m "Initial project upload"