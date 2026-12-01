/* 程序名：average.c
   功能：数组作参数：求 3 路探头温度的平均值 */
#include <stdio.h>

float average(float t[], int n);       // 长度用 n 传入

int main(void)
{
    float t[3] = {48.80, 64.00, 60.00};

    printf("平均温度：%.2f ℃\n", average(t, 3));
    return 0;
}

float average(float t[], int n)
{
    float sum = 0;
    int i;

    for (i = 0; i < n; i++)
    {
        sum = sum + t[i];
    }
    return sum / n;
}
