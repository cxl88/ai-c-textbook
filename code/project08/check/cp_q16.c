/* 程序名：cp_q16.c
   功能：实训巩固第 16 题参考答案：数组作参数，求 5 个电压的平均值 */
#include <stdio.h>

float average(float a[], int n);

int main(void)
{
    float a[5];
    int i;

    printf("请输入5个电压：");
    for (i = 0; i < 5; i++)
    {
        scanf("%f", &a[i]);
    }
    printf("平均电压：%.2f V\n", average(a, 5));
    return 0;
}

float average(float a[], int n)
{
    float s = 0;
    int i;

    for (i = 0; i < n; i++)
    {
        s = s + a[i];
    }
    return s / n;
}
