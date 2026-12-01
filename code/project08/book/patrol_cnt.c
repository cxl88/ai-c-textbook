/* 程序名：patrol_cnt.c
   功能：统计高温路数（任务三 技能训练 2） */
#include <stdio.h>

float to_temp(float v);                        // 电压换算为温度
int is_high(int n, float t, float limit);      // 判断是否高温
void record(int n, float v, float t);          // 记录告警
int check_probe(int n, float v, float limit);  // 高温返回 1

int main(void)
{
    int mode, n, i;                    // 模式、探头编号、循环变量
    int count = 0;                     // 高温路数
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
            count = count + check_probe(i, v, limit);
        }
        printf("高温探头共%d路\n", count);
    }
    else
    {
        printf("没有这种模式！\n");
    }
    return 0;
}

int check_probe(int n, float v, float limit)  // 高温返回 1
{
    float t;

    t = to_temp(v);
    if (is_high(n, t, limit))
    {
        record(n, v, t);
        return 1;
    }
    return 0;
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
