/* 程序名：parallel.c
   功能：用函数计算两组电阻并联后的电阻 */
#include <stdio.h>

float parallel(float r1, float r2)     // 定义函数：求并联电阻
{
    return r1 * r2 / (r1 + r2);
}

int main(void)
{
    printf("100 Ω 与 100 Ω 并联：%.2f Ω\n", parallel(100, 100));
    printf("220 Ω 与 330 Ω 并联：%.2f Ω\n", parallel(220, 330));
    return 0;
}
