#include <iostream> 
#include <cstdlib> // for rand() and srand()
#include <ctime> // For time

using namespace std;

//Function to get the computers choice
char getComputerChoice(){
    srand(time(0)); // seed for random number generation
    int random = rand() % 3; // Random number between 0 and 2
    switch (random){
        case 0: return 'R' ; // Rock
        case 1: return 'P' ; //Paper
        case 2: return 'S' ; //Scissors
        default: return 'R';   
         }
}

//Function to get the players choice
char getPlayerChoice() {
    char choice;
    cout << "Enter your choice (R for Rock, P for Paper, S for Scissors): ";
    cin >> choice;
    choice = toupper(choice); // convert to upper case for consistency
    return choice;
}
//Function to determin the winner
void determineWinner(char player, char computer){
    if (player == computer){
        cout << "Its a tie" << endl;
    }
    else if ((player == 'R' && computer == 'S') || (player == 'P' && computer == 'R') || (player == 'S' && computer == 'P')){
        cout << "You win" << endl;
    }
    else {
        cout << "Computer wins!" << endl;
    }
}

int main(){
    char playerChoice = getPlayerChoice();
    char computerChoice = getComputerChoice();

    cout << "Computer chose: " << (computerChoice == 'R' ? "Rock" : (computerChoice == 'P' ? "Paper" : "Scissors")) << endl;

    determineWinner(playerChoice,computerChoice);

    return 0;
}