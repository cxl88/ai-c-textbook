/* 程序名：cp_sum2.c
   功能：课堂练习参考答案：用循环和递归分别求 1+2+…+n */
#include <stdio.h>

int sum_loop(int n)
{
    int s = 0, i;

    for (i = 1; i <= n; i++)
    {
        s = s + i;
    }
    return s;
}

int sum_rec(int n)
{
    if (n == 1)
    {
        return 1;
    }
    return n + sum_rec(n - 1);
}

int main(void)
{
    printf("%d %d\n", sum_loop(100), sum_rec(100));
    return 0;
}
