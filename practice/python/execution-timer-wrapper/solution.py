import time


def make_timed(func):
  def dec_func(*args):
    start_time = time.time()
    result = func(*args)
    end_time = time.time()
    return result
  return dec_func
  
@make_timed
def answer():
  return 42


@make_timed
def double(n):
  return n * 2


@make_timed
def add(x, y):
  return x + y


@make_timed
def greet(greeting, name):
  return greeting + name


@make_timed
def pair(a, b):
  return [a, b]


JOBS = {
  "answer": answer,
  "double": double,
  "add": add,
  "greet": greet,
  "pair": pair,
}


def run_timed(job, args=None):
  func = JOBS.get(job)
  
  if func is None:
    raise ValueError(f"Job {func} not found in provided JOBS")
  
  if args is None:
    return func()
  
  if isinstance(args, (tuple, list)):
    return func(*args)
  
  return func(*args)
  
