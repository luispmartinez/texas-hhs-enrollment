# EDA Report — hhs_monthly_caseload

Generated 2026-10-18 14:09

## Shape

143 rows x 13 columns

## Column types

- `month`: str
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
- `children_s_medicaid_and_chip_regular_chip`: int64
- `children_s_medicaid_and_chip_total`: float64

## Missing values

No missing values in any column.


## Duplicate rows

0 fully duplicated rows

## Numeric summary

| column | count | mean | std | min | 25% | 50% | 75% | max | skew | missing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| medicaid_caseload | 143.0 | 4346799.25 | 590328.9 | 3766031.32 | 4011694.5 | 4069903.0 | 4515604.5 | 5930210.0 | 1.44 | 0 |
| caseload_by_risk_group_aged_medicare_related | 143.0 | 372698.85 | 9295.79 | 357255.0 | 368186.5 | 372984.0 | 374420.0 | 398667.0 | 0.93 | 0 |
| caseload_by_risk_group_disability_related | 143.0 | 406791.38 | 24374.5 | 352625.87 | 405080.5 | 418054.0 | 424622.5 | 429075.0 | -1.14 | 0 |
| caseload_by_risk_group_parents | 143.0 | 157214.55 | 41065.49 | 113258.84 | 129474.5 | 143536.0 | 163253.5 | 270608.0 | 1.47 | 0 |
| caseload_by_risk_group_pregnant_women | 143.0 | 232026.2 | 112517.31 | 133307.0 | 139710.0 | 179665.0 | 269921.5 | 511183.0 | 1.03 | 0 |
| caseload_by_risk_group_breast_and_cervical_cancer | 143.0 | 5008.87 | 796.05 | 3750.0 | 4770.0 | 4856.0 | 5526.0 | 6697.0 | 0.34 | 0 |
| caseload_by_risk_group_children_s_medicaid | 143.0 | 3173059.4 | 434026.37 | 2678732.82 | 2922634.0 | 2978301.0 | 3317414.5 | 4326209.0 | 1.37 | 0 |
| caseload_by_age_medicaid_clients_under_21 | 143.0 | 3351506.48 | 421771.36 | 2841332.94 | 3100820.5 | 3173663.0 | 3503803.5 | 4411203.0 | 1.31 | 0 |
| caseload_by_age_medicaid_clients_21_and_older | 143.0 | 995292.77 | 175059.52 | 860334.0 | 887031.5 | 924338.18 | 1004145.5 | 1519007.0 | 1.69 | 0 |
| children_s_medicaid_and_chip_children_s_medicaid | 143.0 | 3173059.4 | 434026.37 | 2678732.82 | 2922634.0 | 2978301.0 | 3317414.5 | 4326209.0 | 1.37 | 0 |
| children_s_medicaid_and_chip_regular_chip | 143.0 | 258141.87 | 123421.62 | 39399.0 | 164176.5 | 314084.0 | 372975.0 | 422402.0 | -0.3 | 0 |
| children_s_medicaid_and_chip_total | 143.0 | 3431201.27 | 357820.39 | 2843029.82 | 3193131.5 | 3328929.0 | 3560618.0 | 4365608.0 | 1.06 | 0 |

## Categorical summary

**month** (143 unique values)

  - 2014-09-01: 1
  - 2014-10-01: 1
  - 2014-11-01: 1
  - 2014-12-01: 1
  - 2015-01-01: 1
  - 2015-02-01: 1
  - 2015-03-01: 1
  - 2015-04-01: 1

## Bivariate summary

