/* 程序名：calib.c
   功能：数组作参数：函数中修改了元素，主函数中的数组也随之改变 */
#include <stdio.h>

void calibrate(float v[], int n, float d);

int main(void)
{
    float v[3] = {1.85, 2.80, 2.55};   // 3 路测得的电压（V）
    int i;

    calibrate(v, 3, 0.05);             // 每路减去零点误差 0.05 V
    printf("校准后：");
    for (i = 0; i < 3; i++)
    {
        printf("%.2f ", v[i]);
    }
    printf("\n");
    return 0;
}

void calibrate(float v[], int n, float d)
{
    int i;

    for (i = 0; i < n; i++)
    {
        v[i] = v[i] - d;               // 改的是主函数中数组的元素
    }
}
