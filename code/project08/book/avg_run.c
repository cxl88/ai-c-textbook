/* 程序名：avg_run.c
   功能：用静态局部变量求滚动平均值（任务四 技能训练 3） */
#include <stdio.h>

float avg_now(float x);                // 返回到目前为止的平均值

int main(void)
{
    int i;
    float x;

    for (i = 1; i <= 4; i++)
    {
        printf("请输入第%d次测得的温度：", i);
        scanf("%f", &x);
        printf("目前的平均温度：%.2f ℃\n", avg_now(x));
    }
    return 0;
}

float avg_now(float x)
{
    static float sum = 0;              // 累加和，两次调用之间保留
    static int n = 0;                  // 测量的次数

    sum = sum + x;
    n++;
    return sum / n;
}
