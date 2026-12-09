#include <iostream>

int solution(int number) 
{
    // given a number we want to return the sum of all multiples of 3 or 5 below the number passed in
    int sum = 0;
    int i = 1;
    while (i < number)
    {
        if (i % 3 == 0 || i % 5 == 0)
        {
            sum += i; // increment sum
        }
        ++i;
    }

    return sum;
}


int main()
{
    std::cout << solution(10) << std::endl;  // 3 + 5 + 6 + 9 = 23
    return 0;
}
