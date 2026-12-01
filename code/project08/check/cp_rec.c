/* 程序名：cp_rec.c
   功能：核对课堂练习：递归调用前后输出的顺序 */
#include <stdio.h>

void p(int n)
{
    if (n > 0)
    {
        p(n - 1);
        printf("%d ", n);
    }
}

void q(int n)
{
    if (n > 0)
    {
        printf("%d ", n);
        q(n - 1);
    }
}

int main(void)
{
    p(3);
    printf("\n");
    q(3);
    printf("\n");
    return 0;
}
