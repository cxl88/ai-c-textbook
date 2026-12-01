/* 程序名：cp_fib.c
   功能：课堂练习参考答案：用递归求兔子数列的第 n 项 */
#include <stdio.h>

int fib(int n)
{
    if (n == 1 || n == 2)
    {
        return 1;
    }
    return fib(n - 1) + fib(n - 2);
}

int main(void)
{
    printf("%d\n", fib(10));
    return 0;
}
