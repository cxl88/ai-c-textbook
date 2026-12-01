/* 程序名：bad_ret.c
   功能：错误示范：有返回值的函数漏写 return（只编译、不运行） */
#include <stdio.h>

float to_temp(float v)
{
    float t;

    t = 20 + v * 16;
}

int main(void)
{
    printf("%.2f\n", to_temp(2.75));
    return 0;
}
