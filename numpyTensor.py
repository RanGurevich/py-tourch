# import torch
# import numpy as np
 
# # convert tensor to numpy 
# # numpy works only on cpu and tensor works on gpu or cpu
# a= torch.ones(5)
# print(a)
# b= a.numpy()
# print(b)

# device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
# x = torch.rand(4, 4).to(device)
 
import torch
import torch_directml

# פקודה זו מגדירה את ה-GPU הזמין ביותר דרך DirectML
device = torch_directml.device()

# דוגמה ליצירת משתנה על ה-GPU
x = torch.tensor([5.0, 5.0]).to(device)
print(f"Running on: {device}")
print(x)

import torch
import torch_directml

device = torch_directml.device()

print(f"using device: {device}")