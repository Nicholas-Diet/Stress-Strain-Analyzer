# Stress-Strain Curve Analyzer

I built this stress strain analyzer program as my first Python programming project. 
Along the way I used Python Crash Course 3rd edition by: Eric Matthes to understand the base logic.
Using my engineering background I was able to put together the calculation functions then calling them in main().
The test data was pulled from Zenodo.
AI was used to help understand the correct window for the modulus region and converting true stress/strain values to engineering values.

![Stress-strain plot](stress_strain_curve.png)

## Results
Tested on a real A500 steel tensile test and compared to the published values:

| | Mine | Published |
|---|---|---|
| Yield | 371.1 MPa | 371.8 MPa |
| Elastic modulus | 179,953 MPa | 186,627 MPa |

Yield value was within 0.2% and elastic modulus was off probably to the hand picking of the fit region.  

## What went wrong
While writing this the main challenge for me was finding the correct region to find the Modulus. 
At first I fit the first ~30 data points, which gave a negative modulus on the real data because the start of the curve is noisy.
AI was used to help determine where I should be measuring instead. 

## Next
I would like to implement a process for the program to find the modulus region on its own without using an assumption.
I would also like to be able to take in more data to compare different materials. 

## Data
## Data

Test data from:

Hartloper, A. R., Ozden, S., de Castro e Sousa, A., & Lignos, D. G. (2022). *Database of Uniaxial Cyclic and Tensile Coupon Tests for Structural Metallic Materials* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.6965147 (CC BY 4.0)

The A500 test in this database comes from:

Suzuki, Y., & Lignos, D. G. (2021). Experimental Evaluation of Steel Columns under Seismic Hazard-Consistent Collapse Loading Protocols. *Journal of Structural Engineering*, 147(4), 04021020. https://doi.org/10.1061/(ASCE)ST.1943-541X.0002963
