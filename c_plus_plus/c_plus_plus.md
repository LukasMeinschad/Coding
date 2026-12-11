# Introduction

C++ is a compiled language. For a program to run, its source text has to be processed by a compiler, producing object files, which are combined by a linker yielding an executable program.

![alt text](image.png)

The **ISO C++ standard** defines two kinds of entities:
  
+ Core language features, such as types, expressions, statements, and functions.
+ The standard library, which provides a rich set of functions and classes for performing common tasks, such as input/output, string manipulation, and data structures.

> C++ is statically typed language. That is, the type of every entity (e.g., variable, function) is known at compile time. This allows the compiler to catch type errors early in the development process, leading to more robust and efficient code.

## Hello World 

Minimal C++ program:

```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!" << std::endl;
    return 0;
}
```
The `int` value returned by `main` is used as the exit status of the program. A return value of 0 indicates that the program executed successfully, while a non-zero value indicates an error or abnormal termination.

The line `#include <iostream>` is a preprocessor directive that tells the compiler to include the contents of the iostream header file, which provides facilities for input and output operations.

The operator `<<` writes its second argument onto its first. This means `Hello, World!` is written to the standard output stream `std::cout`. The `std::endl` manipulator inserts a newline character and flushes the output buffer.

> Essentially all executable code is placed in functions and called directly or indirectly from `main`.

```cpp
#include <iostream>
using namespace std; // makes names from std visible without the std:: prefix

double square(double x) 
{
    return x * x;
}
void print_square(double x) 
{
    cout << "The square of " << x << " is " << square(x) << endl;
}

int main() 
{
    print_square(5.0);
    return 0;
}
```

## Functions

A function declaration gives the name of the function, the type of the value and the number of arguments must be supplied in a call

```cpp
Elem* next_elem(); // no arugment, return pointer to Elem
void exit(int); // takes an int, returns nothing
double square(double x); // takes a double, returns a double
```

The type of a function consists of a return type and the arugment types. For class member functions, the name of the class is also part of the function type:

```cpp
double get(const vector<double>& vec, int index); // takes a reference to a vector of doubles and an int, returns a double
```

If two functions are defined with the same name, but with different arugment types, the compiler will choose the most appropriate function to invoke for each call. For example:

```cpp
void print(int);
void print(double);
void print(string);

void user()
{
    print(42); // calls print(int)
    print(3.14); // calls print(double)
    print("Hello"); // calls print(string)
}
```

### Types, Variables and Arithmetic

Every name and every expression has a type that determines the operations that may be performed on it. The declaration is a statment that introduces a name and its type:

+ A **type** defines a set of possible values and set of operations
+ An **object** is some memory that holds a value of some type
+ A **value** is a set of bits that represents a particular instance of a type
+ A **variable** is a named object that can hold a value of a particular type


![alt text](image-1.png)


> The size of a type is implementation defined and can be determined using the `sizeof` operator. 

![alt text](image-2.png)


C++ offers a variety of notations for expressing initialization such as the `=` operator, the constructor syntax, and the uniform initialization syntax using braces `{}`. For example:

```cpp
int x = 5; // copy initialization
int y(10); // direct initialization
int z{15}; // uniform initialization (C++11 and later)
```

When defining a variable sometimes you do not need to state its type explcilty when it can be deduced from the initializer. This is done using the `auto` keyword:

```cpp
auto a = 42; // a is deduced to be of type int
auto b = 3.14; // b is deduced to be of type double
auto c = "Hello"; // c is deduced to be of type const char*
```

In addition to the conventional arithmetic and logical operators, C++ offers more specific operations for modifying a variable:

+ $x+=y$ is equivalent to $x=x+y$
+ $x-=y$ is equivalent to $x=x-y$
+ $++x$ is equivalent to $x=x+1$
+ $--x$ is equivalent to $x=x-1$
+ $x*=y$ is equivalent to $x=x*y$
+ $x/=y$ is equivalent to $x=x/y$
+ $x\%=y$ is equivalent to $x=x\%y$ (for integer types)

### Scope and Lifetime

A declaration introduces its name into a scope:

