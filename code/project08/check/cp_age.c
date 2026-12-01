/* 程序名：cp_age.c
   功能：课堂练习参考答案：年龄问题（递归） */
#include <stdio.h>

int age(int n)
{
    if (n == 1)
    {
        return 10;
    }
    return age(n - 1) + 2;
}

int main(void)
{
    printf("第5个人%d岁\n", age(5));
    return 0;
}
