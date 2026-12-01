/* 程序名：cp_val.c
   功能：核对课堂练习：值传递 */
#include <stdio.h>

void f(int x)
{
    x = x * 2;
    printf("%d ", x);
}

int main(void)
{
    int a = 5;

    f(a);
    printf("%d\n", a);
    return 0;
}
