/* 程序名：global_demo.c
   功能：全局变量：定义处之后的函数都能使用 */
#include <stdio.h>

int total = 0;                         // 全局变量：已巡检的路数

void check(int n);

int main(void)
{
    int i;

    for (i = 1; i <= 3; i++)
    {
        check(i);
    }
    printf("共巡检%d路\n", total);     // main 中使用全局变量
    return 0;
}

void check(int n)
{
    total++;                           // check 中修改全局变量
    printf("巡检第%d路\n", n);
}
