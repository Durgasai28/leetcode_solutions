class Solution {
    public String minRemoveToMakeValid(String s) {
        String ans="";
        int i,count=0;

        for (i=0;i<s.length();i++){
            if (s.charAt(i)=='('){
                count++;
            }
            else if (s.charAt(i) == ')'){
                count--;
                if (count<0){
                    count=0;
                    continue;
                }
            }
            ans+=s.charAt(i);
        }
        StringBuilder str=new StringBuilder();

        for (int j=ans.length()-1;j>=0;j--){
            if (ans.charAt(j) == '(' && count>0){
                count--;
                continue;
            }
            str.append(ans.charAt(j));
        }
        
        return str.reverse().toString();
    }
}