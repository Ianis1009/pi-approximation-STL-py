#include <iostream>
#include <fstream>
#include <random>
#include <cstdlib>

using namespace std;

#define R 1.0
int main (int argc, char* argv[]) {

    ofstream fout ("puncte.csv");

    int N = 10000;
    if (argc > 1) {
        N = atoi(argv[1]);
    }

    if (N <= 0) {
        cout << "Restrictie: N >0";
        return EXIT_FAILURE;
    }

    mt19937 generator(random_device {} ());
    uniform_real_distribution <double> dist(0.0, 1.0);

    if (!fout) {
        cout << "Eroare CSV!\n";
        return EXIT_FAILURE;
    }

    fout << "x,y,in_circle\n";
    int inCerc = 0;

    auto genereazaPunct = [&] () {
        double x = dist(generator);
        double y = dist(generator);

        bool inInterior = y * y + x * x <= R;
        fout << x <<","<<y<<","<<inInterior << "\n";

        if (inInterior) {
            inCerc++;
        }

    }; 

    for (int index = 0; index < N; index++ ) {
        genereazaPunct();
    }

    double pi = 4.0 * inCerc / N;
    cout << "Puncte generate: " << N << "\n";
    cout << "PI aproximativ: " << pi << "\n";

    return EXIT_SUCCESS;
}