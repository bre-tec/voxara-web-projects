# Remove as 2 linhas horizontais (marcas de fôrma) da textura de concreto gerada por materiais.py.
# Na V2 elas foram tiradas porque, em tamanho grande, pareciam emenda de imagem repetida.
# Uso: python3 limpar_concreto.py PASTA_DAS_IMAGENS
import sys
import numpy as np, cv2

pasta = sys.argv[1]
for largura, linhas in (('1200', [533, 1066]), ('640', [284, 568])):
    arq = f'{pasta}/concreto-{largura}.webp'
    im = cv2.imread(arq)
    r = 4 if largura == '1200' else 3
    mascara = np.zeros(im.shape[:2], np.uint8)
    for y in linhas:
        mascara[y - r:y + r + 1] = 255
    out = cv2.inpaint(im, mascara, 7, cv2.INPAINT_TELEA)
    for y in linhas:  # devolve o grão: copia o detalhe fino de uma faixa vizinha
        fonte = im[y - 3 * r - 2:y - r - 1]
        detalhe = fonte.astype(int) - cv2.blur(fonte, (15, 15)).astype(int)
        out[y - r:y + r + 1] = np.clip(out[y - r:y + r + 1].astype(int) + detalhe, 0, 255).astype(np.uint8)
    cv2.imwrite(arq, out, [cv2.IMWRITE_WEBP_QUALITY, 82])
print('ok')
