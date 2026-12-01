/* 程序名：local_demo.c
   功能：局部变量：不同函数中的同名局部变量互不影响 */
#include <stdio.h>

void show(void);

int main(void)
{
    int i;                             // main 的局部变量 i

    for (i = 1; i <= 2; i++)
    {
        show();                        // show 中的 i 不影响这里的 i
    }
    return 0;
}

void show(void)
{
    int i;                             // show 的局部变量 i

    for (i = 1; i <= 3; i++)
    {
        printf("%d ", i);
    }
    printf("\n");
}
