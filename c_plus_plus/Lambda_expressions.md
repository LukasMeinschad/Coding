# Lambda Expressions in C++

A lambda expression creates an anonymous callable object. This was introduces in C++11 and its a convenient way to define a small function

+ Lambda can capture local variables by value or by reference
+ We can store a lambda in a variable or pass it directly to a function

```cpp
#include <iostream>
int main() {
    auto add = [](int a, int b) { return a + b; }; // lambda expression
    std::cout << "Sum: " << add(5, 10) << std::endl; // Output: Sum: 15
}
```
![alt text](image-7.png)

The capture clause allows a lambda to access eligible local variables from its enclosing scope.

+ `[]` - captures nothing
+ `[=]` - captures all local variables by value
+ `[&]` - captures all local variables by reference
+ `[&a]` - captures variable a by reference


```cpp 
#include <iostream>
using namespace std;

int main() {
    int x = 10;

    // Capture by value
    auto byVal = [x]() mutable { x += 5; cout << "Captured by value: " << x << endl; }; // x is captured by value
    // Capture by reference
    auto byRef = [&x]() { x += 5; cout << "Captured by reference: " << x << endl; }; // x is captured by reference
    byVal();
    byRef();
}
```

+ Capture by value modifies a separate copy of x
+ Capture by reference modifies the original x
+ 

