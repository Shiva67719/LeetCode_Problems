class Solution {
    public String toHex(int num) {
        if (num == 0) {
            return "0";
        }
        String hex = "0123456789abcdef";
        StringBuilder res = new StringBuilder();
        while (num != 0) {
            int digit = num & 15;
            res.append(hex.charAt(digit));
            num = num >>> 4;
        }
        return res.reverse().toString();
    }
}