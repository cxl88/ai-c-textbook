/* 程序名：cp_static.c
   功能：核对课堂练习：静态局部变量 */
#include <stdio.h>

int f(void)
{
    static int s = 0;
    int a = 0;

    s = s + 2;
    a = a + 2;
    return s + a;
}

int main(void)
{
    int i;

    for (i = 1; i <= 3; i++)
    {
        printf("%d ", f());
    }
    printf("\n");
    return 0;
}
