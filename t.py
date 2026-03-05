import numpy as np
from scipy.stats import linregress
import scipy.stats as stats



def q1():
    # 数据
    x1 = np.array([-1, -1, -1, -1, 1, 1, 1, 1])
    x2 = np.array([-1, -1, 1, 1, -1, -1, 1, 1])
    x3 = np.array([-1, 1, -1, 1, -1, 1, -1, 1])
    y = np.array([407, 421, 322, 371, 230, 243, 250, 259])

    # 计算回归系数
    slope1, intercept1, r_value1, p_value1, std_err1 = linregress(x1, y)
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(x2, y)
    slope3, intercept3, r_value3, p_value3, std_err3 = linregress(x3, y)

    # 打印回归方程
    print("y = {:.2f}*z1 + {:.2f}*z2 + {:.2f}*z3 + {:.2f}".format(slope1, slope2, slope3, intercept1))
    return slope1, slope2, slope3, intercept1


def q2(slope1, slope2, slope3, intercept1):
    # 中心点试验结果
    center_y = np.array([417, 401, 455, 439])

    # 计算预测值
    center_y_predict = slope1 * 0 + slope2 * 0 + slope3 * 0 + intercept1

    # 计算t值
    t = abs(center_y_predict - center_y.mean()) / (center_y.std() / np.sqrt(len(center_y)))

    # 计算p值
    p = 2 * (1 - stats.t.cdf(t, df=len(center_y) - 1))

    # 检验
    if p < 0.05:
        print('在0.05的显著性水平下，拒绝原假设，一次回归方程不适合')
    else:
        print('在0.05的显著性水平下，接受原假设，一次回归方程适合')


if __name__ == '__main__':
    slope1, slope2, slope3, intercept1 = q1()
    q2(slope1, slope2, slope3, intercept1)
