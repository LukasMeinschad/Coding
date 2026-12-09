from mpi4py import MPI 

comm = MPI.COMM_WORLD
size,rank = comm.Get_size(),comm.Get_rank()
print(size,rank)

for i in range(size):
    if rank == i:
        print(f"Hello im Process {rank} out of {size}")



