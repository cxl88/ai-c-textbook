/* 程序名：patrol_n.c
   功能：探头路数由键盘输入，作为参数传给巡检函数（任务三 拓展） */
#include <stdio.h>

float to_temp(float v);                         // 电压换算为温度
int is_high(int n, float t, float limit);       // 判断是否高温
void record(int n, float v, float t);           // 记录告警
void check_probe(int n, float v, float limit);  // 处理一路探头
void patrol(int i, int total, float limit);     // 递归巡检

int main(void)
{
    int mode, n, total;                // 模式、探头编号、探头路数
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
        printf("请输入探头路数：");
        scanf("%d", &total);
        patrol(1, total, limit);       // 路数作为参数传入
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

void patrol(int i, int total, float limit)
{
    float v;

    if (i > total)                     // 递归出口：各路都巡检完了
    {
        return;
    }
    printf("请输入%d号探头的电压：", i);
    scanf("%f", &v);
    check_probe(i, v, limit);          // 处理第 i 路
    patrol(i + 1, total, limit);       // 递归调用：巡检下一路
}
