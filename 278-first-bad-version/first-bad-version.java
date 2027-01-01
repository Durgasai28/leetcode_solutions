/* The isBadVersion API is defined in the parent class VersionControl.
      boolean isBadVersion(int version); */

public class Solution extends VersionControl {
    public int firstBadVersion(int n) {
        int mid,left=1,right=n;
        int ans=Integer.MAX_VALUE;

        while (left<=right){
            mid=left+ (int)(right-left)/2;
            boolean val=isBadVersion(mid);

            if (val){
                ans=Math.min(ans,mid);
                right=mid-1;
            }
            else{
                left=mid+1;
            }
        }
        return ans;
    }
}