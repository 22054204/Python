<!-- GFGSync problem: bitwise-right-shift | lang: python -->
<h1><a href="https://www.geeksforgeeks.org/problems/bitwise-right-shift/1">Bitwise Shift Operators</a></h1>

**Difficulty:** Basic · **Language:** Python

---

<div><p><span>Given two positive integers <strong>a</strong> and <strong>b</strong>, perform a<strong> </strong>right bitwise shift of a by b positions, followed by a left bitwise shift of a by b positions. Print both results separated by a space, </span><span>followed by</span><span> new line</span><span>.</span></p><p><strong>Examples:</strong></p><pre><span><strong>Input</strong>: a = 5, b = 2
<strong>Output:</strong> 1 20
<strong>Explanation</strong>: 5 in binary is 101. Shifting right by 2 gives 001, which equals 1. Shifting left by 2 gives 10100, which equals 20.</span> </pre><pre><span><strong>Input: </strong>a = 4, b = 1
<strong>Output:</strong> 2 8
<strong>Explanation</strong>:<span> 4</span></span><span> in binary is 100. Shifting right by 1 gives 010, which equals 2. Shifting left by 1 gives 1000, which equals 8.</span> </pre><p><strong>Constraints:</strong></p><span>1 ≤ a ≤ 100<br></span><span>1 ≤ b ≤ 10<br></span><p><strong>Expected Complexities:</strong></p><ul><li>Time Complexity: O(1)</li><li>Auxiliary Space: O(1)</li></ul></div>
