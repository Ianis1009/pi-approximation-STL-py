
.DEFAULT_GOAL := run

CXX = g++
CXXFLAGS = -std=c++17 -Wall

N ?= 10000

.PHONY: run clean

run: genereaza
	./genereaza $(N)
	python deseneaza.py $(N)

genereaza: genereaza.cpp
	$(CXX) $(CXXFLAGS) genereaza.cpp -o genereaza

%:
	$(MAKE) run N=$@

clean:
	rm -f genereaza puncte.csv aproximare_pi_step_*.png
