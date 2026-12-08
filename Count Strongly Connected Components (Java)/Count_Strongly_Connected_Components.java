class Solution {

    Stack<Integer> stack = new Stack<>();
    boolean[] visited;
    int V = 0;
    int scc_count = 0;

    public int countSCC(ArrayList<ArrayList<Integer>> adj) {
        V = adj.size();
        stack.clear();
        scc_count = 0;
        visited = new boolean[V];

        for (int i = 0; i < V; i++) {
            if (!visited[i]) {
                topoSort(adj, i);
            }
        }

        ArrayList<ArrayList<Integer>> transpose = new ArrayList<>();
        for (int i = 0; i < V; i++) {
            transpose.add(new ArrayList<>());
        }

        for (int u = 0; u < V; u++) {
            for (int v : adj.get(u)) {
                transpose.get(v).add(u);
            }
        }

        visited = new boolean[V];

        while (!stack.isEmpty()) {
            int node = stack.pop();

            if (!visited[node]) {
                scc_count++;
                dfs(transpose, node);
            }
        }

        return scc_count;
    }

    public void dfs(ArrayList<ArrayList<Integer>> adj, int u) {
        visited[u] = true;

        for (int v : adj.get(u)) {
            if (!visited[v]) {
                dfs(adj, v);
            }
        }
    }

    public void topoSort(ArrayList<ArrayList<Integer>> adj, int u) {
        visited[u] = true;

        for (int v : adj.get(u)) {
            if (!visited[v]) {
                topoSort(adj, v);
            }
        }

        stack.push(u);
    }
}