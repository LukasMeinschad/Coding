#include <iostream>
#include <string>
#include <vector>

// =====================================================================
//  The const keyword in C++
//  Rule of thumb: const = "I promise not to change this".
//  The compiler enforces the promise, and readers of the code can rely on it.
//
//  Use const:
//    - for values that should never change after initialization
//    - for function parameters passed by reference that you only read
//    - for member functions that do not modify the object (getters)
//  Don't use const:
//    - when the value has to change (counters, setters, loop variables...)
//    - on by-value return types (const int Foo()) - it is pointless
//    - on by-value parameters in declarations (void f(const int x)) - the
//      caller does not care, because it is a copy anyway
// =====================================================================

class Entity
{
private:
    int m_X = 0, m_Y = 0;
    std::string m_Name = "Entity";

    // mutable members CAN be changed even inside const member functions.
    // Use it only for things that are not part of the "logical" state
    // of the object, e.g. a debug counter, a cache or a mutex.
    mutable int m_GetterCalls = 0;

public:
    // Here the const keyword is used to indicate that the function does not modify the state of the object
    int GetX() const
    {
        m_GetterCalls++; // allowed, because m_GetterCalls is mutable
        // m_X = 5;      // This would cause a compilation error
        return m_X;
    }

    int GetY() const { return m_Y; }

    // here i cannot use the const keyword because this function modifies the state of the object
    void SetX(int x)
    {
        m_X = x;
    }

    // Return a const reference: the caller can read the string without
    // copying it, but cannot modify our member through it.
    const std::string &GetName() const { return m_Name; }

    int GetterCalls() const { return m_GetterCalls; }
};

// ---------------------------------------------------------------------
// const with function parameters
// ---------------------------------------------------------------------

// GOOD: pass big objects by const reference.
// - no copy is made (fast)
// - the function promises not to modify the caller's object
// - const& also accepts temporaries, e.g. PrintEntity(Entity());
void PrintEntity(const Entity &e)
{
    // Only const member functions can be called on a const object/reference
    std::cout << "Entity(" << e.GetX() << ", " << e.GetY() << ")" << std::endl;
    // e.SetX(10); // This would cause a compilation error: SetX is not const
}

// NO const here: the function's job is to modify the object
void MoveEntity(Entity &e, int dx)
{
    e.SetX(e.GetX() + dx);
}

// Small types like int, double, char: just pass by value, no const needed.
// The function gets a copy, so the caller's variable is safe anyway.
int Square(int x)
{
    return x * x;
}

// const reference with a container: read only, no copy of the whole vector
int Sum(const std::vector<int> &numbers)
{
    int sum = 0; // NOT const: we change it in the loop
    // const auto& : read each element without copying it
    for (const auto &n : numbers)
        sum += n;
    // numbers.push_back(1); // This would cause a compilation error
    return sum;
}

int main()
{
    // -----------------------------------------------------------------
    // 1. const variables
    // -----------------------------------------------------------------
    int a = 5;
    const int b = 10;
    // we can change the integer
    a = 2;
    // we cannot change the constant integer!
    // b = 20; // This would cause a compilation error

    std::cout << "a: " << a << std::endl;
    std::cout << "b: " << b << std::endl;

    // A const must be initialized when it is declared
    // const int x; // This would cause a compilation error

    // -----------------------------------------------------------------
    // 2. const and pointers
    //    Trick: read the declaration from right to left
    //      const int*        -> pointer to an int that is const
    //      int* const        -> const pointer to an int
    //      const int* const  -> const pointer to a const int
    // -----------------------------------------------------------------
    int *c = new int; // pointer to an integer on the heap
    *c = 2;           // we can change the value
    int *cOld = c;
    c = &a; // and we can change the pointer itself to point somewhere else
    delete cOld; // (free the heap int first, otherwise it leaks)

    // If we now add const
    const int *d = new int(1); // pointer to a constant integer on the heap
    // We cannot change the value of the constant integer through the pointer
    // *d = 3; // This would cause a compilation error
    std::cout << "*d: " << *d << std::endl;
    delete d;
    // But we can change the pointer itself to point to another integer
    d = &b; // This is allowed
    d = &a; // also allowed: a is not const, but we can't change it THROUGH d
    std::cout << "*d now: " << *d << std::endl;

    // Note: int const* d is exactly the same as const int* d.
    // What matters is whether const is left or right of the *.

    // Another way is the following
    int *const e = new int; // constant pointer to an integer on the heap
    *e = 4;                 // We can change the value of the integer through the pointer
    std::cout << "*e: " << *e << std::endl;
    // But we cannot change the pointer itself to point to another integer
    // e = &a; // This would cause a compilation error
    delete e; // deleting is fine, the pointer itself is not changed

    // And both combined: nothing can be changed
    const int *const f = &b;
    // *f = 1; // compilation error: the value is const
    // f = &a; // compilation error: the pointer is const
    std::cout << "*f: " << *f << std::endl;

    // -----------------------------------------------------------------
    // 3. const references
    // -----------------------------------------------------------------
    int value = 42;
    const int &ref = value; // read-only alias to value
    // ref = 7;             // This would cause a compilation error
    value = 7; // but the original can still be changed, ref sees it
    std::cout << "ref: " << ref << std::endl;

    // -----------------------------------------------------------------
    // 4. const objects and const member functions
    // -----------------------------------------------------------------
    Entity entity;
    entity.SetX(3);        // fine: entity is not const
    MoveEntity(entity, 2); // fine: MoveEntity needs a non-const reference
    PrintEntity(entity);   // fine: a non-const object can be passed as const&

    const Entity constEntity;
    std::cout << "constEntity x: " << constEntity.GetX() << std::endl; // GetX is const -> ok
    // constEntity.SetX(5);      // compilation error: SetX is not const
    // MoveEntity(constEntity, 1); // compilation error: needs a non-const Entity&
    PrintEntity(constEntity); // fine

    // const reference return: read without copying
    const std::string &name = entity.GetName();
    std::cout << "name: " << name << std::endl;
    // entity.GetName() = "x"; // compilation error: returns a const&

    // mutable member changed inside the const GetX()
    std::cout << "GetX was called " << entity.GetterCalls() << " times on entity" << std::endl;

    // -----------------------------------------------------------------
    // 5. Other functions
    // -----------------------------------------------------------------
    std::vector<int> numbers = {1, 2, 3, 4};
    std::cout << "Sum: " << Sum(numbers) << std::endl;
    std::cout << "Square(b): " << Square(b) << std::endl;

    // -----------------------------------------------------------------
    // 6. constexpr: a "stronger" const
    //    const     -> cannot change, but the value can be known only at runtime
    //    constexpr -> must be known at compile time (array sizes, templates...)
    // -----------------------------------------------------------------
    const int runtimeConst = a * 2; // fine: a is only known at runtime
    constexpr int arraySize = 3;    // known at compile time
    // constexpr int bad = a * 2;   // compilation error: a is not a compile-time value
    int arr[arraySize] = {1, 2, 3};
    std::cout << "runtimeConst: " << runtimeConst << ", arr[2]: " << arr[2] << std::endl;

    return 0;
}
