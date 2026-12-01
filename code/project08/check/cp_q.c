/* 程序名：cp_q.c
   功能：核对实训巩固第 7、9 题 */
#include <stdio.h>

int f(int x)
{
    return x * x + 1;
}

int s(int n)
{
    if (n == 0)
    {
        return 0;
    }
    return n + s(n - 1);
}

int main(void)
{
    printf("第7题：%d\n", f(f(1)));
    printf("第9题：%d\n", s(4));
    return 0;
}
