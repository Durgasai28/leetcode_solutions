class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n=nums.length;
        int ans[]=new int[n];

        for(int i=0;i<n;i++){
            int j=(i+1)%n;
            int mx=nums[i];
            while (j!=i){
                if (mx<nums[j]){
                    ans[i]=nums[j];
                    break;
                }
                j=(j+1)%n;
            }
            if (j==i)
                ans[i]=-1;
        }
        return ans;
    }
}