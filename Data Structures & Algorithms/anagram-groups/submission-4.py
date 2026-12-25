class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1=OrderedDict()
        for i in strs:
            key = str(sorted(i))
            if key in dict1.keys():
                dict1[key].append(i)
            else:
                dict1[key] = [i]

        return list(dict1.values())
        # return dict1.values()
        # print(sorted("abc"))
        # dict1 = {}
        # for word in strs:
        #     key = ''.join(sorted(word))
        #     print(key)
        #     if key not in dict1:
        #         dict1[key] = []
        #     dict1[key].append(word)
        # return list(dict1.values())
        #     # if key not in 







        # print(tuple(sorted(strs[0])))
        # dict1=OrderedDict()

        # for i in range(len(strs)):
        #     key = tuple(sorted(strs[i]))
        #     # print(key)
        #     if key in dict1:
        #         dict1[key].append(strs[i])
        #     else:
        #         dict1[key] = [strs[i]]
        # return list(dict1.values()
