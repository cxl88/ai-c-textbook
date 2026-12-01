/* 程序名：cp_gold100.c
   功能：核对课堂练习：100 写成两个素数之和 */
#include <stdio.h>

int is_prime(int n);                   // 是素数返回 1，否则返回 0
void split(int n);                     // 把偶数 n 写成两个素数之和

int main(void)
{
    int n;

    for (n = 100; n <= 100; n = n + 2)
    {
        split(n);                      // main 调用 split
    }
    return 0;
}

void split(int n)
{
    int p;

    for (p = 3; p <= n / 2; p = p + 2)
    {
        if (is_prime(p) && is_prime(n - p))  // split 又调用 is_prime
        {
            printf("%d = %d + %d\n", n, p, n - p);
            return;                          // 找到一组就结束
        }
    }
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
