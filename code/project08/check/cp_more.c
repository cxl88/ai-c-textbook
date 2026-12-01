/* 程序名：cp_more.c
   功能：“离开 AI 再做”参考答案：同时判断高温和低温，测试边界值 */
#include <stdio.h>

float to_temp(float v);
int is_high(float t, float limit);
int is_low(float t, float limit);

int main(void)
{
    int i;
    float v, t, low, high;

    printf("请输入低温、高温阈值（℃）：");
    scanf("%f%f", &low, &high);
    for (i = 1; i <= 4; i++)
    {
        printf("请输入%d号探头的电压：", i);
        scanf("%f", &v);
        t = to_temp(v);
        if (is_high(t, high))
        {
            printf("%d号探头：%.2f ℃，高温\n", i, t);
        }
        else if (is_low(t, low))
        {
            printf("%d号探头：%.2f ℃，低温\n", i, t);
        }
        else
        {
            printf("%d号探头：%.2f ℃，正常\n", i, t);
        }
    }
    return 0;
}

float to_temp(float v)
{
    return 20 + v * 16;
}

int is_high(float t, float limit)
{
    return t > limit;
}

int is_low(float t, float limit)
{
    return t < limit;
}
