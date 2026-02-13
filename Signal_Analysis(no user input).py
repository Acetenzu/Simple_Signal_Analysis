import numpy as np
from scipy.fftpack import fft, ifft
import matplotlib.pyplot as plt
from matplotlib.pylab import mpl
from matplotlib.widgets import Slider

plt.rcParams['font.sans-serif'] = ['Arial Unicode MS'] #顯示中文
mpl.rcParams['axes.unicode_minus'] = False #顯示負號

#採樣點選擇1400個，因為設置的信號頻率分量最高為600赫茲，根據採樣定理和采樣頻率要大於信號頻率
#因為時間長度設為1秒，所以採樣頻率(Sampling Rate)也是1400Hz
x = np.linspace(0, 1, 1400) #在0到1秒切出1400個時間點

#設置需要採樣的信號，頻率分量有200, 400和600
y = 7*np.sin(2*np.pi*200*x) + 5*np.sin(2*np.pi*400*x) + 3*np.sin(2*np.pi*600*x)

fft_y = fft(y) #快速傅立葉轉換，fft_y是一個複數
print(len(fft_y))
print(fft_y[0:5])

N = 1400
x = np.arange(N) #頻率個數
half_x = x[range(int(N/2))] #取一半區間

abs_y = np.abs(fft_y) #取複數的絕對值，即該頻率成分的強度
angle_y = np.angle(fft_y) #取複數的角度（計算相位）
normalization_y = abs_y / N #得到真實的物理振幅。因為FFT計算出來的數值會隨著採樣點數N變大而變大
normalization_half_y = normalization_y[range(int(N/2))] #由於對稱性，只取一半區間(單邊頻譜)

plt.subplot(231)
plt.plot(x, y)
plt.title("Original Wave")

plt.subplot(232)
plt.plot(x[0:50], y[0:50])
plt.title("Original Wave(First 50 Samples)")

plt.subplot(233)
plt.plot(x, fft_y, 'black')
plt.title("Bilateral Amplitude Spectrum(Unnormalized)", fontsize = 9, color = "red")

plt.subplot(234)
plt.plot(x, angle_y, 'violet')
plt.title("Bilateral Phase Spectrum(Unnormalized)", fontsize = 9, color = "violet")

plt.subplot(235)
plt.plot(x, normalization_y, "g")
plt.title("Bilateral Amplitude Spectrum(Normalized)", fontsize = 9, color = "green")

plt.subplot(236)
plt.plot(half_x, normalization_half_y, "blue")
plt.title("Unilateral Amplitude Spectrum(Normalized)", fontsize = 9, color = "blue")

plt.show()
