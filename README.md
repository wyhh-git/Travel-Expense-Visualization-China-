# Travel Expense Visualization – China

## Overview

A reusable Python-based geographic visualization tool originally developed to analyze travel expenses across Chinese provinces.

The script processes Excel data and generates an interactive HTML map to display the geographic distribution of expenses.

## Key Features

- Customizable Excel file paths, worksheet names, and column names
- Data preprocessing and aggregation by province
- Standardization of provincial names
- Expense ranking and color-coded visualization
- Interactive geographic maps
- HTML file generation

## Tools and Libraries

- Python
- Pandas
- Pyecharts
- Pathlib
- openpyxl

## How to Use

1. Prepare an Excel file containing province names and numerical amounts.
2. Open the Python script.
3. Modify the parameters in the User Configuration（自定义） section.
4. Run the Python script.
5. Open the generated HTML file in a web browser.

## Customizable Parameters
**English**
| Parameter | Description |
|---|---|
| file_path | Excel file path |
| sheet_name | Worksheet name |
| province_column | Province column header |
| amount_column | Amount column header |
| output_file | Output HTML file name |
| map_title | Map title |
| data_source | Data source description |
| unit_divisor | Unit conversion factor |

**Chinese**
| Parameter | Description |
|---|---|
| file_path | 粘贴文件地址 |
| sheet_name | 需要分析的sheet名称 |
| province_column | 省份列标题 |
| amount_column | 金额列标题 |
| output_file | 最终生成的文件名称 |
| map_title | 地图标题 |
| data_source | 数据来源描述 |
| unit_divisor | 单位换算系数 |

## Sample Data

The sample dataset contains randomly generated travel
expense data for 34 provincial-level regions in China.

All values are synthetic and are provided solely for
testing purposes. No actual corporate data is included.

## Data Privacy

Original corporate data is not included in this repository.

## Author

wyhh
