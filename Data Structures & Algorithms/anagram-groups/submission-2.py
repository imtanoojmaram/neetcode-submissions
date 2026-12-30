class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # we already worked with anagram earlier and we know we repeatedly search for elements between strings. so we used hashmap strategy. if we use that here we also need to sort the strings, we get complexity of O(m log n) so we need a better solution 
        # better solution is to use frequency map as the key and ofcourse use the hashmap to carry the list for grouping

        output_dict = {}

        if len(strs) == 0:
            return output_array.append([""])
        
        for s in strs:
            freq_map = [0] * 26
            for letter in s:
                freq_map[ord(letter) - ord('a')] += 1
            if output_dict.get(tuple(freq_map)):
                output_dict[tuple(freq_map)].append(s)
            else:
                output_dict[tuple(freq_map)] = [s]

        return list(output_dict.values())


        

        # learnings
        # 1. nested data structures  - using lists as value sinside hash maps
        # 2. anywhere you deal with strings and membership+frequency give a thought about the 'frequency map'
        # 3. utilizing tricks like frequency map - add this to your toolkit
        # 4. Python's built-in ord() function to convert a lowercase letter into its alphabetical position or ASCII code.
        # 5. a dictionary key cannot be a list in Python - Convert the list into a tuple first. Tuples are immutable and hashable
        




