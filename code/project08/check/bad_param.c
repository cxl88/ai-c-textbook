/* 程序名：bad_param.c
   功能：错误示范：形参 b 没有写类型（只编译、不运行） */
#include <stdio.h>

int add(int a, b)
{
    return a + b;
}

int main(void)
{
    printf("%d\n", add(2, 3));
    return 0;
}
