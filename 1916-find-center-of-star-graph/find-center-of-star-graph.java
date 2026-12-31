class Solution {
    public int findCenter(int[][] edges) {
        HashMap<Integer,ArrayList<Integer>> graph=new HashMap<>();
        int n=edges.length, m=edges[0].length;

        for(int[] edge:edges){
            int sta=edge[0];
            int end=edge[1];

            graph.putIfAbsent(sta,new ArrayList<>());
            graph.putIfAbsent(end,new ArrayList<>());

            graph.get(sta).add(end);
            graph.get(end).add(sta);
        }
        int ans=0,max=-1;

        for(HashMap.Entry<Integer,ArrayList<Integer>> entry : graph.entrySet()){
            int key=entry.getKey();
            ArrayList<Integer> neig=entry.getValue();

            if(max < neig.size()){
                ans=key;
                max=neig.size();
            }
        }
        return ans;
    }
}