from mpi4py import MPI
# this top level command performs the initialization under the hood
# the finalize happens at the end of a programm

comm = MPI.COMM_WORLD # all the processes mpiexec started
rank = comm.Get_rank() # my id: 0 .. size-1
size = comm.Get_size() # total number of processes
name = MPI.Get_processor_name()

print(f"Hello world! I am rank {rank} of {size} on {name}")
