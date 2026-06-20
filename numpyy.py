# # # # import numpy as np
# # # # print(np.array([1,2,3,4]))


# # # import numpy as np

# # # # array
# # # # zero
# # # arr=np.array([15])
# # # print(arr)

# # # # 1d
# # # arr=np.array([[1,2,3,4]])
# # # print(arr)

# # # # 2d
# # # arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
# # # print(arr)
# # # 12
# # # print(np.array([[1,2,3],[4,5,6]]))

# # # # ones
# # # arr=np.ones(10)
# # # print(arr)

# # # # zeros
# # # arr=np.zeros(5)
# # # print(arr)

# # # # arange
# # # arr=np.arange(10)
# # # print(arr)

# # # arr=np.arange(5,15)
# # # print(arr)


# # # import numpy as np
# # # arr=np.random.rand(5)
# # # print(arr)

# # # arr=np.random.randn(10)
# # # print(arr)

# # # arr=np.random.randint(5,15,5)
# # # print(arr)

# # import numpy as np
# # # arr=np.array([1,2,3,4,5])
# # # print(arr)

# # arr=np.array([[1,2,3],[4,5,6]])
# # print(arr)

# # # print(arr.shape)
# # # print(arr.size)
# # # print(arr.dtype)

# # print(arr.sum())
# # print(arr.min())
# # print(arr.max())

# # # arr1=np.sum(arr,axis=0)
# # # print(arr1)

# # arr1=np.sum(sum,axis=1)
# # print(arr1)

# # print(arr.mean())
# # print(arr.std())
# # print(arr.argmin())
# # print(arr.argmax())


# import numpy as np
# # arr=np.arange(1,20)
# # print(arr)
# # print(arr[4])
# # print(arr[3:])
# # print(arr[:8])
# # print(arr[5:9])

# # arr=np.arange(1,31)
# # print(arr)
# # print(print(arr.reshape(5,6)))

# arr=np.arange(1,17).reshape(4,4)
# print(arr)
# # print(arr[0])
# # print(arr[3])

# print(arr[0:2])
# print(arr[1:3])
# print(arr[0:2,1:3])

# import numpy as np
# arr=np.arange(11,21)
# range(11,21)
# print(arr)
# b=arr%2==0
# print(b)
# arr=arr[b]
# print(arr)

# import numpy as np
# arr1=np.array([1,2,3,4,])
# arr2=np.array([5,6,7,8])
# print(arr1+arr2)
# print(arr1-arr2)
# print(arr1*arr2)
# print(arr1/arr2)
# print(arr1//arr2)

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,])
# x=arr.copy()
# print(x)

# arr[0]=10
# print(arr)
# print(x)

# arr=np.array([1,2,3,4,5,6,7,8])
# x=arr.view()
# print(x)
# arr[0]=11
# print(arr)
# print(x)

# stackin in array
import numpy as np
# arr1=np.array([1,2,3,4])
# arr2=([5,6,7,8])

# arr=np.stack((arr1,arr2),axis=0)
# print(arr)

# a=np.hstack((arr1,arr2))
# print(a)

# b=np.vstack((arr1,arr2))
# print(b)

# concatenate array
# arr1=np.array([[1,2],[3,4]])
# arr2=np.array([[5,6],[7,8]])
# arr=np.concatenate((arr1,arr2),axis=1)
# print(arr)

# splitting array
# arr=np.array([1,2,3,4,5,6])
# n=np.array_split(arr,4)
# print(n)

# arr=np.array([[1,2],[3,4],[5,6],[7,8]])
# n=np.array_split(arr,3)
# print(n)

# arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
# n=np.array_split(arr,3,axis=1)
# print(n)

# arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
# n=np.hsplit(arr,3)
# print(n)

# arr=np.array([1,2,3,4,5,6,4,4,4,])
# x=np.where(arr==4)
# print(x)

# arr=np.array([1,2,3,4,5,6,4,4,4,])
# a=np.where(arr%2==1)
# print(a)

# arr=np.array([1,2,3,4,5,6,4,4,4,])
# a=np.where(arr%2==0)
# print(a)

# arr=np.array([6,7,8,9,5,2])
# x=np.searchsorted(arr,7)
# print(x)

# arr=np.array([6,7,4,3,2])
# print(np.sort(arr))
# x=np.searchsorted(arr,7)
# print(x)

arr=np.array([3,2,0,1])
print(np.sort(arr))

arr1=np.array(["hello","ava","python"])
print(np.sort(arr1))