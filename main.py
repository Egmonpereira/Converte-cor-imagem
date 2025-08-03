#https://www.delftstack.com/pt/howto/python/convert-image-to-grayscale-python/

from PIL import Image
import os, cv2, numpy

def gray():
    
    img = Image.open('Eu_Rancho.jpg')
    imgGray = img.convert('L')
    imgGray.save('Eu_Rancho_gray.jpg')

def threshold():
    #carregar a imagem
    name = input("Nome do arquivo com a extensao: ")
    image = cv2.imread(name)
    
    #converter a imagem para tons de cinza
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    #aplicar threshold
    ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    #exibir a imagem resultante
    cv2.imshow('Imagem ', thresh)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    os.system('clear')
    
    threshold()
