<!-- GFGSync problem: learning-to-be-precise | lang: python -->
<h1><a href="https://www.geeksforgeeks.org/problems/learning-to-be-precise/1">Learning to be Precise</a></h1>

**Difficulty:** Easy · **Language:** Python

---

<div><p><span>There are times when your answer is a floating point that contains undesired amount of digits after decimal. </span></p>
<p><span>Here, we&#39;ll learn<strong> </strong>how to get a precise answer out of a floating number. You are given two floating numbers <strong>a</strong> and <strong>b</strong>. </span></p>
<p><span>You need to print the value of <strong>a/b</strong> rounded to <strong>exactly 3</strong> decimal places.</span></p>
<ul>
<li><span>You may use library precision methods.</span></li>
<li><span>You need to print the result (return type is void) without any spaces around it.</span></li>
</ul>
<p><span><strong>Example:</strong></span></p>
<pre><span><strong>Input: </strong>a = 5.43, b = 2.653
<strong>Output: </strong>2.047
<strong>Explanation: </strong>The exact result of a / b is approximately 2.04674. When rounded to 3 decimal places, it becomes 2.047.</span></pre>
<pre><span><strong>Input: </strong>a = 10.0, b = 3.0<strong>
Output: </strong>3.333<strong>
Explanation: </strong>10 / 3 = 3.33333... → Rounded to 3 decimal places = 3.333</span></pre>
<p><span><strong>Constraints:</strong><br>1 ≤ a, b ≤ 100</span></p><p><strong>Expected Complexities:</strong></p><ul><li>Time Complexity: O(1)</li><li>Auxiliary Space: O(1)</li></ul></div>
