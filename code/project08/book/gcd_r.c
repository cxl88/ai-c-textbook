/* 程序名：gcd_r.c
   功能：用递归实现辗转相除法，求最大公约数（任务三 技能训练 3） */
#include <stdio.h>

int gcd(int a, int b);

int main(void)
{
    int a, b;

    printf("请输入两个正整数：");
    scanf("%d%d", &a, &b);
    printf("%d和%d的最大公约数是%d\n", a, b, gcd(a, b));
    return 0;
}

int gcd(int a, int b)
{
    if (b == 0)                        // 余数为 0：a 就是答案
    {
        return a;
    }
    return gcd(b, a % b);              // 用除数和余数继续求
}
