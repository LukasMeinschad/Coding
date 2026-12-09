#include <vector> 
#include <string>
#include <iostream>

std::vector<std::vector<std::string>> matrixSquareUp(int b)
{
    // Create a b x b matrix pre-filled with "x"
    std::vector<std::vector<std::string>> matrix(b, std::vector<std::string>(b, "x"));

    for (int row = 0; row < b; ++row) {
        int val = 1;
        // Fill from the rightmost column moving left
        for (int col = b - 1; col >= b - 1 - row; --col) {
            matrix[row][col] = std::to_string(val++);
        }
    }

    return matrix;
}


int main() 
{
    int b = 3;
    auto result = matrixSquareUp(b);

    for (int i=0; i < b; ++i) {
        for (int j = 0; j < b; ++j){
            std::cout << result[i][j] << " ";
        }
        std::cout << "\n";
    }

    return 0;
}
