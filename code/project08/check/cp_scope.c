/* 程序名：cp_scope.c
   功能：核对课堂练习：作用域 */
#include <stdio.h>

int x = 1;

void f(void)
{
    int x = 2;

    printf("%d ", x);
}

int main(void)
{
    f();
    printf("%d ", x);
    {
        int x = 3;

        printf("%d ", x);
    }
    printf("%d\n", x);
    return 0;
}
