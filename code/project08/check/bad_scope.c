/* 程序名：bad_scope.c
   功能：错误示范：在复合语句外使用其中的变量（只编译、不运行） */
#include <stdio.h>

int main(void)
{
    int i;

    for (i = 1; i <= 3; i++)
    {
        int k = i * 10;
    }
    printf("%d\n", k);
    return 0;
}
