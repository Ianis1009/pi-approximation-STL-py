# Estimating π with the Monte Carlo Method

## Overview

This project estimates π by randomly generating points inside a unit square and checking which points fall inside a quarter circle.

The approximation is calculated using:

**π ≈ 4 × (points inside the quarter circle) / (total number of points)**

## Technologies

- **C++ / STL** – generates random points using `mt19937` and `uniform_real_distribution`.
- **CSV** – stores each point's `x`, `y` coordinates and whether it is inside the quarter circle.
- **Python** – reads the `CSV` file and creates plots using `csv`, `math`, and `matplotlib`.
- **Makefile** – compiles and runs the `C++` and `Python` programs.

## Running the Project

```bash
make 1000
make 10000
make 100000
make 200000
make 1000000
```

Each command generates the requested number of points and saves a plot in the `plots/` directory.

## Results

Green points are inside the quarter circle; red points are outside it. The black curve represents the quarter-circle boundary.

### 1,000 points

![π approximation with 1,000 points](plots/aproximare_pi_step_1000.png)

With fewer points, random variation is more noticeable, so the estimate can be less accurate.

### 10,000 points

![π approximation with 10,000 points](plots/aproximare_pi_step_10000.png)

The points cover the area more densely, and the estimate may get closer to π.

### 100,000 points

![π approximation with 100,000 points](plots/aproximare_pi_step_100000.png)

The denser distribution makes the quarter-circle shape more visible.

### 200,000 points

![π approximation with 200,000 points](plots/aproximare_pi_step_200000.png)

Using more points generally reduces random fluctuations in the estimate.

### 1,000,000 points

![π approximation with 1,000,000 points](plots/aproximare_pi_step_1000000.png)

The large sample provides a denser visualization and will often produce a more accurate estimate.

## Conclusion

As the number of randomly generated points increases, the estimate of π generally becomes more stable and tends to approach its true value. However, accuracy is not guaranteed to improve with every individual run because the points are random.
