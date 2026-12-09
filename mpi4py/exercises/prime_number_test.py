from mpi4py import MPI 
import numpy as np 
comm = MPI.COMM_WORLD 
size, rank = comm.Get_size(), comm.Get_rank()

N = 2000000111

if rank == 0:
    # tests the numeber 2 
    if N % 2 == 0:
        print("2 is a prime factor")
if rank == 1:
    if N % 3 == 0:
        print("3 is a prime factor")
