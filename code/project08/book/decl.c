/* 程序名：decl.c
   功能：主函数写在前面，parallel 函数定义在后面，要先声明 */
#include <stdio.h>

float parallel(float r1, float r2);    // 函数声明，末尾有分号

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
