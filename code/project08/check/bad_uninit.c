/* 程序名：bad_uninit.c
   功能：只把 t 改为局部变量、不处理无效电压（只编译、不运行） */
#include <stdio.h>

float to_temp(float v);
int is_high(int n, float t, float limit);
void record(int n, float v, float t);
void check_probe(int n, float v, float limit);

int main(void)
{
    int i;
    float v, limit;

    printf("请输入告警阈值（℃）：");
    scanf("%f", &limit);
    for (i = 1; i <= 3; i++)
    {
        printf("请输入%d号探头的电压：", i);
        scanf("%f", &v);
        check_probe(i, v, limit);
    }
    return 0;
}

void check_probe(int n, float v, float limit)
{
    float t;                           // 局部变量，没有赋初值

    if (v >= 0 && v <= 5)              // 电压有效时才换算
    {
        t = to_temp(v);
    }
    if (is_high(n, t, limit))
    {
        record(n, v, t);
    }
}

float to_temp(float v)                 // 换算函数：电压换算为温度
{
    return 20 + v * 16;
}

int is_high(int n, float t, float limit)  // 高温返回 1，正常返回 0
{
    if (t > limit)
    {
        printf("%d号探头：%.2f ℃，高温告警！\n", n, t);
        return 1;
    }
    else
    {
        printf("%d号探头：%.2f ℃，正常\n", n, t);
        return 0;
    }
}

void record(int n, float v, float t)   // 记录函数：输出告警记录
{
    printf("告警记录：%d号探头，电压%.2f V，温度%.2f ℃\n", n, v, t);
}
