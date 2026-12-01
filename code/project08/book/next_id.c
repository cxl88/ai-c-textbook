/* 程序名：next_id.c
   功能：用静态局部变量生成记录编号（任务四 技能训练 1） */
#include <stdio.h>

int next_id(void);

int main(void)
{
    int i;

    for (i = 1; i <= 3; i++)
    {
        printf("新记录的编号：%d\n", next_id());
    }
    return 0;
}

int next_id(void)
{
    static int id = 1000;              // 只在第一次调用之前赋初值

    id++;
    return id;
}
