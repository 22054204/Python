<!-- GFGSync problem: arithmetic-operators | lang: python -->
<h1><a href="https://www.geeksforgeeks.org/problems/arithmetic-operators/1">Arithmetic Operators</a></h1>

**Difficulty:** Basic · **Language:** Python

---

<div><p><span>Given two integer variables x and y, perform the following operations:</span></p><ul><li><span><strong>p:</strong> Addition of x and y</span></li><li><span><strong>q:</strong> Subtraction of y from x</span></li><li><span><strong>r:</strong> Multiplication of x and y</span></li><li><span><strong>s:</strong> Floating-point division of x by y</span></li><li><span><strong>t:</strong> Integer division of x by y</span></li><li><span><strong>u:</strong> Modulo (remainder when x is divided by y)</span></li></ul><p><span><strong>Examples:</strong></span></p><pre><span><strong>Input</strong></span><span><strong>:</strong></span> <span>x = 1, y = 2
<strong>Output:</strong> 3 -1 2 0.500 0 1</span><span>
<strong>Explanation</strong>: The given operations are performed:<br></span><span>Addition of x and y</span><span> = 3<br></span><span>Subtraction of y from x</span><span> = -1<br></span><span>Multiplication of x and y</span><span> = 2<br></span><span>Floating-point division of x by y</span><span> = 0.500<br></span><span>Integer division of x by y</span><span> = 0<br>Modulo of x and y = 1<br>Hence, the output is 3 -1 2 0.500 0 1.
</span></pre><pre><span><strong>Input: </strong>x = 3, y = 4 
<strong>Output:</strong> </span><span>7 -1 12 0.750 0 3</span>
<span><strong>Explanation</strong>: The given operations are performed.</span></pre><p><strong>Constraints:</strong></p><span>-100 ≤ x, y ≤ 100<br></span><span>y != 0<br></span><p><strong>Expected Complexities:</strong></p><ul><li>Time Complexity: O(1)</li><li>Auxiliary Space: O(1)</li></ul></div>
