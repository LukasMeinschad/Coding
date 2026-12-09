#include <iostream>
using namespace std;

// Smart pointers are objects that manage dynamically allocated memory automatically
// They are provided by the C++ Standard Library and help prevent memory leaks and dangling pointers.
# include <memory>


int main() {
    int* ptr = new int(10);

    std::cout << *ptr << endl;

    // delete ptr; is required to release the memory
    delete ptr;

    // auto_ptr was an early smart pointer that automatically released the memory
    // further one can do ownership transdfer
    std::auto_ptr<int> ptr1(new int(20));
    std::cout << *ptr1 << endl;

    auto_ptr<int> ptr2 = ptr1; // ownership transfer
    std::cout << *ptr2 << endl;

    

    return 0;
}