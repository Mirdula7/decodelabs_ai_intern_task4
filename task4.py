import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_path = "sample.png"

image = cv2.imread(image_path)

if image is None:
	print("Image not found!")
	exit()

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, processed_image = cv2.threshold(
	gray_image,
	0,
	255,
	cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

recognized_text = pytesseract.image_to_string(processed_image)

print("\n----- Extracted Text -----\n")
print(recognized_text)

cv2.imshow("Original Image", image)
cv2.imshow("Processed Image", processed_image)

cv2.waitKey(0)
cv2.destroyAllWindows()