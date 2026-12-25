class Solution {
    public int numWays(String s) {
        int ones_sum=0,n=s.length(),a;
        for(int i=0;i<n;i++){
            if (s.charAt(i) == '1')
                ones_sum+=1;
        }
        int ans=0,count=0;

        if (ones_sum%3!=0)
            return 0;
        
        if (ones_sum == 0)
            return (int)(((long)(n-1)*(n-2)/2) % 1000000007);

        int ones=ones_sum/3;
        int first=0,second=0;

        for (int i=0;i<n;i++){
            if (s.charAt(i) == '1')
                count++;

            if (count == ones)
                first++;

            if (count == 2*ones)
                second++;
        }
        return (int)((long)first * second % 1000000007);
    }
}