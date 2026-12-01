/* 程序名：cp_sizeof.c
   功能：核对注意事项：在函数中对形参数组用 sizeof */
#include <stdio.h>

void f(float t[])
{
    printf("函数中：%d\n", (int)sizeof(t));
}

int main(void)
{
    float t[3] = {48.80, 64.00, 60.00};

    printf("主函数中：%d\n", (int)sizeof(t));
    f(t);
    return 0;
}
