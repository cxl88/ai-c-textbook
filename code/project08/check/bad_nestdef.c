/* 程序名：bad_nestdef.c
   功能：核对“函数不能嵌套定义”（只编译、不运行） */
#include <stdio.h>

int main(void)
{
    int twice(int x)
    {
        return 2 * x;
    }

    printf("%d\n", twice(5));
    return 0;
}
