/* 程序名：swap_try.c
   功能：值传递：在函数中交换形参，实参不受影响 */
#include <stdio.h>

void swap(int a, int b);

int main(void)
{
    int a = 3, b = 5;

    swap(a, b);
    printf("主函数中：a = %d，b = %d\n", a, b);
    return 0;
}

void swap(int a, int b)                // 形参 a、b 得到的是实参的副本
{
    int t;

    t = a;
    a = b;
    b = t;
    printf("swap 函数中：a = %d，b = %d\n", a, b);
}
