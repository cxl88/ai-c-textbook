/* 程序名：ai_c.c
   功能：AI 给出的办法③：阈值放在全局变量中 */
#include <stdio.h>

float limit = 60;                      // 全局变量：告警阈值

float to_temp(float v);
int is_high(float t);

int main(void)
{
    int i;
    float v, t;

    printf("请输入告警阈值（℃）：");
    scanf("%f", &limit);
    for (i = 1; i <= 3; i++)
    {
        printf("请输入%d号探头的电压：", i);
        scanf("%f", &v);
        t = to_temp(v);
        if (is_high(t))
        {
            printf("%d号探头：%.2f ℃，高温\n", i, t);
        }
        else
        {
            printf("%d号探头：%.2f ℃，正常\n", i, t);
        }
    }
    return 0;
}

float to_temp(float v)                 // 换算函数：电压换算为温度
{
    return 20 + v * 16;
}

int is_high(float t)                   // 不用传阈值，直接用全局变量
{
    return t > limit;
}
