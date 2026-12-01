/* 程序名：same_name.c
   功能：局部变量与全局变量同名时，局部变量优先 */
#include <stdio.h>

int n = 10;                            // 全局变量 n

void show(void)
{
    printf("show 函数中：n = %d\n", n);  // 使用的是全局变量 n
}

int main(void)
{
    int n = 5;                         // 局部变量 n，与全局变量同名

    printf("main 函数中：n = %d\n", n);  // 使用的是局部变量 n
    show();
    return 0;
}
