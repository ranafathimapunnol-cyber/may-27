nums = [1, 2, 3, 4, 90, 91, 92, 100]

def find_consecutive_groups(nums):
    if not nums:
        return []
    
    groups = []
    current_group = [nums[0]]
    
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:
            current_group.append(nums[i])
        else:
            groups.append(current_group)
            current_group = [nums[i]]
    groups.append(current_group)
    
    return groups

print(find_consecutive_groups(nums))