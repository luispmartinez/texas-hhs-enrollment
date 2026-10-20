# EDA Report — hhs_county_prelim_may2026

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
- `caseload_by_risk_group_children_medicaid`: float64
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
| medicaid_caseload | 255.0 | 14937.26 | 55599.81 | 8.1 | 811.64 | 2403.3 | 7447.46 | 669698.42 | 8.29 | 0 |
| caseload_by_risk_group_aged_medicare_related | 255.0 | 1413.53 | 4811.96 | 0.0 | 85.18 | 292.5 | 747.66 | 53946.8 | 7.25 | 0 |
| caseload_by_risk_group_disability_related | 255.0 | 1393.79 | 5062.96 | 1.02 | 60.96 | 231.54 | 760.18 | 59651.57 | 8.04 | 0 |
| caseload_by_risk_group_parents | 255.0 | 449.46 | 1637.26 | 0.0 | 21.31 | 69.66 | 227.16 | 19047.12 | 8.0 | 0 |
| caseload_by_risk_group_pregnant_women | 255.0 | 1017.34 | 3543.57 | 0.0 | 58.07 | 173.7 | 539.6 | 40661.1 | 7.7 | 0 |
| caseload_by_risk_group_breast_and_cervical_cancer | 255.0 | 15.56 | 49.44 | 0.0 | 1.03 | 3.08 | 8.22 | 458.54 | 6.12 | 0 |
| caseload_by_risk_group_children_medicaid | 255.0 | 10647.58 | 40607.76 | 7.08 | 568.93 | 1597.04 | 5117.82 | 495933.29 | 8.51 | 0 |
| caseload_by_age_medicaid_clients_under_21 | 255.0 | 11294.48 | 43053.74 | 7.46 | 603.17 | 1693.34 | 5417.32 | 525606.01 | 8.51 | 0 |
| caseload_by_age_medicaid_clients_21_and_older | 255.0 | 3642.79 | 12596.84 | 0.64 | 185.65 | 688.35 | 1978.74 | 144092.41 | 7.58 | 0 |
| children_s_medicaid_and_chip_children_s_medicaid | 255.0 | 10647.58 | 40607.76 | 7.08 | 568.93 | 1597.04 | 5117.82 | 495933.29 | 8.51 | 0 |
| children_s_medicaid_and_chip_regular_chip | 255.0 | 651.04 | 2509.52 | 0.0 | 30.0 | 100.0 | 291.49 | 29668.9 | 8.29 | 0 |
| children_s_medicaid_and_chip_total | 255.0 | 11298.63 | 43094.13 | 7.08 | 609.43 | 1688.86 | 5438.97 | 525602.19 | 8.5 | 0 |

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

  - May 2026 (preliminary): 255

## Bivariate summary

| col_a | col_b | pearson_r | dof | p_value |
| --- | --- | --- | --- | --- |
| county_code | medicaid_caseload | -0.0614 | 253 | 0.329 |
| county_code | caseload_by_risk_group_aged_medicare_related | -0.066 | 253 | 0.2934 |
| county_code | caseload_by_risk_group_disability_related | -0.0628 | 253 | 0.3178 |
| county_code | caseload_by_risk_group_parents | -0.0719 | 253 | 0.2526 |
| county_code | caseload_by_risk_group_pregnant_women | -0.0581 | 253 | 0.3556 |
| county_code | caseload_by_risk_group_breast_and_cervical_cancer | -0.0665 | 253 | 0.2904 |
| county_code | caseload_by_risk_group_children_medicaid | -0.0603 | 253 | 0.3373 |
| county_code | caseload_by_age_medicaid_clients_under_21 | -0.0603 | 253 | 0.3376 |
| county_code | caseload_by_age_medicaid_clients_21_and_older | -0.0648 | 253 | 0.3025 |
| county_code | children_s_medicaid_and_chip_children_s_medicaid | -0.0603 | 253 | 0.3373 |
| county_code | children_s_medicaid_and_chip_regular_chip | -0.0583 | 253 | 0.354 |
| county_code | children_s_medicaid_and_chip_total | -0.0602 | 253 | 0.338 |
| medicaid_caseload | caseload_by_risk_group_aged_medicare_related | 0.9878 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_disability_related | 0.9982 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_parents | 0.9873 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_pregnant_women | 0.9972 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_breast_and_cervical_cancer | 0.9396 | 253 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_children_medicaid | 0.9997 | 253 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_under_21 | 0.9997 | 253 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_21_and_older | 0.9969 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_children_s_medicaid | 0.9997 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_regular_chip | 0.9894 | 253 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_total | 0.9997 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_disability_related | 0.9848 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_parents | 0.9727 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_pregnant_women | 0.9849 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.9515 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_children_medicaid | 0.9848 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_under_21 | 0.9848 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_21_and_older | 0.9939 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_children_s_medicaid | 0.9848 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_regular_chip | 0.9664 | 253 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_total | 0.9843 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_parents | 0.9895 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_pregnant_women | 0.9971 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.9385 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_children_medicaid | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_under_21 | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_21_and_older | 0.9971 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_children_s_medicaid | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_regular_chip | 0.9878 | 253 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_total | 0.9973 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_pregnant_women | 0.9904 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_breast_and_cervical_cancer | 0.9423 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_children_medicaid | 0.9853 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_under_21 | 0.9854 | 253 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_21_and_older | 0.9898 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_children_s_medicaid | 0.9853 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_regular_chip | 0.9752 | 253 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_total | 0.9852 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_breast_and_cervical_cancer | 0.9495 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_children_medicaid | 0.996 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_under_21 | 0.996 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_21_and_older | 0.9971 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_children_s_medicaid | 0.996 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_regular_chip | 0.9889 | 253 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_total | 0.9961 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_risk_group_children_medicaid | 0.9347 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_under_21 | 0.9349 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_21_and_older | 0.9523 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_children_s_medicaid | 0.9347 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_regular_chip | 0.9354 | 253 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_total | 0.9353 | 253 | 0.0 |
| caseload_by_risk_group_children_medicaid | caseload_by_age_medicaid_clients_under_21 | 1.0 | 253 | 0.0 |
| caseload_by_risk_group_children_medicaid | caseload_by_age_medicaid_clients_21_and_older | 0.9948 | 253 | 0.0 |
| caseload_by_risk_group_children_medicaid | children_s_medicaid_and_chip_children_s_medicaid | 1.0 | 253 | 0.0 |
| caseload_by_risk_group_children_medicaid | children_s_medicaid_and_chip_regular_chip | 0.9902 | 253 | 0.0 |
| caseload_by_risk_group_children_medicaid | children_s_medicaid_and_chip_total | 1.0 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | caseload_by_age_medicaid_clients_21_and_older | 0.9948 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_children_s_medicaid | 1.0 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_regular_chip | 0.9903 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_total | 1.0 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_children_s_medicaid | 0.9948 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_regular_chip | 0.982 | 253 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_total | 0.9945 | 253 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_regular_chip | 0.9902 | 253 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_total | 1.0 | 253 | 0.0 |
| children_s_medicaid_and_chip_regular_chip | children_s_medicaid_and_chip_total | 0.9913 | 253 | 0.0 |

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
| county | caseload_by_risk_group_children_medicaid | not enough categories | None | None |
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
| county | caseload_by_risk_group_children_medicaid | not enough categories | None | None |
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
