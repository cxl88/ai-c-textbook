/* 程序名：cp_q14c.c
   功能：核对实训巩固第 14 题：只剩返回值类型一处错误 */
#include <stdio.h>

int to_temp(float v);

int main(void)
{
    float v, t;

    printf("请输入电压：");
    scanf("%f", &v);
    t = to_temp(v);
    printf("温度：%.2f ℃\n", t);
    return 0;
}

int to_temp(float v)
{
    float t;

    t = 20 + v * 16;
    return t;
}
