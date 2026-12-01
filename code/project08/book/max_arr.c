/* 程序名：max_arr.c
   功能：数组作参数，求 3 路温度中的最高温度（任务二 技能训练 1） */
#include <stdio.h>

float max_of(float t[], int n);

int main(void)
{
    float t[3] = {48.80, 64.00, 60.00};

    printf("最高温度：%.2f ℃\n", max_of(t, 3));
    return 0;
}

float max_of(float t[], int n)
{
    float m = t[0];                    // 先假设第 1 个最高
    int i;

    for (i = 1; i < n; i++)
    {
        if (t[i] > m)
        {
            m = t[i];
        }
    }
    return m;
}
