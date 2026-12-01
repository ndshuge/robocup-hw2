from pathlib import Path
import numpy as np
import cv2
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gaussian_kernel(size, sigma):
    # 二维高斯函数，最后把权重归一化
    r = size // 2
    kernel = np.zeros((size, size))
    for i in range(size):
        for j in range(size):
            kernel[i,j] = np.exp(-((i-r)**2+(j-r)**2)/(2*sigma**2))
    return kernel / kernel.sum()

def pad(img, r, mode):
    h,w = img.shape
    result = np.zeros((h+2*r,w+2*r), dtype=img.dtype)
    result[r:r+h,r:r+w] = img
    if mode == 'edge':
        for i in range(h+2*r):
            for j in range(w+2*r):
                result[i,j] = img[min(max(i-r,0),h-1),min(max(j-r,0),w-1)]
    return result

def filter_image(img, kernel):
    r = kernel.shape[0]//2
    padded = pad(img,r,'edge')
    result = np.zeros(img.shape)
    k = kernel.shape[0]
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            result[i,j] = np.sum(padded[i:i+k,j:j+k]*kernel)
    return result

def main():
    root = Path(__file__).resolve().parent
    img = cv2.imread(str(root/'sudoku.png'),cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError('sudoku.png')
    img = cv2.resize(img,(256,256))
    params = [(3,0.8),(5,1.2),(9,2.0)]
    out = root/'results'
    out.mkdir(exist_ok=True)
    fig, axes = plt.subplots(2,3,figsize=(10,6))
    for j,(k,sigma) in enumerate(params):
        g = gaussian_kernel(k,sigma)
        cv = cv2.getGaussianKernel(k,sigma)
        ref = cv@cv.T
        print(k,sigma,'max error:',np.abs(g-ref).max())
        for i,data in enumerate([g,ref]):
            axes[i,j].imshow(data,cmap='viridis',vmin=0,vmax=g.max())
            axes[i,j].set_title(('manual' if i==0 else 'OpenCV')+f' {k} sigma={sigma}')
    fig.tight_layout()
    fig.savefig(out/'kernels.png',dpi=150)
    plt.close(fig)
    fig,axes=plt.subplots(1,4,figsize=(12,4))
    axes[0].imshow(img,cmap='gray',vmin=0,vmax=255)
    axes[0].set_title('Original')
    for j,(k,s) in enumerate(params):
        result=filter_image(img,gaussian_kernel(k,s))
        axes[j+1].imshow(result,cmap='gray',vmin=0,vmax=255)
        axes[j+1].set_title(f'{k}x{k}, sigma={s}')
    for ax in axes: ax.axis('off')
    fig.tight_layout()
    fig.savefig(out/'blur.png',dpi=150)
    plt.close(fig)
    fig,axes=plt.subplots(1,3,figsize=(9,3))
    for ax,data,title in zip(axes,[img,pad(img,30,'zero'),pad(img,30,'edge')],['Original','Zero padding','Edge padding']):
        ax.imshow(data,cmap='gray',vmin=0,vmax=255)
        ax.set_title(title)
        ax.axis('off')
    fig.tight_layout()
    fig.savefig(out/'padding.png',dpi=150)
    plt.close(fig)

if __name__=='__main__':
    main()
