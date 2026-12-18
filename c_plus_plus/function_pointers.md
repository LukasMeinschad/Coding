# Function Pointer in C++

In C++, pointers store memory addresses. While pointers are commonly used with variables, they can also store the address of a function. A function pointer allows a programm to call a function indirectly or pass a function as an arugment.

Every function resides in memory and therefore has an address. The name of a function can be used to find the address of the function

```cpp
#include <iostream>
int add(int a, int b) {
    return a + b;
}
int main() {
    add; // This will give the address of the function add
}
```

Key uses are:

+ Calling functions indirectly
+ Passing functions as arguments to other functions
+ Implementing callback functions
+ Creating function tables

![](image-6.png)


```cpp
#include <iostream>
int multiply(int a, int b) {
    return a * b;
}
int main() {
    int (*funcPtr)(int, int); // define a function pointer
    funcPtr = multiply; // assign the address of multiply to funcPtr

    int product = funcPtr(5, 10); // call multiply indirectly using funcPtr
    std::cout << "Product: " << product << std::endl; // Output: Product: 50
}
```

this can now be for example used to pass a function pointer as an argument to another function, which allows for dynamic behaviour

```cpp 
#include <iostream>
using namespace std;

const int a = 15;
const int b = 2;

int multiply() {
    return a * b;
}

void print(int (*funcPtr)()) { // function pointer as parameter
    cout << "Result: " << funcPtr() << endl; // call the function indirectly
}

int main() {
    print(multiply); // pass the function pointer to print
    return 0;
}
```
