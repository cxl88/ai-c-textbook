/* 程序名：bad_nodecl.c
   功能：错误示范：函数定义在后面，又没有声明（只编译、不运行） */
#include <stdio.h>

int main(void)
{
    float r;

    r = parallel(220, 330);            // 调用在定义之前
    printf("并联后的电阻：%.2f Ω\n", r);
    return 0;
}

float parallel(float r1, float r2)     // 函数定义
{
    return r1 * r2 / (r1 + r2);
}
