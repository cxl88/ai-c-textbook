/* 程序名：cp_cube.c
   功能：课堂练习参考答案：求立方的函数 */
#include <stdio.h>

int cube(int x)
{
    return x * x * x;
}

int main(void)
{
    printf("%d %d\n", cube(3), cube(-2));
    return 0;
}
