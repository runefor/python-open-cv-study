import sys
from pathlib import Path

import cv2
import numpy as np


root_path = Path(__file__).resolve().parent
img_folder_path = Path(root_path / 'images')


# 마스크 영상을 이용한 영상 합성
src = cv2.imread(img_folder_path / 'airplane.bmp', cv2.IMREAD_COLOR)
mask = cv2.imread(img_folder_path / 'mask_plane.bmp', cv2.IMREAD_GRAYSCALE)
dst = cv2.imread(img_folder_path / 'field.bmp', cv2.IMREAD_COLOR)

if src is None or mask is None or dst is None:
    print('Image load failed!')
    sys.exit()
    
# dst = cv2.copyTo(src, mask) # 이렇게 하면, 배경이 사라지는 것을 볼 수 있다. 들판 이미지 위에 복사를 했기 때문에 비행기가 들판에서 날라가는 걸 보고 싶으면 아래 코드로 진행해야된다.
cv2.copyTo(src, mask, dst) # 마스크 영역만 들판 이미지 위에 복사한다.
# dst[mask > 0] = src[mask > 0] # numpy로 이렇게 작성할 수도 있다.

cv2.imshow('src', src)
cv2.imshow('dst', dst)
cv2.imshow('mask', mask)
cv2.waitKey()
cv2.destroyAllWindows()

# 알파 채널을 마스크 영상으로 이용
src = cv2.imread(img_folder_path /'cat.bmp', cv2.IMREAD_COLOR)
logo = cv2.imread(img_folder_path /'opencv-logo-white.png', cv2.IMREAD_UNCHANGED)

if src is None or logo is None:
    print('Image load failed!')
    sys.exit()

mask = logo[:, :, 3]    # mask는 알파 채널로 만든 마스크 영상
logo = logo[:, :, :-1]  # logo는 b, g, r 3채널로 구성된 컬러 영상
h, w = mask.shape[:2]
crop = src[10:10+h, 10:10+w]  # logo, mask와 같은 크기의 부분 영상 추출

cv2.copyTo(logo, mask, crop)
#crop[mask > 0] = logo[mask > 0]

cv2.imshow('src', src)
cv2.imshow('logo', logo)
cv2.imshow('mask', mask)
cv2.waitKey()
cv2.destroyAllWindows()