/* 程序名：cp_nest.c
   功能：核对课堂练习：嵌套调用 */
#include <stdio.h>

int sq(int x)
{
    return x * x;
}

int sum_sq(int a, int b)
{
    return sq(a) + sq(b);
}

int main(void)
{
    printf("%d\n", sum_sq(3, 4));
    return 0;
}
