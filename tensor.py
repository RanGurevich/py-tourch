import torch

# # create empty tensor
# x= torch.empty(2,3,5)
# print(x)

# # zero tensor
# y= torch.zeros(2)
# print(y)

# # one tensor
# z= torch.ones(2)
# print(z)
# print(z.dtype)

# #tensor with type
# a= torch.ones(2, dtype= torch.int)
# print(a)
# print(a.dtype)
# print(f"size: {a.size()}")

# #tensor with list
# b= torch.tensor([1,2,3])
# print(b)

#tensor with random numbers
# c= torch.rand(2,3)
# print(c)

# #adding tensors
# a= torch.tensor([1,1,1])
# b= torch.tensor([2,2,2])
# print(f"adding tensors {a} to {b} {a+b}")

# #can also type 
# a= torch.add(a,b)
# print(a)

# #torch clising
# x = torch.rand(5,3)
# print(x)
# print(x[2, 2:])

# # getting the full tensor value
# x = x[1,1].item()
# print(x)

# #view tensor
# x = torch.rand(4,4)
# print(x)
# x = x.view(1,16)
# print(f"view tensor: {x}")

#view tensor with list
x = torch.tensor([[1, 2, 3, 4],
                  [5, 6, 7, 8]])

print(x.shape)

y = x.view([2,2,2])

print(y.shape)
print(y)