+ **Local scope** is declared in a function or lambda expression. Its scope extends from its point of declaration to the end of the block in which it is declared. Its lifetime begins when the block is entered and ends when the block is exited.
+ **Class scope** is declared in a class definition. Its scope extends from its point of declaration to the end of the class definition. Its lifetime begins when an object of the class is created and ends when the object is destroyed.
+ **Namespace scope** is declared in a namespace. Its scope extends from its point of declaration to the end of the namespace definition. Its lifetime begins when the program starts and ends when the program terminates.

> A name not declared inside any other construct is a global name. Its scope is the entire program and its lifetime is the entire execution of the program.

```cpp
#include <iostream>
#include <vector>
#include <string>

using namespace std;

vector<int> global_vector; // global variable, lifetime is the entire execution of the program

struct Record {
    int id; // member variable, lifetime is the lifetime of the Record object
    string name; // member variable, lifetime is the lifetime of the Record object
};

void fct(int x) { // x is a local variable, lifetime is the duration of the function call
    int y = x + 1; // y is a local variable, lifetime is the duration of the function call
    cout << "y: " << y << endl;
} // x and y go out of scope and are destroyed here

```

An object must be constructed before it is used and will be destroyed when it goes out of scope. An object generated by `new` will remain alive until it is destroyed by `delete`. An object generated by `new[]` will remain alive until it is destroyed by `delete[]``

### Constants

C++ provides two notions of immutability:

+ `const` means "I promise not to change this value". It can be applied to variables, function parameters, and member functions. For example:

```cpp
const int x = 42; // x is a constant integer
void print(const string& str) { // str is a constant reference to a string
```

+ `constexpr` means "this value can be computed at compile time". It can be applied to variables, functions, and constructors. For example:

```cpp
constexpr int square(int x) { // square is a constexpr function
    return x * x;
}
constexpr int y = square(5); // y is a constant integer computed at compile time
```

### Pointers, Arrays and References

An array of elements of type `char` can be declared like this

```cpp
char name[20]; // an array of 20 characters
```
Similarly a pointer can be declared like this

```cpp
char* p; // a pointer to a character
```
Here `[]` is the array subscript operator, and `*` is the dereference operator. The type of `name` is "array of 20 characters", while the type of `p` is "pointer to character". The type of an array is not the same as the type of a pointer, even though they can be used in similar ways.

A pointer variable can hold the address of an object of the appropriate type:

```cpp 
char* p = &v[3]; // p points to the fourth element of the array v
char x = *p; // *p is the oject that p points to, so x is the fourth element of the array v
```

The prefix unary `&` means "address of", and the prefix unary `*` means "the object that this pointer points to". The type of `&v[3]` is "pointer to character", which is the same as the type of `p`. The type of `*p` is "character", which is the same as the type of `v[3]`.

![alt text](image-3.png)


Some `for ` and `range-for` statements:

```cpp 
void print()
{
    int v[] = {1, 2, 3, 4, 5};
    for (auto i = 0; i < 5; ++i) { // traditional for loop
        cout << v[i] << " "; // prints the elements of the array v
    }
}

void print_range()
{
    int v[] = {1, 2, 3, 4, 5};
    for (auto x : v) { // range-based for loop
        cout << x << " "; // prints the elements of the array v
    }
}
```
If we didn't want to copy the values from `v` into the variable `x`, we could use a reference instead:

```cpp
void print_range_ref()
{
    int v[] = {1, 2, 3, 4, 5};
    for (auto& x : v) { // range-based for loop with reference
        cout << x << " "; // prints the elements of the array v
    }
}
```

These references are in particular useful for specifying function arguments:

```cpp 
void sort(vector<double>& vec) { // vec is a reference to a vector of doubles
    // sort the vector in place
}
```
We do not copy the vector when we pass it to the function, but rather we pass a reference to the original vector. This allows us to modify the original vector in place, without making a copy of it.

To sum up the declaration operators

```cpp
T a[n]; // a is an array of n elements of type T
T* p; // p is a pointer to an object of type T
T& r; // r is a reference to an object of type T
T f(A); // f is a function that takes an argument of type A and returns a value of type T   
```

We try to ensure that pointers always point to an object, so that dereferencing is valid. When we don't have an object to point to or if we need to represent the notion of "no object", we use the null pointer, which is represented by the literal `nullptr`. For example:

```cpp
double* p = nullptr; // p is a null pointer to a double
Link<Record>* lst = nullptr; // lst is a null pointer to a Link<Record>
```

### Tests

C++ provides a conventional set of statements for expressing selection and looping

```cpp
bool accept()
{
    cout << "Do you want to continue? (y/n): ";
    char answer = 0;
    cin >> answer;

    if (answer == 'y')
        return true;
    return false;
}
```

To match the `<<` operator ("put to") the `>>` operator ("get from") is used for input `cin` is the standard input stream.

`switch` statements test a value against a set of constants. The case constants must be distinct, and if the value tested does not match any of them the `default` is chosen

```cpp
void action()
{
    while (true) {
        cout << "Enter action:\n";  // request action
        string act;
        cin >> act; // read characters into a string
        Point delta {0, 0} // holds a {x,y} pair

        for (char ch: act) {  \\ iterates over all characters in the string
            switch (ch) {
                case "u"; \\ up
                case "n"; \\ north
                    delta.y += 1;
                    break;
                case "d"; \\ down
                case "s"; \\ south
                    delta.y -= 1;
                    break;
                case "l"; \\ left
                case "w"; \\ west
                    delta.x -= 1;
                    break;
                case "r"; \\ right
                case "e"; \\ east
            }

        }
    }
}
```

# User-Defined Types

We call the types considered before __build-in types__. C++ allows us to define our own types, which can be used to model more complex data structures and abstractions. These user-defined types can be created using classes, structs, enums, and typedefs.

## Structures

The first step in building a new type is often to organize the elements into a data structure, this is done using a `struct` declaration

```cpp
struct Vector {
    double x; // x component of the vector
    double y; // y component of the vector
}

// Define the vector via
int main() {
    Vector v1; // declare a variable of type Vector
    v1.x = 3.0; // set the x component
    v1.y = 4.0; // set the y component

    Vector v2 {1.0, 2.0}; // uniform initialization of a Vector

    return 0;
}
```

Another way of defining the Vector would be

```cpp
struct Vector {
    int sz; // number of elements in the vector
    double* elem; // pointer to the first element of the vector
}
// this can then be initialized for example
void vector_init(Vector& v int s) {
    v.elem = new double[s]; // allocate memory for s elements
    v.sz = s; // set the size of the vector
}
```

Here the `new` operator dynamically allocates memory on the heap. Objects allocated on the heap are free of scope and have to be deleted using the `delete` operator to avoid memory leaks. A simple application of the vector would be


```cpp 
double read_and_sum(int s) {
    // reads s integers from cin and return their sum
    Vector v;
    vector_init(v, s); // initialize the vector with size s
    for (int i=0, i!=s, ++i) {
        cin >> v.elem[i]; // read an integer into the vector
    }
    double sum = 0;
    for (int i=0, i!=s, ++i) {
        sum += v.elem[i]; // add the element to the sum
    }
    return sum;
}
```

## Classes

A class is defined to have a set of members, which can be the data, function or type members. The interface is defined by the `public` members, while the implementation and `private`members are only accessible trought that interface. 

```cpp
class Vector {
    public:
        Vector(int s); // constructor
        double& operator[](int i); // access element at index i
        int size() const; // return the size of the vector
    private:
        int sz; // number of elements in the vector
        double* elem; // pointer to the first element of the vector
}
```

![alt text](image-4.png)


A function with the same name as its class is called a __constructor__. It is utilized to initialize the members of the class. A constructor can be defined as follows. There is no fundamental difference between a `struct` and a `class`, except that the default access level for members of a `struct` is `public`, while for a `class` it is `private`. 

## Unions

> A union is a struct in which all members share the same memory location. This means that a union can only hold one of its members at a time, and the size of the union is determined by the size of its largest member.

```cpp
enum Type { str, num}

struct Entry{
    char* name;
    Type t;
    char* s; // valid if t==str
    int i; // valid if t==num
};

void f(Entry*, p) // function that takes a pointer to an Entry
{
    switch (p->t) {
        case str:
            cout << p->s; // access the string member
            break;
        case num:
            cout << p->i; // access the integer member
            break;
    }
}
``` 

The members `s` and `i` can never be used at the same time, meaning their space is useless, this can be solved by using a union:

```cpp
union Value {
    char* s; // valid if t==str
    int i; // valid if t==num
};
``` 

## Enums

In addition to classes, C++ supports a simple form of user-defined types called enumerations, or `enum`s. An enumeration is a set of named integer constants. For example:

```cpp
enum Color { red, green, blue }; // defines an enumeration type Color with three values
Color c = red; // c is a variable of type Color, initialized to red
```
They are therefore used to represent small sets of integer values. Basically making code more readable and maintainable.

# Modularity

> A C++ program consists of many separately developed parts, such as functions, user-defined types, class hierachies, and templates. The key to managing this is to clearly define the interactions between the parts, and to hide the implementation details of each part from the others. This is achieved through the use of header files and source files.

A `declaration` is all thats needed for a function and a type

```cpp
double sqrt(double); // declaration of the sqrt function

class Vector { // declaration of the Vector class
    public:
        Vector(int s); // constructor
        double& operator[](int i); // access element at index i
        int size() const; // return the size of the vector
    private:
        int sz; // number of elements in the vector
        double* elem; // pointer to the first element of the vector
};
```

Key point is that the function bodies are not needed, and defined elsewhere. This allows the compiler to check that the function is called correctly, without needing to know how it is implemented. The implementation of a function or a class is typically placed in a separate source file, which is compiled separately from the rest of the program. The compiler generates an object file for each source file, which contains the machine code for the functions and classes defined in that file.

## Separate compilation

Where user code sees only the delaration of the types and functions used. The definitions are in a separate source file and compiled separately.

``` 
// Vector.h
class Vector {
    public:
        Vector(int s); // constructor
        double& operator[](int i); // access element at index i
        int size() const; // return the size of the vector
    private:
        int sz; // number of elements in the vector
        double* elem; // pointer to the first element of the vector
};
```
```cpp
// user.cpp
#include "Vector.h" // include the header file for the Vector class
#include <cmath> // include the header file for the sqrt function

double sqrt_sum(Vector& v) { // function that takes a reference to a Vector
    double sum = 0;
    for (int i = 0; i < v.size(); ++i) {
        sum += sqrt(v[i]); // call the sqrt function on each element of the vector
    }
    return sum;
}
```

To help the compiler ensure consistency providing the implementation of `Vector` also include the `.h` file providing its interface

```cpp 
// Vector.cpp
#include "Vector.h" // include the header file for the Vector class
Vector::Vector(int s) : sz(s), elem(new double[s]) {} // constructor implementation
double& Vector::operator[](int i) { return elem[i]; } // access element at index i implementation
int Vector::size() const { return sz; } // return the size of the vector implementation
```

![alt text](image-5.png)

## Namespaces

In addition to functions, and classes, and enumerations, `namespaces` are a mechanism for expressing that some declarations belong together, and their names should'nt conflict with names of other parts of the problem

```cpp
namespace My_code{
    class complex{
        public:
            complex(double r, double i) : re(r), im(i) {} // constructor
            double real() const { return re; } // return the real part
            double imag() const { return im; } // return the imaginary part
        private:
            double re; // real part
            double im; // imaginary part
    };
}

int My_code::main() {
    // the main function is defined in the My_code namespace
    complex z {3.0, 4.0}; // create a complex number in the My_code namespace
    auto z2 = sqrt(z);
    std::cout << "z2: " << z2.real() << " + " << z2.imag() << "i" << std::endl;
};

int main() {
    // the main function is defined in the global namespace
    My_code::main(); // call the main function in the My_code namespace
    return 0;
}
```

To gain access to the names in the standard-library namespace `std`, we can use the `using` directive:

```cpp
#include <iostream>
using namespace std; // make names from std visible without the std:: prefix
int main() {
    cout << "Hello, World!" << endl; // use cout and endl without the std:: prefix
    return 0;
}
```

## Error Handling

Is a large and complex topic, and C++ provides several mechanisms for handling errors. The most common mechanism is the use of exceptions, which allow a program to signal an error condition and transfer control to a handler that can deal with the error.

### Exceptions

For example in the `Vector` class what would we do if we try to access an element outside the bounds of the vector? We can throw an exception to signal that an error has occurred:

We can for example define the operator `[]` to throw an exception if the index is out of bounds:

```cpp 
double& Vector::operator[](int i) {
    if (i < 0 || size() <= i) {
        throw out_of_range("Vector::operator[]: index out of range"); // throw an exception
    }
    return elem[i]; // return the element at index i
}
```

A function that should never throw an exception can be declared with the `noexcept` specifier.

```cpp
vid user(int sz) noexcept { // function that should never throw an exception
    Vector v(sz); // create a vector of size sz
    for (int i = 0; i < sz; ++i) {
        v[i] = i; // initialize the vector with values 0, 1, ..., sz-1
    }
}
``` 

# Classes

The central language feature of C++ is the class. Is a user-defined type provided to represent a concept in the code of a program. A program built out of a well chosen set of classes is far easier to understand and get right than one that builds everything directly in terms of the built-in types.

## Concrete Types

Basic idea of **concrete classes** is that they behave just like built-int tpyes. Example would be a complex number, which should behave somewhat similar to a `double`, but with two components instead of one.

Defining characteristics of concrete type is that its representation is part of its definition. For example a `vector` is one or more pointers to a dynamically allocated array. This allows us to:

+ Place objects of concrete types on the stack
+ Refer to objects directly, without using pointers
+ Initialize object immediatly and completely using a constructor


### An Arithmetic Type

Example is complex:

```cpp
class complex {
    double re, im; // representation: two doubles
public:
    complex(double r, double i) :re{r}, im{i} {} // construct from two doubles
    complex(double r) :re{r}, im{0} {} // construct from one double
    complex() :re{0}, im{0} {} // default constructor

    double real() const { return re; } // return the real part
    double imag() const { return im; } // return the imaginary part
    void real(double d) { re = d; } // set the real part
    void imag(double d) { im = d; } // set the imaginary part

    complex& operator+=(complex z) { re += z.re; im += z.im; return *this; } // add and assign
    complex& operator-=(complex z) { re -= z.re; im -= z.im; return *this; } // subtract and assign
    complex& operator*=(complex z) { re = re * z.re - im * z.im; im = re * z.im + im * z.re; return *this; } // multiply and assign
    complex& operator/=(complex z) { double denom = z.re * z.re + z.im * z.im;
        re = (re * z.re + im * z.im) / denom;
        im = (im * z.re - re * z.im) / denom;
        return *this;
    }
}
```

Simple operations like `+`, `+=`, must be implemented without function calls in the generated machine code. Functions defined in a class are inlined by default (meaning that the compiler will replace the function call with the function body), but this is not guaranteed. To ensure that a function is inlined, we can use the `inline` specifier:

The `const` specifiers on the functions returning the real and imaginary parts indicate that these functions to not modify the object for which they are called.
As many operations do not need access to the representation we can define them as non-member functions:

```cpp
complex operator+(complex a, complex b) { return complex(a.real() + b.real(), a.imag() + b.imag()); } // add two complex numbers
complex operator-(complex a, complex b) { return complex(a.real() - b.real(), a.imag() - b.imag()); } // subtract two complex numbers
complex operator*(complex a, complex b) { return complex(a.real() * b.real() - a.imag() * b.imag(), a.real() * b.imag() + a.imag() * b.real()); } // multiply two complex numbers
complex operator/(complex a, complex b) { double denom = b.real() * b.real() + b.imag() * b.imag(); return complex((a.real() * b.real() + a.imag() * b.imag()) / denom, (a.imag() * b.real() - a.real() * b.imag()) / denom); } // divide two complex numbers
```

Note that user-defined operators ("overloaded operators") should be used cautiously and conventionally. 

### A Container Type

A container is an object holding a collection of elements, so we call `Vector` a container because the type of objects it holds is `double`. A container is a concrete type, and its representation is part of its definition. To carry out proper garbage collection we need to define a destructor, which is a member function with the same name as the class, preceded by a tilde `~`. The destructor is called when an object goes out of scope or is deleted. For example:

```cpp
class Vector {
private:
    double* elem; // pointer to an array of doubles
    int sz;
public:
    Vector(int s) : elem{new double[s]}, sz{s} 
    {
        for (int i = 0; i!=s; ++i) elem[i] = 0; // initialize elements to 0
    }
    ~Vector() { delete[] elem; // destructor free's the memory

    double& operator[](int i);
    int size() const;
}


