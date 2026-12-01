/* 程序名：pass_cnt.c
   功能：数组和及格线作参数，统计及格人数（任务二 技能训练 3） */
#include <stdio.h>

int count_pass(int s[], int n, int line);

int main(void)
{
    int s[6], i, line;

    printf("请输入6个成绩：");
    for (i = 0; i < 6; i++)
    {
        scanf("%d", &s[i]);
    }
    printf("请输入及格线：");
    scanf("%d", &line);
    printf("及格人数：%d\n", count_pass(s, 6, line));
    return 0;
}

int count_pass(int s[], int n, int line)
{
    int i, c = 0;

    for (i = 0; i < n; i++)
    {
        if (s[i] >= line)
        {
            c++;
        }
    }
    return c;
}
