/* 程序名：bad_ai_first.c
   功能：套用 AI 第一次给出的判断函数（编译出错，只编译、不运行） */
#include <stdio.h>

int is_high(float t)                   // AI 第一次给出的函数
{
    if (t > 60)
    {
        return 1;
    }
    return 0;
}

int main(void)
{
    float t = 60.00, limit = 55;

    if (is_high(t, limit))             // 想把阈值也传进去
    {
        printf("高温告警！\n");
    }
    return 0;
}
