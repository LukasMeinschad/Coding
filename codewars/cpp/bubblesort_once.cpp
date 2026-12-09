#include <vector>
#include <iostream>


std::vector<int> bubbleSortOnce(const std::vector<int> &input)
{
    std::vector<int> result = input; // input is const, so sort a copy
    int n = result.size();
    bool swapped = true;

    while (swapped)
    {
        swapped = false;
        for (int i = 1; i < n; ++i)
        {
            if (result[i - 1] > result[i])
            {
                int temp = result[i - 1];   // manual swap
                result[i - 1] = result[i];
                result[i] = temp;
                swapped = true;
            }
        }
        --n;
    }

    return result;
}



int main() {
    // initialize vector
    std::vector<int> test = {7,5,3,1,2,4,6,8,9};
    std::vector<int> result = bubbleSortOnce(test);

    for (int i = 0; i < test.size(); ++i) {
        std::cout << test[i] <<  ",   " << result[i] << std::endl;
    }

    return 0;
}
