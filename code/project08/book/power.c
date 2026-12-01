/* 程序名：power.c
   功能：调用函数求电阻的功率 P = U × U / R（任务一 技能训练 1） */
#include <stdio.h>

float power(float u, float r);         // 函数声明

int main(void)
{
    float u, r;                        // 电压（V）、电阻（Ω）

    printf("请输入电阻两端的电压和电阻值：");
    scanf("%f%f", &u, &r);
    printf("功率：%.2f W\n", power(u, r));
    return 0;
}

float power(float u, float r)          // 函数定义：求功率
{
    return u * u / r;
}
