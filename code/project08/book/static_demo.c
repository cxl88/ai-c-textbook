/* 程序名：static_demo.c
   功能：自动变量与静态局部变量的区别 */
#include <stdio.h>

void count(void)
{
    int a = 0;                         // 自动变量：每次调用重新赋初值
    static int b = 0;                  // 静态局部变量：只赋一次初值

    a++;
    b++;
    printf("a = %d，b = %d\n", a, b);
}

int main(void)
{
    int i;

    for (i = 1; i <= 3; i++)
    {
        count();
    }
    return 0;
}
