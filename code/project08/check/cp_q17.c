/* 程序名：cp_q17.c
   功能：实训巩固第 17 题参考答案：用递归把正整数逆序输出 */
#include <stdio.h>

void rev(int n);

int main(void)
{
    int n;

    printf("请输入一个正整数：");
    scanf("%d", &n);
    rev(n);
    printf("\n");
    return 0;
}

void rev(int n)
{
    printf("%d", n % 10);              // 先输出个位
    if (n / 10 > 0)                    // 还有更高位，就逆序输出它们
    {
        rev(n / 10);
    }
}
