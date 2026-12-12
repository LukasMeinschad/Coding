#include <cstdint>
#include <iostream>
// cstdint is provides fixed-with integer types and numeric limit macros
// examples are std::int8_t, std::int16_t and so on 

std::uint32_t hamming_distance(std::uint32_t a, std::uint32_t b) {
    char binary_a[33]; // 32 bits + null terminator
    char binary_b[33];
    std::uint32_t result = 0;

    for (int i = 31; i >= 0; --i) {
        binary_a[31 - i] = ((a >> i) & 1) + '0';
        binary_b[31 - i] = ((b >> i) & 1) + '0';
    }
    binary_a[32] = '\0';
    binary_b[32] = '\0';

    // Loop through the 32 bits (indices 0 to 31)
    for (int i = 0; i < 32; ++i) {
        if (binary_a[i] != binary_b[i]) {
            ++result;         }
    }

    return result; 
}



int main() { 
    std::uint8_t byte_val = 255; // always one byte
    std::uint32_t standard_id = -42000; // always 4 bytes 
    std::uint64_t big_number = 10000000000; // Always 8 bytes 
    
    std::uint32_t a = 25;
    std::uint32_t b = 30;


    std::cout << "Size of int32_t: " << sizeof(standard_id) << " bytes\n";
    std::cout << "Size of int8_t: " << sizeof(byte_val) << " bytes\n";
    std::cout << "Size of int64_t: " << sizeof(big_number) << "bytes\n";
    
    hamming_distance(a, b);
    return 0;
}
