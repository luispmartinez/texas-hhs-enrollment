# EDA Report — hhs_county_final_sfy25

Generated 2026-10-18 14:09

## Shape

255 rows x 15 columns

## Column types

- `county_code`: int64
- `county`: str
- `medicaid_caseload`: float64
- `caseload_by_risk_group_aged_medicare_related`: float64
- `caseload_by_risk_group_disability_related`: float64
- `caseload_by_risk_group_parents`: float64
- `caseload_by_risk_group_pregnant_women`: float64
- `caseload_by_risk_group_breast_and_cervical_cancer`: float64
- `caseload_by_risk_group_children_s_medicaid`: float64
- `caseload_by_age_medicaid_clients_under_21`: float64
- `caseload_by_age_medicaid_clients_21_and_older`: float64
- `children_s_medicaid_and_chip_children_s_medicaid`: float64
- `children_s_medicaid_and_chip_regular_chip`: float64
- `children_s_medicaid_and_chip_total`: float64
- `period`: str

## Missing values

No missing values in any column.


## Duplicate rows

0 fully duplicated rows

## Numeric summary

| column | count | mean | std | min | 25% | 50% | 75% | max | skew | missing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| county_code | 255.0 | 128.0 | 73.76 | 1.0 | 64.5 | 128.0 | 191.5 | 255.0 | 0.0 | 0 |
| medicaid_caseload | 255.0 | 15978.66 | 60125.02 | 12.5 | 864.33 | 2553.75 | 7890.46 | 727534.92 | 8.38 | 0 |
| caseload_by_risk_group_aged_medicare_related | 255.0 | 1421.58 | 4812.07 | 0.75 | 86.75 | 294.33 | 767.79 | 53878.67 | 7.25 | 0 |
| caseload_by_risk_group_disability_related | 255.0 | 1426.46 | 5184.27 | 0.08 | 62.38 | 239.58 | 799.33 | 60766.08 | 8.04 | 0 |
| caseload_by_risk_group_parents | 255.0 | 477.9 | 1818.89 | 0.0 | 23.04 | 75.75 | 230.67 | 21962.5 | 8.47 | 0 |
| caseload_by_risk_group_pregnant_women | 255.0 | 1051.6 | 3729.14 | 0.0 | 59.5 | 179.08 | 546.04 | 43349.75 | 7.88 | 0 |
| caseload_by_risk_group_breast_and_cervical_cancer | 255.0 | 15.09 | 47.71 | 0.0 | 1.0 | 3.08 | 8.88 | 460.5 | 6.27 | 0 |
| caseload_by_risk_group_children_s_medicaid | 255.0 | 11586.04 | 44652.5 | 10.0 | 614.67 | 1773.17 | 5521.21 | 547117.42 | 8.59 | 0 |
| caseload_by_age_medicaid_clients_under_21 | 255.0 | 12229.19 | 47005.15 | 11.0 | 642.92 | 1850.58 | 5862.83 | 574812.92 | 8.55 | 0 |
| caseload_by_age_medicaid_clients_21_and_older | 255.0 | 3749.47 | 13163.9 | 1.5 | 205.29 | 710.58 | 2027.79 | 152722.0 | 7.79 | 0 |
| children_s_medicaid_and_chip_children_s_medicaid | 255.0 | 11586.04 | 44652.5 | 10.0 | 614.67 | 1773.17 | 5521.21 | 547117.42 | 8.59 | 0 |
| children_s_medicaid_and_chip_regular_chip | 255.0 | 665.67 | 2588.71 | 0.0 | 33.33 | 106.33 | 311.62 | 30480.5 | 8.31 | 0 |
| children_s_medicaid_and_chip_total | 255.0 | 12251.71 | 47216.56 | 11.58 | 662.54 | 1860.25 | 5799.92 | 577597.92 | 8.57 | 0 |

## Categorical summary

**county** (255 unique values)

  - Anderson: 1
  - Andrews: 1
  - Angelina: 1
  - Aransas: 1
  - Archer: 1
  - Armstrong: 1
  - Atascosa: 1
  - Austin: 1

**period** (1 unique values)

  - SFY 2025 (final): 255

## Bivariate summary

