// We use std:bitset for this can represent an integer using a fixed number of bitset
#include <bitset>
#include <iostream>
using namespace std;


bool interlockable(unsigned long long a, unsigned long long b)
{
    // Numbers can be interlocked if their binary representations have no 1's in the same place
    // comparison is essentially made by bit position

    bitset<64> bin_a(a);
    bitset<64> bin_b(b);
    return (bin_a & bin_b).none();

       
}

bool interlockable(unsigned long long a, unsigned long long b)
{
    // a & b keeps a 1 only where BOTH numbers have a 1.
    // If nothing is left, they have no 1's in the same place.
    return (a & b) == 0;
}


int main()
{
    int decimalNumber = 10;
    bitset<8> binaryRepresentation(decimalNumber);

    cout << "Binary representation: "
        << binaryRepresentation << endl;

    unsigned long long a = 10;  // 00001010
    unsigned long long b = 5;   // 00000101
    unsigned long long c = 6;   // 00000110

    bitset<64> bin_a(a);
    bitset<64> bin_b(b);
    cout << (bin_a & bin_b) << endl;

    cout << bitset<8>(a) << " and " << bitset<8>(b) << ": "
         << (interlockable(a, b) ? "interlockable" : "not interlockable") << endl;


    return 0;
}
