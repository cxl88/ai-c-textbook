/* 程序名：comb.c
   功能：嵌套调用：comb 函数调用 fact 函数，求组合数 */
#include <stdio.h>

int fact(int n);                       // 求 n!
int comb(int m, int n);                // 求组合数 C(m, n)

int main(void)
{
    printf("C(5, 2) = %d\n", comb(5, 2));
    printf("C(10, 3) = %d\n", comb(10, 3));
    return 0;
}

int comb(int m, int n)
{
    return fact(m) / (fact(n) * fact(m - n));  // 调用 fact 函数
}

int fact(int n)
{
    int f = 1, i;

    for (i = 2; i <= n; i++)
    {
        f = f * i;
    }
    return f;
}
