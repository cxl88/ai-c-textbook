/* 程序名：hanoi.c
   功能：用递归求解汉诺塔问题，输出移动步骤 */
#include <stdio.h>

void hanoi(int n, char from, char via, char to);

int main(void)
{
    hanoi(3, 'A', 'B', 'C');           // 把 3 个盘子从 A 柱移到 C 柱
    return 0;
}

void hanoi(int n, char from, char via, char to)
{
    if (n == 1)                         // 只有 1 个盘子：直接移动
    {
        printf("%c → %c\n", from, to);
    }
    else
    {
        hanoi(n - 1, from, to, via);    // 先把上面 n-1 个移到中间柱
        printf("%c → %c\n", from, to);  // 再把最大的移到目标柱
        hanoi(n - 1, via, from, to);    // 最后把 n-1 个移到目标柱
    }
}
