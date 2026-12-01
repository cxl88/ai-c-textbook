/* 程序名：fix_q14.c
   功能：实训巩固第 14 题改正后的程序 */
#include <stdio.h>

float to_temp(float v);

int main(void)
{
    float v, t;

    printf("请输入电压：");
    scanf("%f", &v);
    t = to_temp(v);
    printf("温度：%.2f ℃\n", t);
    return 0;
}

float to_temp(float v)
{
    float t;

    t = 20 + v * 16;
    return t;
}
