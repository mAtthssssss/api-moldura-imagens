import base64
import io
import requests
import numpy as np
from flask import Flask, request, jsonify, send_file
from PIL import Image, ImageDraw, ImageOps

# Inicializa a aplicação Flask
app = Flask(__name__)

# --- Funções Auxiliares para Manipulação de Imagem ---

def criar_mascara(tamanho, forma):
    """Cria uma máscara (preto e branco) na forma geométrica desejada."""
    mascara = Image.new('L', tamanho, 0)  # Imagem preta
    desenho = ImageDraw.Draw(mascara)
    
    # Desenha a forma em branco na máscara
    if forma.lower() == 'círculo' or forma.lower() == 'circulo':
        desenho.ellipse((0, 0, tamanho[0], tamanho[1]), fill=255)
    elif forma.lower() == 'quadrado':
        desenho.rectangle((0, 0, tamanho[0], tamanho[1]), fill=255)
    elif forma.lower() == 'triângulo' or forma.lower() == 'triangulo':
        pontos = [(tamanho[0] / 2, 0), (0, tamanho[1]), (tamanho[0], tamanho[1])]
        desenho.polygon(pontos, fill=255)
    elif forma.lower() == 'pentágono' or forma.lower() == 'pentagono':
        # Aproximação de um pentágono regular
        pontos = [
            (tamanho[0] / 2, 0), (0, tamanho[1] * 0.38), 
            (tamanho[0] * 0.2, tamanho[1]), (tamanho[0] * 0.8, tamanho[1]),
            (tamanho[0], tamanho[1] * 0.38)
        ]
        desenho.polygon(pontos, fill=255)
    elif forma.lower() == 'hexágono' or forma.lower() == 'hexagono':
        # Aproximação de um hexágono regular
        pontos = [
            (tamanho[0] * 0.25, 0), (tamanho[0] * 0.75, 0),
            (tamanho[0], tamanho[1] / 2), (tamanho[0] * 0.75, tamanho[1]),
            (tamanho[0] * 0.25, tamanho[1]), (0, tamanho[1] / 2)
        ]
        desenho.polygon(pontos, fill=255)
    else:  # Se a forma não for reconhecida, usa um quadrado por padrão
        desenho.rectangle((0, 0, tamanho[0], tamanho[1]), fill=255)
        
    return mascara


def detectar_area_branca(imagem):
    """
    Detecta a área branca (ou clara) na imagem onde a foto deve ser inserida.
    Retorna (x, y, largura, altura) da área detectada.
    """
    # Converter para array numpy
    img_array = np.array(imagem.convert('RGB'))
    
    # Detectar pixels brancos ou muito claros (RGB > 240)
    mascara_branco = np.all(img_array > 240, axis=2)
    
    # Encontrar coordenadas dos pixels brancos
    coords = np.argwhere(mascara_branco)
    
    if len(coords) == 0:
        # Se não encontrou área branca, retorna área central padrão
        return (
            int(imagem.width * 0.2),
            int(imagem.height * 0.2),
            int(imagem.width * 0.6),
            int(imagem.height * 0.6)
        )
    
    # Calcular bounding box
    y_min, x_min = coords.min(axis=0)
    y_max, x_max = coords.max(axis=0)
    
    largura = x_max - x_min
    altura = y_max - y_min
    
    return (int(x_min), int(y_min), int(largura), int(altura))


# --- Endpoint Principal da API ---

@app.route("/", methods=["GET"])
def home():
    """Endpoint de boas-vindas com informações sobre a API."""
    return jsonify({
        "mensagem": "API de Processamento de Imagens com Moldura",
        "versao": "2.2",
        "endpoint": "/processar-moldura",
        "metodo": "POST",
        "parametros_obrigatorios": ["foto_base64", "moldura_linkURL", "forma"],
        "parametros_opcionais": ["id", "angulo", "posicao_x", "posicao_y", "posicao_z", "tamanho_x", "tamanho_y", "tamanho_z"],
        "formas_disponiveis": ["Círculo", "Quadrado", "Triângulo", "Pentágono", "Hexágono"]
    })

