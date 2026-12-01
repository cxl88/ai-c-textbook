/* 程序名：cp_max.c
   功能：核对课堂练习：函数的调用 */
#include <stdio.h>

int max(int a, int b)
{
    return a > b ? a : b;
}

float parallel(float r1, float r2)
{
    return r1 * r2 / (r1 + r2);
}

int main(void)
{
    printf("%d\n", max(3, max(7, 5)));
    printf("%.2f\n", parallel(100, 100));
    return 0;
}
