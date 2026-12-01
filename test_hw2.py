import unittest
import numpy as np
import cv2
from hw2 import gaussian_kernel, pad, filter_image

class Tests(unittest.TestCase):
    def test_kernel(self):
        for k,s in [(3,0.8),(5,1.2),(9,2.0)]:
            g=cv2.getGaussianKernel(k,s)
            np.testing.assert_allclose(gaussian_kernel(k,s),g@g.T,atol=1e-7)
    def test_padding(self):
        a=np.arange(1,5).reshape(2,2)
        np.testing.assert_array_equal(pad(a,1,'zero'),np.pad(a,1))
        np.testing.assert_array_equal(pad(a,1,'edge'),np.pad(a,1,mode='edge'))
    def test_filter(self):
        a=np.arange(25,dtype=float).reshape(5,5)
        k=gaussian_kernel(3,0.8)
        np.testing.assert_allclose(filter_image(a,k),cv2.filter2D(a,-1,k,borderType=cv2.BORDER_REPLICATE),atol=1e-6)

if __name__=='__main__': unittest.main()
