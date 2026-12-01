/* 程序名：extern_demo.c
   功能：用 extern 声明在后面定义的全局变量 */
#include <stdio.h>

void show(void);

int main(void)
{
    extern int limit;                  // 声明：limit 在后面定义

    printf("main 函数中：limit = %d\n", limit);
    show();
    return 0;
}

int limit = 60;                        // 全局变量定义在 main 之后

void show(void)
{
    printf("show 函数中：limit = %d\n", limit);
}
