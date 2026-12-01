/* 程序名：ways3.c
   功能：函数调用的三种方式 */
#include <stdio.h>

void print_line(void)                  // 无参数、无返回值
{
    printf("------------------------\n");
}

int max(int a, int b)                  // 两个参数，返回较大者
{
    if (a > b)
    {
        return a;
    }
    else
    {
        return b;
    }
}

int main(void)
{
    int x = 25, y = 68, z = 47, m;

    print_line();                                // ①函数调用语句
    m = max(x, y);                               // ②函数表达式
    printf("x、y 中较大的是 %d\n", m);
    printf("最大的是 %d\n", max(max(x, y), z));  // ③函数参数
    print_line();
    return 0;
}
