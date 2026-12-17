# -*- coding: utf-8 -*-
"""
Created on Wed May 14 21:34:09 2025

@author: wyhh
"""
#import os
#os.system("pip install pyecharts pandas xlrd")
from pathlib import Path
import pandas as pd
from pyecharts import options as opts
from pyecharts.charts import Map

#User Configuration(自定义)
file_path = r"D:\Users\HP\Desktop\国外\GitHub\sample data.xlsx" #Enter the Excel file path
sheet_name = "Expense" #Enter the worksheet name
province_column = "Province" #Enter the province column header
amount_column = "Amount" #Enter the amount column header
output_file = "Expense_map.html"# Set the output HTML file name
map_title = "Travel Expense Distribution by Province"
data_source = "Excel Dataset"
unit_divisor = 10000 #Convert amounts from CNY to 10,000 CNY
# 读取Excel数据
df = pd.read_excel(file_path, sheet_name=sheet_name)
# 数据预处理
df['费用(万)'] = (df[amount_column] / unit_divisor).round(2).fillna(0)
# 创建省份简称到全称的映射字典
province_mapping = {
    '湖北': '湖北省', '新疆': '新疆维吾尔自治区', '四川': '四川省', '江苏': '江苏省',
    '河南': '河南省', '山东': '山东省', '河北': '河北省', '浙江': '浙江省',
    '上海': '上海市', '山西': '山西省', '北京': '北京市', '广东': '广东省',
    '陕西': '陕西省', '重庆': '重庆市', '湖南': '湖南省', '云南': '云南省',
    '福建': '福建省', '安徽': '安徽省', '甘肃': '甘肃省', '广西': '广西壮族自治区',
    '宁夏': '宁夏回族自治区', '天津': '天津市', '内蒙古': '内蒙古自治区',
    '辽宁': '辽宁省', '江西': '江西省', '青海': '青海省', '贵州': '贵州省',
    '黑龙江': '黑龙江省', '吉林': '吉林省', '西藏': '西藏自治区', '海南': '海南省', 
    '台湾': '台湾省','香港': '香港特别行政区','澳门': '澳门特别行政区'
}

# 将省份简称转换为全称
df["省份"] = df[province_column].astype(str).str.strip()
df['省份'] = df['省份'].replace(province_mapping)

df = df.groupby("省份", as_index=False)["费用(万)"].sum()
# 按费用排序并生成正确的排名
df = df.sort_values('费用(万)', ascending=False).reset_index(drop=True)
df['排名'] = df.index + 1  # 排名从1开始

# 标准省份列表（确保与pyecharts中的省份名称一致）
standard_provinces = [
    '北京市', '天津市', '河北省', '山西省', '内蒙古自治区', 
    '辽宁省', '吉林省', '黑龙江省', '上海市', '江苏省', 
    '浙江省', '安徽省', '福建省', '江西省', '山东省', 
    '河南省', '湖北省', '湖南省', '广东省', '广西壮族自治区', 
    '海南省', '重庆市', '四川省', '贵州省', '云南省', 
    '西藏自治区', '陕西省', '甘肃省', '青海省', '宁夏回族自治区', 
    '新疆维吾尔自治区', '香港特别行政区', '澳门特别行政区'
]
# 确保所有省份都存在于数据中，缺失的省份填充默认值
province_data = []
for province in standard_provinces:
    if province in df['省份'].values:
        row = df[df['省份'] == province].iloc[0]
        province_data.append({
            '省份': province,
            '费用(万)': row['费用(万)'],
            '排名': row['排名']
        })
    else:
        # 缺失的省份添加默认值
        province_data.append({
            '省份': province,
            '费用(万)': 0,
            '排名': 999  # 排名设为999表示最后一名
        })

# 转换为DataFrame以便后续处理
province_df = pd.DataFrame(province_data)

# 重新排名
province_df = province_df.sort_values(
    '费用(万)', ascending=False
).reset_index(drop=True)
province_df['排名'] = province_df.index + 1

# 准备地图数据
data = list(zip(province_df['省份'], province_df['费用(万)']))
# 改进的颜色映射函数，使用省份名称查找排名
def get_color(item):
    province = item['name']
    # 从完整数据中查找该省份的信息
    province_info = province_df[province_df['省份'] == province].iloc[0]
    value = province_info['费用(万)']
    rank = province_info['排名']
    if value == 0:
        return '#999999'  # 灰色 - 0值
    elif rank <= 3:
        return '#c23531'  # 深红色 - 前三名
    elif rank <= 10:
        return '#d48265'  # 橙色 - 4-10名
    else:
        return '#f8f8d5'  # 淡黄色 - 其他

# 创建地图
c = (
    Map()  
    .add(
        series_name=f"{amount_column} (单位:万元)",
        data_pair=data,
        maptype="china",
        is_map_symbol_show=False,
        label_opts=opts.LabelOpts(
            is_show=True,
            formatter="{b}\n{c}",  # 显示省份名称和费用
            color="#000",
            font_size=10
        ),
        # 使用改进的颜色映射函数
        itemstyle_opts=opts.ItemStyleOpts(
            color=lambda x: get_color(x)
        ),
        emphasis_itemstyle_opts=opts.ItemStyleOpts(
            border_color="#404a59",  # 悬停时的边框颜色
            border_width=2,         # 悬停时的边框宽度
            area_color="#ffffff",   # 悬停时的区域颜色
            opacity=1               # 悬停时的透明度
        )
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(
            title=map_title,
            subtitle=f"数据来源: {data_source}",
            pos_left="left",
            title_textstyle_opts=opts.TextStyleOpts(font_size=20)
        ),
        visualmap_opts=opts.VisualMapOpts(
            is_piecewise=True,
            pieces=[
            # 前三名（红色渐变）
                {"min": province_df[province_df['排名'] == 3]['费用(万)'].values[0], "max": province_df[province_df['排名'] == 1]['费用(万)'].values[0], "label": "前三名", "color": "#FF0000"},
        
            # 4-10名（橙色）
            {"min": province_df[province_df['排名'] == 10]['费用(万)'].values[0], "max": province_df[province_df['排名'] == 4]['费用(万)'].values[0], "label": "4-10名", "color": "#d48265"},
        
            # 其他（浅黄色）
            {"min": 0.01, "max": province_df[province_df['排名'] == 11]['费用(万)'].values[0], "label": "其他", "color": "#f8f8d5"},
        
            # 0值（灰色）
            {"value": 0, "label": "无数据", "color": "#999999"}
        ],
        pos_left="10%",
        pos_bottom="10%"
        ),
        tooltip_opts=opts.TooltipOpts(
            trigger="item",
            formatter="{b}<br/>费用: {c}万元<br/>",  # 显示省份、费用和排名
            background_color="rgba(255,255,255,0.9)",  # 背景颜色
            border_color="#aaa",  # 边框颜色
            border_width=1,  # 边框宽度
            textstyle_opts=opts.TextStyleOpts(color="#333")  # 文本样式
        ),
        toolbox_opts=opts.ToolboxOpts(
            is_show=True,  # 显示工具箱
            orient="vertical",  # 垂直方向
            pos_left="right",  # 靠右放置
            pos_top="center",  # 垂直居中
            feature={
                "saveAsImage": {},  # 保存为图片
                "zoom": {"type": "both"},  # 缩放功能
                "dataView": {"readOnly": False}  # 数据视图
            }
        )
    )
)

# 渲染为HTML文件
output_path = Path(__file__).parent / output_file
c.render(str(output_path))
print(f"地图已生成: {output_path}")
