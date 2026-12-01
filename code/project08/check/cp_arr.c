/* 程序名：cp_arr.c
   功能：核对课堂练习：数组作参数与数组元素作参数 */
#include <stdio.h>

void dbl(int a[], int n)
{
    int i;

    for (i = 0; i < n; i++)
    {
        a[i] = a[i] * 2;
    }
}

void inc(int x)
{
    x++;
}

int main(void)
{
    int b[3] = {1, 2, 3};

    dbl(b, 3);
    printf("%d %d %d\n", b[0], b[1], b[2]);
    inc(b[0]);
    printf("%d\n", b[0]);
    return 0;
}
