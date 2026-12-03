import time
current_time = time.time()
print(current_time) 


def speed_calc_decorator():
  fast_start_time = time.time()
  fast_function()
  fast_end_time = time.time()
  print(f"fast_function run speed: {fast_end_time - fast_start_time}s\n")
  
  slow_start_time = time.time()
  slow_function
  slow_end_time = time.time()
  print(f"slow_function run speed: {slow_end_time - slow_start_time}s")

def fast_function():
  for i in range(1000000):
    i * i
        

def slow_function():
  for i in range(10000000):
    i * i

speed_calc_decorator()