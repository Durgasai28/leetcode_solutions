class Solution {
    public long maxSum(int[][] grid, int[] limits, int k) {
        PriorityQueue<Integer> pq=new PriorityQueue<>(Collections.reverseOrder());

        for(int i=0;i<grid.length;i++){
            int[] row=grid[i];
            Arrays.sort(row);

            for(int j=0;j<limits[i];j++)
                pq.offer(row[row.length-1-j]);
        }

        long ans=0;
        for(int i=0;i<k;i++)
            ans+=pq.poll();
        
        return ans;
    }
}