@app.route("/processar-moldura", methods=["POST"])
def processar_moldura():
    """
    Processa uma foto aplicando uma moldura, forma, rotação e posicionamento.
    Retorna a imagem final ou um JSON de erro.
    """
    # 1. Validação dos dados de entrada
    if not request.json:
        return jsonify({"erro": "Corpo da requisição não é um JSON válido."}), 400

    dados = request.json
    campos_obrigatorios = ["foto_base64", "moldura_linkURL", "forma"]
    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({"erro": f"Campo obrigatório ausente: {campo}"}), 400

    # 2. Decodificar a foto principal (base64)
    try:
        foto_bytes = base64.b64decode(dados["foto_base64"])
        foto_principal = Image.open(io.BytesIO(foto_bytes)).convert("RGBA")
    except Exception as e:
        return jsonify({"erro": f"O 'foto_base64' não é uma imagem válida: {str(e)}"}), 400

    # 3. Baixar e abrir a imagem da moldura a partir da URL
    try:
        response = requests.get(dados["moldura_linkURL"], stream=True, timeout=10)
        response.raise_for_status()
        moldura_original = Image.open(response.raw).convert("RGBA")
    except requests.exceptions.RequestException as e:
        return jsonify({"erro": f"Não foi possível baixar a imagem da 'moldura_linkURL': {str(e)}"}), 400
    except Exception as e:
        return jsonify({"erro": f"A URL fornecida não contém uma imagem válida: {str(e)}"}), 400

    # 4. Obter parâmetros
    angulo = dados.get("angulo", 0)
    forma = dados.get("forma", "quadrado")
    
    # 5. Detectar ou usar área especificada para a foto
    tamanho_x = dados.get("tamanho_x", None)
    tamanho_y = dados.get("tamanho_y", None)
    posicao_x = dados.get("posicao_x", None)
    posicao_y = dados.get("posicao_y", None)
    
    if tamanho_x is None or tamanho_y is None or posicao_x is None or posicao_y is None:
        # Detectar área branca automaticamente
        x_det, y_det, w_det, h_det = detectar_area_branca(moldura_original)
        
        if tamanho_x is None:
            tamanho_x = w_det
        if tamanho_y is None:
            tamanho_y = h_det
        if posicao_x is None:
            posicao_x = x_det
        if posicao_y is None:
            posicao_y = y_det
    
    tamanho_x = int(tamanho_x)
    tamanho_y = int(tamanho_y)
    posicao_x = int(posicao_x)
    posicao_y = int(posicao_y)
    
    # 6. Processar a foto
    # Redimensionar mantendo proporção ou forçando tamanho
    foto_processada = foto_principal.resize((tamanho_x, tamanho_y), Image.Resampling.LANCZOS)
    
    # Aplicar máscara de forma
    mascara = criar_mascara(foto_processada.size, forma)
    foto_processada.putalpha(mascara)
    
    # Rotacionar se necessário
    if angulo != 0:
        foto_processada = foto_processada.rotate(angulo, expand=True, resample=Image.Resampling.BICUBIC)
        # Ajustar posição para manter centralizado após rotação
        diff_x = (foto_processada.width - tamanho_x) // 2
        diff_y = (foto_processada.height - tamanho_y) // 2
        posicao_x -= diff_x
        posicao_y -= diff_y
    
    # 7. Compor imagem final
    # Criar máscara para tornar a área branca da moldura transparente
    moldura_array = np.array(moldura_original.convert('RGB'))
    mascara_branco = np.all(moldura_array > 240, axis=2)  # Detectar pixels brancos
    
    # Criar nova moldura com transparência na área branca
    moldura_com_transparencia = moldura_original.copy()
    alpha = np.array(moldura_com_transparencia.split()[3])  # Canal alpha existente
    alpha[mascara_branco] = 0  # Tornar área branca transparente
    moldura_com_transparencia.putalpha(Image.fromarray(alpha))
    
    # Criar tela final
    resultado = Image.new("RGBA", moldura_original.size, (255, 255, 255, 255))
    
    # Colar a foto
    resultado.paste(foto_processada, (posicao_x, posicao_y), foto_processada)
    
    # Colar a moldura (com área branca transparente) por cima
    resultado.paste(moldura_com_transparencia, (0, 0), moldura_com_transparencia)
    
    # 8. Retornar a imagem resultante
    buffer = io.BytesIO()
    resultado.save(buffer, format="PNG")
    buffer.seek(0)

    return send_file(buffer, mimetype='image/png', as_attachment=False)

# --- Execução do Servidor ---

if __name__ == "__main__":
    # Executa o servidor acessível publicamente
    app.run(host="0.0.0.0", port=5000, debug=False)
