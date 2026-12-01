/* 程序名：temp2.c
   功能：把阈值作为参数传给判断函数，完成高温判定（任务二） */
#include <stdio.h>

float to_temp(float v);                    // 电压换算为温度
int is_high(int n, float t, float limit);  // 判断是否高温

int main(void)
{
    int mode, n, i;                    // 模式、探头编号、循环变量
    int count = 0;                     // 高温路数
    float v, t, limit;                 // 电压、温度、告警阈值

    printf("请输入告警阈值（℃）：");
    scanf("%f", &limit);
    printf("请选择模式（1 单点查询，2 批量巡检）：");
    scanf("%d", &mode);
    if (mode == 1)
    {
        printf("请输入探头编号和电压：");
        scanf("%d%f", &n, &v);
        t = to_temp(v);
        is_high(n, t, limit);                      // 不用返回值
    }
    else if (mode == 2)
    {
        for (i = 1; i <= 3; i++)
        {
            printf("请输入%d号探头的电压：", i);
            scanf("%f", &v);
            t = to_temp(v);
            count = count + is_high(i, t, limit);  // 累加返回值
        }
        printf("高温探头共%d路\n", count);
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

int is_high(int n, float t, float limit)  // 高温返回 1，正常返回 0
{
    if (t > limit)
    {
        printf("%d号探头：%.2f ℃，高温告警！\n", n, t);
        return 1;
    }
    else
    {
        printf("%d号探头：%.2f ℃，正常\n", n, t);
        return 0;
    }
}
