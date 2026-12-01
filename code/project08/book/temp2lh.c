/* 程序名：temp2lh.c
   功能：同时传入低温、高温两个阈值（任务二 技能训练 2） */
#include <stdio.h>

float to_temp(float v);
int check(int n, float t, float low, float high);

int main(void)
{
    int i;
    float v, low, high;                // 电压、低温阈值、高温阈值

    printf("请输入低温、高温阈值（℃）：");
    scanf("%f%f", &low, &high);
    for (i = 1; i <= 3; i++)
    {
        printf("请输入%d号探头的电压：", i);
        scanf("%f", &v);
        check(i, to_temp(v), low, high);
    }
    return 0;
}

float to_temp(float v)                 // 换算函数：电压换算为温度
{
    return 20 + v * 16;
}

// 返回值：高温 1，低温 -1，正常 0
int check(int n, float t, float low, float high)
{
    if (t > high)
    {
        printf("%d号探头：%.2f ℃，高温告警！\n", n, t);
        return 1;
    }
    else if (t < low)
    {
        printf("%d号探头：%.2f ℃，低温告警！\n", n, t);
        return -1;
    }
    else
    {
        printf("%d号探头：%.2f ℃，正常\n", n, t);
        return 0;
    }
}
