class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each string we can have the 26 item frequency map
        # convert to a tuple, use it as the key in the hashmap since its immutable

        str_map = {}
        for word in strs:
            cmap = [0] * 26
            for i in range(len(word)):
                cmap[ord(word[i])-ord('a')] += 1

            cmap_t = tuple(cmap)
            if cmap_t in str_map:
                str_map[cmap_t].append(word)
            else:
                str_map[cmap_t] = [word]
        
        return list(str_map.values())