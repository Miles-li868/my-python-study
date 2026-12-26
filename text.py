msg = "w我学会运行Python了"
print(msg)

score = 75
if score >=60:
    print("及格")
else:print("不及格")

# for循环
nums = [1, 2, 3]
for i in range(3):
    print(i * 2)
    for j in nums:
        print(j)
nums.append(4)
print(nums)
print(nums[0])
nums[1]=5
print(nums)