| col_a | col_b | pearson_r | dof | p_value |
| --- | --- | --- | --- | --- |
| county_code | medicaid_caseload | -0.0607 | 253 | 0.334 |
| county_code | caseload_by_risk_group_aged_medicare_related | -0.0661 | 253 | 0.2929 |
| county_code | caseload_by_risk_group_disability_related | -0.063 | 253 | 0.3159 |
| county_code | caseload_by_risk_group_parents | -0.067 | 253 | 0.2864 |
| county_code | caseload_by_risk_group_pregnant_women | -0.0587 | 253 | 0.3503 |
| county_code | caseload_by_risk_group_breast_and_cervical_cancer | -0.0654 | 253 | 0.2984 |
| county_code | caseload_by_risk_group_children_s_medicaid | -0.0596 | 253 | 0.3429 |
| county_code | caseload_by_age_medicaid_clients_under_21 | -0.0598 | 253 | 0.3416 |
| county_code | caseload_by_age_medicaid_clients_21_and_older | -0.0639 | 253 | 0.3094 |
| county_code | children_s_medicaid_and_chip_children_s_medicaid | -0.0596 | 253 | 0.3429 |
| county_code | children_s_medicaid_and_chip_regular_chip | -0.0581 | 253 | 0.3556 |
| county_code | children_s_medicaid_and_chip_total | -0.0596 | 253 | 0.3433 |
| medicaid_caseload | caseload_by_risk_group_aged_medicare_related | 0.987 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_disability_related | 0.9975 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_parents | 0.9889 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_pregnant_women | 0.9974 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_breast_and_cervical_cancer | 0.9475 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_children_s_medicaid | 0.9997 | 253 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_under_21 | 0.9998 | 253 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_21_and_older | 0.9974 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_children_s_medicaid | 0.9997 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_regular_chip | 0.9891 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_total | 0.9997 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_disability_related | 0.9836 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_parents | 0.9733 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_pregnant_women | 0.9844 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.9634 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_children_s_medicaid | 0.9842 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_under_21 | 0.9847 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_21_and_older | 0.992 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_children_s_medicaid | 0.9842 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_regular_chip | 0.9652 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_total | 0.9837 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_parents | 0.9895 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_pregnant_women | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.947 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_children_s_medicaid | 0.9964 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_under_21 | 0.9965 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_21_and_older | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_children_s_medicaid | 0.9964 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_regular_chip | 0.9879 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_total | 0.9964 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_pregnant_women | 0.9917 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_breast_and_cervical_cancer | 0.9415 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_children_s_medicaid | 0.9872 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_under_21 | 0.9871 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_21_and_older | 0.9918 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_children_s_medicaid | 0.9872 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_regular_chip | 0.974 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_total | 0.987 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_breast_and_cervical_cancer | 0.9537 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_children_s_medicaid | 0.9962 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_under_21 | 0.9963 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_21_and_older | 0.998 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_children_s_medicaid | 0.9962 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_regular_chip | 0.9882 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_total | 0.9963 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_risk_group_children_s_medicaid | 0.943 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_under_21 | 0.9431 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_21_and_older | 0.9602 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_children_s_medicaid | 0.943 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_regular_chip | 0.9412 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_total | 0.9434 | 253 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | caseload_by_age_medicaid_clients_under_21 | 1.0 | 253 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | caseload_by_age_medicaid_clients_21_and_older | 0.9955 | 253 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_children_s_medicaid | 1.0 | 253 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_regular_chip | 0.9899 | 253 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_total | 1.0 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | caseload_by_age_medicaid_clients_21_and_older | 0.9957 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_children_s_medicaid | 1.0 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_regular_chip | 0.9896 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_total | 0.9999 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_children_s_medicaid | 0.9955 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_regular_chip | 0.9842 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_total | 0.9954 | 253 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_regular_chip | 0.9899 | 253 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_total | 1.0 | 253 | 0.0 |
| children_s_medicaid_and_chip_regular_chip | children_s_medicaid_and_chip_total | 0.991 | 253 | 0.0 |

## Categorical bivariate summary

| cat_col | num_col | group | mean | sum |
| --- | --- | --- | --- | --- |
| county | county_code | not enough categories | None | None |
| county | medicaid_caseload | not enough categories | None | None |
| county | caseload_by_risk_group_aged_medicare_related | not enough categories | None | None |
| county | caseload_by_risk_group_disability_related | not enough categories | None | None |
| county | caseload_by_risk_group_parents | not enough categories | None | None |
| county | caseload_by_risk_group_pregnant_women | not enough categories | None | None |
| county | caseload_by_risk_group_breast_and_cervical_cancer | not enough categories | None | None |
| county | caseload_by_risk_group_children_s_medicaid | not enough categories | None | None |
| county | caseload_by_age_medicaid_clients_under_21 | not enough categories | None | None |
| county | caseload_by_age_medicaid_clients_21_and_older | not enough categories | None | None |
| county | children_s_medicaid_and_chip_children_s_medicaid | not enough categories | None | None |
| county | children_s_medicaid_and_chip_regular_chip | not enough categories | None | None |
| county | children_s_medicaid_and_chip_total | not enough categories | None | None |

## Grouped summary

No grouping requested.

## OLS summary

| cat_col | num_col | r_squared | f_stat | p_value |
| --- | --- | --- | --- | --- |
| county | county_code | not enough categories | None | None |
| county | medicaid_caseload | not enough categories | None | None |
| county | caseload_by_risk_group_aged_medicare_related | not enough categories | None | None |
| county | caseload_by_risk_group_disability_related | not enough categories | None | None |
| county | caseload_by_risk_group_parents | not enough categories | None | None |
| county | caseload_by_risk_group_pregnant_women | not enough categories | None | None |
| county | caseload_by_risk_group_breast_and_cervical_cancer | not enough categories | None | None |
| county | caseload_by_risk_group_children_s_medicaid | not enough categories | None | None |
| county | caseload_by_age_medicaid_clients_under_21 | not enough categories | None | None |
| county | caseload_by_age_medicaid_clients_21_and_older | not enough categories | None | None |
| county | children_s_medicaid_and_chip_children_s_medicaid | not enough categories | None | None |
| county | children_s_medicaid_and_chip_regular_chip | not enough categories | None | None |
| county | children_s_medicaid_and_chip_total | not enough categories | None | None |

## OLS Coefficients summary

|  |
|  |

## Chi square contingent

Not enough categorical columns to compute associations.
