/* 程序名：cp_q13.c
   功能：实训巩固第 13 题（读程序） */
#include <stdio.h>

int g = 10;

int add(int a)
{
    static int s = 0;

    s = s + a;
    g = g - a;
    return s;
}

int main(void)
{
    int i, r = 0;

    for (i = 1; i <= 3; i++)
    {
        r = add(i);
    }
    printf("%d %d\n", r, g);
    return 0;
}
