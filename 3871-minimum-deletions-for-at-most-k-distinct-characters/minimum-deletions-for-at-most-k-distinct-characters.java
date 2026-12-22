class Solution {
    public int minDeletion(String s, int k) {
        int[] freq = new int[26];
        for (char ch : s.toCharArray()) {
            freq[ch - 'a']++;
        }
        int distinct = 0;
        for (int f : freq) {
            if (f > 0) {
                distinct++;
            }
        }
        Arrays.sort(freq);
        int count = 0;
        for (int f : freq) {
            if (distinct <= k) {
                break;
            }
            if (f > 0) {
                count += f;
                distinct--;
            }
        }
        return count; 
    }
}