| col_a | col_b | pearson_r | dof | p_value |
| --- | --- | --- | --- | --- |
| medicaid_caseload | caseload_by_risk_group_aged_medicare_related | 0.7096 | 141 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_disability_related | 0.3843 | 141 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_parents | 0.969 | 141 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_pregnant_women | 0.8943 | 141 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_breast_and_cervical_cancer | 0.8412 | 141 | 0.0 |
| medicaid_caseload | caseload_by_risk_group_children_s_medicaid | 0.9983 | 141 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_under_21 | 0.9955 | 141 | 0.0 |
| medicaid_caseload | caseload_by_age_medicaid_clients_21_and_older | 0.9737 | 141 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_children_s_medicaid | 0.9983 | 141 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_regular_chip | -0.7257 | 141 | 0.0 |
| medicaid_caseload | children_s_medicaid_and_chip_total | 0.9606 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_disability_related | 0.7321 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_parents | 0.8132 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_pregnant_women | 0.4413 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.8533 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_risk_group_children_s_medicaid | 0.7097 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_under_21 | 0.7089 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | caseload_by_age_medicaid_clients_21_and_older | 0.6849 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_children_s_medicaid | 0.7097 | 141 | 0.0 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_regular_chip | -0.1899 | 141 | 0.0231 |
| caseload_by_risk_group_aged_medicare_related | children_s_medicaid_and_chip_total | 0.7954 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_parents | 0.4989 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_pregnant_women | -0.0267 | 141 | 0.752 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_breast_and_cervical_cancer | 0.752 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_risk_group_children_s_medicaid | 0.4091 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_under_21 | 0.4398 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | caseload_by_age_medicaid_clients_21_and_older | 0.2363 | 141 | 0.0045 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_children_s_medicaid | 0.4091 | 141 | 0.0 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_regular_chip | 0.3117 | 141 | 0.0002 |
| caseload_by_risk_group_disability_related | children_s_medicaid_and_chip_total | 0.6038 | 141 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_pregnant_women | 0.7954 | 141 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_breast_and_cervical_cancer | 0.8933 | 141 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_risk_group_children_s_medicaid | 0.9701 | 141 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_under_21 | 0.9664 | 141 | 0.0 |
| caseload_by_risk_group_parents | caseload_by_age_medicaid_clients_21_and_older | 0.9394 | 141 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_children_s_medicaid | 0.9701 | 141 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_regular_chip | -0.6261 | 141 | 0.0 |
| caseload_by_risk_group_parents | children_s_medicaid_and_chip_total | 0.9607 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_breast_and_cervical_cancer | 0.5582 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_risk_group_children_s_medicaid | 0.8728 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_under_21 | 0.8582 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | caseload_by_age_medicaid_clients_21_and_older | 0.948 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_children_s_medicaid | 0.8728 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_regular_chip | -0.9072 | 141 | 0.0 |
| caseload_by_risk_group_pregnant_women | children_s_medicaid_and_chip_total | 0.7458 | 141 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_risk_group_children_s_medicaid | 0.8526 | 141 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_under_21 | 0.8639 | 141 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | caseload_by_age_medicaid_clients_21_and_older | 0.7555 | 141 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_children_s_medicaid | 0.8526 | 141 | 0.0 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_regular_chip | -0.3186 | 141 | 0.0001 |
| caseload_by_risk_group_breast_and_cervical_cancer | children_s_medicaid_and_chip_total | 0.9243 | 141 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | caseload_by_age_medicaid_clients_under_21 | 0.9986 | 141 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | caseload_by_age_medicaid_clients_21_and_older | 0.9604 | 141 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_children_s_medicaid | 1.0 | 141 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_regular_chip | -0.7054 | 141 | 0.0 |
| caseload_by_risk_group_children_s_medicaid | children_s_medicaid_and_chip_total | 0.9697 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | caseload_by_age_medicaid_clients_21_and_older | 0.9477 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_children_s_medicaid | 0.9986 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_regular_chip | -0.682 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_under_21 | children_s_medicaid_and_chip_total | 0.9761 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_children_s_medicaid | 0.9604 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_regular_chip | -0.8039 | 141 | 0.0 |
| caseload_by_age_medicaid_clients_21_and_older | children_s_medicaid_and_chip_total | 0.8876 | 141 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_regular_chip | -0.7054 | 141 | 0.0 |
| children_s_medicaid_and_chip_children_s_medicaid | children_s_medicaid_and_chip_total | 0.9697 | 141 | 0.0 |
| children_s_medicaid_and_chip_regular_chip | children_s_medicaid_and_chip_total | -0.5107 | 141 | 0.0 |

## Categorical bivariate summary

| cat_col | num_col | group | mean | sum |
| --- | --- | --- | --- | --- |
| month | medicaid_caseload | not enough categories | None | None |
| month | caseload_by_risk_group_aged_medicare_related | not enough categories | None | None |
| month | caseload_by_risk_group_disability_related | not enough categories | None | None |
| month | caseload_by_risk_group_parents | not enough categories | None | None |
| month | caseload_by_risk_group_pregnant_women | not enough categories | None | None |
| month | caseload_by_risk_group_breast_and_cervical_cancer | not enough categories | None | None |
| month | caseload_by_risk_group_children_s_medicaid | not enough categories | None | None |
| month | caseload_by_age_medicaid_clients_under_21 | not enough categories | None | None |
| month | caseload_by_age_medicaid_clients_21_and_older | not enough categories | None | None |
| month | children_s_medicaid_and_chip_children_s_medicaid | not enough categories | None | None |
| month | children_s_medicaid_and_chip_regular_chip | not enough categories | None | None |
| month | children_s_medicaid_and_chip_total | not enough categories | None | None |

## Grouped summary

No grouping requested.

## OLS summary

| cat_col | num_col | r_squared | f_stat | p_value |
| --- | --- | --- | --- | --- |
| month | medicaid_caseload | not enough categories | None | None |
| month | caseload_by_risk_group_aged_medicare_related | not enough categories | None | None |
| month | caseload_by_risk_group_disability_related | not enough categories | None | None |
| month | caseload_by_risk_group_parents | not enough categories | None | None |
| month | caseload_by_risk_group_pregnant_women | not enough categories | None | None |
| month | caseload_by_risk_group_breast_and_cervical_cancer | not enough categories | None | None |
| month | caseload_by_risk_group_children_s_medicaid | not enough categories | None | None |
| month | caseload_by_age_medicaid_clients_under_21 | not enough categories | None | None |
| month | caseload_by_age_medicaid_clients_21_and_older | not enough categories | None | None |
| month | children_s_medicaid_and_chip_children_s_medicaid | not enough categories | None | None |
| month | children_s_medicaid_and_chip_regular_chip | not enough categories | None | None |
| month | children_s_medicaid_and_chip_total | not enough categories | None | None |

## OLS Coefficients summary

|  |
|  |

## Chi square contingent

Not enough categorical columns to compute associations.
