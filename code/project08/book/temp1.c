/* 程序名：temp1.c
   功能：调用换算函数，完成单点查询和批量巡检（任务一） */
#include <stdio.h>

float to_temp(float v);                // 函数声明

int main(void)
{
    int mode, n, i;                    // 模式、探头编号、循环变量
    float v, t;                        // 电压（V）、温度

    printf("请选择模式（1 单点查询，2 批量巡检）：");
    scanf("%d", &mode);
    if (mode == 1)
    {
        printf("请输入探头编号和电压：");
        scanf("%d%f", &n, &v);
        t = to_temp(v);                // 调用换算函数
        printf("%d号探头：电压%.2f V，温度%.2f ℃\n", n, v, t);
    }
    else if (mode == 2)
    {
        for (i = 1; i <= 3; i++)
        {
            printf("请输入%d号探头的电压：", i);
            scanf("%f", &v);
            t = to_temp(v);            // 循环调用，每路一次
            printf("%d号探头：电压%.2f V，温度%.2f ℃\n", i, v, t);
        }
    }
    else
    {
        printf("没有这种模式！\n");
    }
    return 0;
}

float to_temp(float v)                 // 换算函数：电压换算为温度
{
    return 20 + v * 16;
}
