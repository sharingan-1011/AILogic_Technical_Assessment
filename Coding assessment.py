# Question 2:

def character_replacement(s, k):
    freq_map = [0] * 26
    
    left  = 0
    max_frequency = 0
    
    result = 0
    
    for i in range(len(s)):
        idx = ord(s[i]) - ord('A')
        freq_map[idx] += 1
        
        max_frequency = max(max_frequency, freq_map[idx])
        
        window = i-left+1
        
        if window - max_frequency > k:
            j = ord(s[left]) - ord('A')
            freq_map[j] -= 1
            left += 1
        
        else:
            result = max(result, window)
            
    return result
    
    
# print(character_replacement('ABAB', 2))
# print(character_replacement('AABABBA', 1))


#-------------------------------------------------------------------------------

#Question Number: 3

def subarray_sum(nums, k):
    hashmap = {0: 1}
    count = 0
    sum_pre = 0
    
    for i in range(len(nums)):
        sum_pre += nums[i]
        
        target = sum_pre - k
        if target in hashmap:
            count += hashmap[target]
        
        if sum_pre in hashmap:
            hashmap[sum_pre] += 1
        else:
            hashmap[sum_pre] = 1
            
    return count
    
# print(subarray_sum([1,2,3], 3))