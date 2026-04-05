import torch
import torch_directml
import time

# גודל מטריצה שיכריח את ה-CPU להזיע
N = 12000 
device_gpu = torch_directml.device(1) # ה-6750 XT שלך
device_cpu = torch.device("cpu")

def benchmark(device, name):
    # יצירת מטריצות
    a = torch.randn(N, N).to(device)
    b = torch.randn(N, N).to(device)
    
    # חימום
    _ = torch.matmul(a, b)
    if "privateuseone" in str(device):
        _ = a[0,0].cpu() # סנכרון ל-GPU
        
    start = time.time()
    # ביצוע כפל מטריצות ענקי
    res = torch.matmul(a, b)
    
    # הבטחה שהחישוב הסתיים באמת
    _ = res[0,0].cpu() 
    
    end = time.time()
    print(f"⏱️ {name} Time: {end - start:.4f} seconds")
    return end - start

print(f"--- Pure Performance Test (Matrix Size: {N}x{N}) ---")
gpu_time = benchmark(device_gpu, "AMD 6750 XT")
cpu_time = benchmark(device_cpu, "CPU")

print(f"\n🚀 The GPU is {cpu_time/gpu_time:.2f}x faster than the CPU!")