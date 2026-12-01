/* 程序名：cp_hanoi4.c
   功能：核对课堂练习：4 个盘子的汉诺塔要移动几次 */
#include <stdio.h>

int steps = 0;

void hanoi(int n, char from, char via, char to)
{
    if (n == 1)
    {
        steps++;
    }
    else
    {
        hanoi(n - 1, from, to, via);
        steps++;
        hanoi(n - 1, via, from, to);
    }
}

int main(void)
{
    hanoi(4, 'A', 'B', 'C');
    printf("%d\n", steps);
    return 0;
}
