/* 程序名：leap.c
   功能：用函数判断闰年，输出一段年份中的闰年（任务一 技能训练 3） */
#include <stdio.h>

int is_leap(int y);                    // 是闰年返回 1，否则返回 0

int main(void)
{
    int a, b, y;

    printf("请输入起止年份：");
    scanf("%d%d", &a, &b);
    for (y = a; y <= b; y++)
    {
        if (is_leap(y))
        {
            printf("%d ", y);
        }
    }
    printf("\n");
    return 0;
}

int is_leap(int y)
{
    if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)
    {
        return 1;
    }
    else
    {
        return 0;
    }
}
