#include <iostream>
using namespace std;

//Function to add two numbers
int add(int a, int b){
    return a + b;
}
//Function to multiply two numbers
int multiply(int a , int b){
    return a * b;
}

//Function to display the result
void displayResult(int result){
    cout << "The result is: " << result << endl;
}

int main(){
    int num1 = 5; int num2 = 10;
    //call the add function and display the result
    int sum = add(num1, num2);
    displayResult(sum);

    // call the multiply function and display the result
    int product = multiply(num1, num2);
    displayResult(product);
    
    return 0;
}