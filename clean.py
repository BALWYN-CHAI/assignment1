# 导入必要库（PyCharm会自动识别，无标红即正常）
import pandas as pd
import sys

def main():
    # 读取3个命令行位置参数：input1/input2/output（作业要求的必传参数）
    # sys.argv[0]是脚本名，sys.argv[1/2/3]是传入的三个路径参数
    input1 = sys.argv[1]
    input2 = sys.argv[2]
    output = sys.argv[3]

    # 步骤1：合并两个文件（内连接，仅保留双方都有的ID）+ 删除冗余ID列
    df_contact = pd.read_csv(input1)  # 含respondent_id列
    df_other = pd.read_csv(input2)    # 含id列
    # 内连接：how='inner' 仅保留两个文件都出现的受访者
    df_merged = pd.merge(df_contact, df_other, left_on='respondent_id', right_on='id', how='inner')
    df_merged = df_merged.drop(columns=['id'])  # 删除冗余的id列，仅保留respondent_id

    # 步骤2：删除所有含缺失值的行
    df_no_na = df_merged.dropna()

    # 步骤3：删除职业字段包含insurance/Insurance的行（case=False忽略大小写，na=False避免缺失值报错）
    df_clean = df_no_na[~df_no_na['job'].str.contains('insurance', case=False, na=False)]

    # 步骤4：保存清洗后的数据，index=False 不保存行索引（作业要求）
    df_clean.to_csv(output, index=False)
    print(f"Cleaned data shape: {df_clean.shape}")
# 脚本独立运行入口（PyCharm/终端运行必备，否则会报错）
if __name__ == '__main__':
    main()