nums = [10, 20, 30]
nums.append(40)
nums.extend([50,60])
nums.insert(0,5) #insert 5 at index 0, takes O(n) time as it shift every element
nums.pop()               # remove and return the last, O(1)
nums.pop(0)              # remove the first, O(n)
nums.remove(30)          # remove the first match by value, O(n)
print(nums)
arr = sorted(nums)       # returns a new list
print(arr) 
nums[0], nums[-1]        # first, last
nums[1:3]                # slice, creates a NEW list
len(nums), 20 in nums    # `in` on a list is O(n)
           
nums.sort()              # sorts in place, returns None



