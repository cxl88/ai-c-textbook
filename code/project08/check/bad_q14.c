/* 程序名：bad_q14.c
   功能：输入探头电压，调用函数换算为温度 */
#include <stdio.h>

int main(void)
{
    float v, t;

    printf("请输入电压：");
    scanf("%f", &v);
    t = to_temp(v);
    printf("温度：%.2f ℃\n", t);
    return 0;
}

int to_temp(float v);
{
    float t;

    t = 20 + v * 16;
}
