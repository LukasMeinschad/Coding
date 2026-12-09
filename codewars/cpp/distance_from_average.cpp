#include <vector>
#include <iostream>

std::vector<double> distancesFromAverage(const std::vector<int> &input)
{
    if (input.empty()) {
        return {};
    }

    int n = input.size();
    double sum = 0.0; 
    for (int i = 0; i < n; ++i) {
        sum += input[i];
    }
    
    double mean = sum / n;

    std::vector<double> result;
    result.reserve(n); 

    for (int i = 0; i < n; ++i) {
        result.push_back(mean - input[i]);
    }

    return result;
}

int main() {
    auto distances = distancesFromAverage({55, 95, 62, 36, 48});
    
    for (double d : distances) {
        std::cout << d << " "; // Output: 4.2 -35.8 -2.8 23.2 11.2
    }
    return 0;
}
