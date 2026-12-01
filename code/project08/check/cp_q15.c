/* 程序名：cp_q15.c
   功能：第 15 题参考答案：用函数判断素数，输出 100 以内的素数 */
#include <stdio.h>

int is_prime(int n);

int main(void)
{
    int n, c = 0;

    for (n = 2; n < 100; n++)
    {
        if (is_prime(n))
        {
            printf("%d ", n);
            c++;
        }
    }
    printf("\n共%d个\n", c);
    return 0;
}

int is_prime(int n)
{
    int i;

    for (i = 2; i < n; i++)
    {
        if (n % i == 0)
        {
            return 0;
        }
    }
    return 1;
}
