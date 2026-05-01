import math


def gcd_of_list(nums):
    if not nums:
        return 0
    result = nums[0]
    for i in range(1, len(nums)):
        result = math.gcd(result, nums[i])
    return result


def lcm_of_list(nums):
    if not nums:
        return 0
    if 0 in nums:
        return 0
    result = nums[0]
    for i in range(1, len(nums)):
        result = (result * nums[i]) // math.gcd(result, nums[i])
    return result


# Example input code to test
if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers (space separated): ").split()))
    print("GCD of all:", gcd_of_list(nums))
    print("LCM of all:", lcm_of_list(nums))
