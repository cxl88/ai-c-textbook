/* 程序名：sum_r.c
   功能：用递归求 1+2+…+n（任务三 技能训练 1） */
#include <stdio.h>

int sum(int n);

int main(void)
{
    int n;

    printf("请输入n：");
    scanf("%d", &n);
    printf("1+2+…+%d = %d\n", n, sum(n));
    return 0;
}

int sum(int n)
{
    if (n == 1)                        // 递归出口
    {
        return 1;
    }
    return n + sum(n - 1);             // 递归关系
}
