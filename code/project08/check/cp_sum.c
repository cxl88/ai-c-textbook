/* 程序名：cp_sum.c
   功能：课堂练习参考答案：求数组元素之和 */
#include <stdio.h>

float sum_of(float t[], int n)
{
    float s = 0;
    int i;

    for (i = 0; i < n; i++)
    {
        s = s + t[i];
    }
    return s;
}

int main(void)
{
    float t[3] = {48.80, 64.00, 60.00};

    printf("%.2f\n", sum_of(t, 3));
    return 0;
}
