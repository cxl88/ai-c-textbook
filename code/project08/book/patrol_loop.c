/* 程序名：patrol_loop.c
   功能：单路处理函数嵌套调用三个子函数，循环巡检 3 路（任务三） */
#include <stdio.h>

float to_temp(float v);                         // 电压换算为温度
int is_high(int n, float t, float limit);       // 判断是否高温
void record(int n, float v, float t);           // 记录告警
void check_probe(int n, float v, float limit);  // 处理一路探头

int main(void)
{
    int mode, n, i;                    // 模式、探头编号、循环变量
    float v, limit;                    // 电压、告警阈值

    printf("请输入告警阈值（℃）：");
    scanf("%f", &limit);
    printf("请选择模式（1 单点查询，2 批量巡检）：");
    scanf("%d", &mode);
    if (mode == 1)
    {
        printf("请输入探头编号和电压：");
        scanf("%d%f", &n, &v);
        check_probe(n, v, limit);      // 单点查询：调用一次
    }
    else if (mode == 2)
    {
        for (i = 1; i <= 3; i++)       // 批量巡检：循环调用 3 次
        {
            printf("请输入%d号探头的电压：", i);
            scanf("%f", &v);
            check_probe(i, v, limit);
        }
    }
    else
    {
        printf("没有这种模式！\n");
    }
    return 0;
}

void check_probe(int n, float v, float limit)  // 处理一路探头
{
    float t;

    t = to_temp(v);                    // 嵌套调用换算函数
    if (is_high(n, t, limit))          // 嵌套调用判断函数
    {
        record(n, v, t);               // 高温时调用记录函数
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
