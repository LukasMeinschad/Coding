#include <string>
#include <iostream>

std::string to_camel_case(std::string text) {

    std::string delimiters = "-_";
    std::string result = ""; // Holds the final string
    bool is_first_word = true;

    size_t start = text.find_first_not_of(delimiters,0);
    size_t end = text.find_first_of(delimiters, start);

    while (start != std::string::npos || end != std::string::npos) {
        std::string word = text.substr(start, end - start);

        if (is_first_word) {
            is_first_word = false; // First word's capitalized
        }
        else {
            // Capitalize the first letter of all subsequent words
            word[0] = std::toupper(static_cast<unsigned char>(word[0]));
        }

        result += word; // append the word to the final string
        
        // Update Start and End
        start = text.find_first_not_of(delimiters, end);
        end = text.find_first_of(delimiters, start);
    }
    return result;

}

int main() {
    std::string test = "the-stehl-warrior";
    std::string result = to_camel_case(test);

    std::cout << result << std::endl;
    return 0;
}
