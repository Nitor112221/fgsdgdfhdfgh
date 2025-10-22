#include <iostream>

unsigned int read_out_of_bounds() {
    int arr[5] = { 1, 2, 3, 4, 5 };
    return arr[10];
}

int main() {
    for (int i = 0; i < 1; ++i) {
        std::cout << read_out_of_bounds() << " ";
    }
    return 0;
}
