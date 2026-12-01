/* 程序名：cp_init0.c
   功能：核对课堂练习：全局变量没有赋初值时的值 */
#include <stdio.h>

int g;
float h;

int main(void)
{
    printf("%d %.2f\n", g, h);
    return 0;
}
