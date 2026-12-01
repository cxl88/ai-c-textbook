/* 程序名：fact_r.c
   功能：递归调用：求 n!，并显示每一层的调用和返回 */
#include <stdio.h>

int fact(int n);

int main(void)
{
    printf("4! = %d\n", fact(4));
    return 0;
}

int fact(int n)
{
    int f;

    printf("调用 fact(%d)\n", n);
    if (n == 1)                        // 递归出口
    {
        f = 1;
    }
    else
    {
        f = n * fact(n - 1);           // 递归调用：先求 (n-1)!
    }
    printf("fact(%d) 返回 %d\n", n, f);
    return f;
}
