<!-- GFGSync problem: strongly-connected-components-kosarajus-algo | lang: java -->
<h1><a href="https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1">Count Strongly Connected Components</a></h1>

**Difficulty:** Medium · **Language:** Java

---

<div><p><span>Given a directed graph with <strong>V</strong> vertices labeled from <strong>0</strong> to <strong>V - 1</strong>, represented by an adjacency list <strong>adj[][]</strong>, find the number of strongly connected components (SCCs) in the graph.</span></p><p><span>A strongly connected component is a maximal set of vertices in which every vertex is reachable from every other vertex in the same set.</span></p><p><strong><span>Examples:</span></strong></p><pre><span><strong>Input:</strong><span> adj[][] = [[1], [2], [0, 3], [4], [3, 5], []]<br></span><span><span><strong>Output:</strong> 3<br></span></span><strong>Explanation</strong><span><span>: The strongly connected components are: {0, 1, 2}, {3, 4} and {5}. Therefore, the total number of SCCs is 3.
 </span></span></span><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/933448/Web/Other/blobid1_1788521575.png" alt="" width="302" height="167"></pre><pre><span><strong>Input: </strong><span>adj[][] = [[1], [2], [0]]</span><strong><br></strong><strong>Output: </strong>1
<strong>Explanation</strong>: All of the nodes are connected to each other. So, there&#39;s only one SCC.<br><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/933448/Web/Other/blobid2_1788521621.jpg" alt="" width="238" height="158"></span></pre><p><strong>Constraints:</strong></p><span>1 ≤ adj.size() ≤ <span>10<sup>5</sup></span><br></span><span>0 ≤ adj[i][j] &lt; adj.size()<br></span><p><strong>Expected Complexities:</strong></p><ul><li>Time Complexity: O(V + E)</li><li>Auxiliary Space: O(V + E)</li></ul></div>
