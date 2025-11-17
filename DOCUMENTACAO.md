# 📸 API de Processamento de Imagens com Moldura

## 🌐 URL Pública da API

**Endpoint Principal:**
```
https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura
```

**Método HTTP:** `POST`

**Content-Type:** `application/json`

---

## 📋 Descrição

Esta API permite processar imagens aplicando molduras personalizadas com controle total sobre forma, rotação, posição e tamanho. A imagem original é enviada em formato base64, e a moldura é carregada a partir de uma URL.

---

## 🔧 Parâmetros da Requisição

### Campos Obrigatórios

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `foto_base64` | String | Imagem em formato base64 (sem o prefixo `data:image/...`) |
| `moldura_linkURL` | String | URL pública da imagem da moldura (PNG com transparência recomendado) |
| `forma` | String | Forma geométrica do recorte da foto |

### Campos Opcionais

| Campo | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `id` | String | - | Identificador personalizado para a requisição |
| `angulo` | Number | 0 | Ângulo de rotação da foto em graus (0-360) |
| `posicao_x` | Number | 0 | Deslocamento horizontal da foto em pixels |
| `posicao_y` | Number | 0 | Deslocamento vertical da foto em pixels |
| `posicao_z` | Number | 0 | Reservado para uso futuro (profundidade) |
| `tamanho_x` | Number | Largura original | Largura da foto processada em pixels |
| `tamanho_y` | Number | Altura original | Altura da foto processada em pixels |
| `tamanho_z` | Number | 1 | Reservado para uso futuro (escala 3D) |

### Formas Disponíveis

A API suporta as seguintes formas geométricas para o recorte da foto:

- `Círculo` ou `circulo`
- `Quadrado`
- `Triângulo` ou `triangulo`
- `Pentágono` ou `pentagono`
- `Hexágono` ou `hexagono`

**Nota:** Se uma forma inválida for fornecida, a API usará `Quadrado` como padrão.

---

## 📤 Exemplo de Requisição

### JSON de Requisição

```json
{
  "foto_base64": "/9j/4AAQSkZJRgABAQEAYABgAAD...",
  "id": "foto-perfil-001",
  "moldura_linkURL": "https://exemplo.com/moldura-dourada.png",
  "forma": "Círculo",
  "angulo": 15,
  "posicao_x": 10,
  "posicao_y": 10,
  "posicao_z": 0,
  "tamanho_x": 500,
  "tamanho_y": 500,
  "tamanho_z": 1
}
```

### Exemplo com cURL

```bash
curl -X POST https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura \
  -H "Content-Type: application/json" \
  -d '{
    "foto_base64": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
    "moldura_linkURL": "https://files.manuscdn.com/user_upload_by_module/session_file/310419663029831784/aoYuAbOzRQbVABhN.png",
    "forma": "Círculo",
    "angulo": 0,
    "tamanho_x": 400,
    "tamanho_y": 400
  }' \
  --output resultado.png
```

### Exemplo com Python

```python
import requests
import base64
import json

# Converter imagem local para base64
with open("minha_foto.jpg", "rb") as f:
    foto_base64 = base64.b64encode(f.read()).decode('utf-8')

# Preparar dados da requisição
dados = {
    "foto_base64": foto_base64,
    "id": "teste-001",
    "moldura_linkURL": "https://files.manuscdn.com/user_upload_by_module/session_file/310419663029831784/aoYuAbOzRQbVABhN.png",
    "forma": "Hexágono",
    "angulo": 30,
    "posicao_x": 20,
    "posicao_y": 20,
    "tamanho_x": 600,
    "tamanho_y": 600
}

# Enviar requisição
response = requests.post(
    "https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura",
    headers={"Content-Type": "application/json"},
    data=json.dumps(dados)
)

# Salvar imagem resultante
if response.status_code == 200:
    with open("resultado.png", "wb") as f:
        f.write(response.content)
    print("✅ Imagem processada com sucesso!")
else:
    print(f"❌ Erro: {response.json()}")
```

### Exemplo com JavaScript (Node.js)

```javascript
const fs = require('fs');
const axios = require('axios');

// Converter imagem para base64
const imagemBuffer = fs.readFileSync('minha_foto.jpg');
const fotoBase64 = imagemBuffer.toString('base64');

// Dados da requisição
const dados = {
  foto_base64: fotoBase64,
  id: 'teste-001',
  moldura_linkURL: 'https://files.manuscdn.com/user_upload_by_module/session_file/310419663029831784/aoYuAbOzRQbVABhN.png',
  forma: 'Círculo',
  angulo: 0,
  posicao_x: 0,
  posicao_y: 0,
  tamanho_x: 500,
  tamanho_y: 500
};

// Enviar requisição
axios.post(
  'https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura',
  dados,
  { 
    headers: { 'Content-Type': 'application/json' },
    responseType: 'arraybuffer'
  }
)
.then(response => {
  fs.writeFileSync('resultado.png', response.data);
  console.log('✅ Imagem processada com sucesso!');
})
.catch(error => {
  console.error('❌ Erro:', error.response?.data || error.message);
});
```

---

## 📥 Resposta da API

### Sucesso (HTTP 200)

**Content-Type:** `image/png`

A resposta será a imagem processada em formato PNG, pronta para ser salva ou exibida.

### Erro (HTTP 400)

**Content-Type:** `application/json`

```json
{
  "erro": "Descrição detalhada do erro"
}
```

#### Possíveis Mensagens de Erro

| Erro | Causa |
|------|-------|
| `Corpo da requisição não é um JSON válido` | O corpo da requisição não está em formato JSON |
| `Campo obrigatório ausente: [campo]` | Um dos campos obrigatórios não foi enviado |
| `O 'foto_base64' não é uma imagem válida` | A string base64 está corrompida ou não é uma imagem |
| `Não foi possível baixar a imagem da 'moldura_linkURL'` | A URL da moldura está inacessível ou inválida |
| `A URL fornecida não contém uma imagem válida` | O conteúdo da URL não é uma imagem válida |

---

## 🎨 Dicas de Uso

### Molduras Recomendadas

Para melhores resultados, use molduras com:
- **Formato PNG** com canal alpha (transparência)
- **Centro transparente** para que a foto apareça
- **Resolução alta** (mínimo 800x800 pixels)
- **Fundo transparente** ao redor da moldura

### Otimização de Tamanho

Para evitar arquivos muito grandes:
- Redimensione a foto antes de converter para base64
- Use molduras otimizadas (PNG comprimido)
- Considere tamanhos entre 400x400 e 800x800 pixels para web

### Combinações Criativas

Experimente diferentes combinações:
- **Círculo + Ângulo 0°** → Foto de perfil clássica
- **Hexágono + Ângulo 30°** → Design moderno e geométrico
- **Quadrado + Ângulo 45°** → Efeito diamante
- **Triângulo + Posicionamento** → Composições artísticas

---

## 🔒 Limitações e Considerações

- **Tamanho Máximo:** Recomenda-se imagens base64 de até 5MB
- **Timeout:** A API tem timeout de 30 segundos por requisição
- **Formato de Saída:** Sempre PNG (suporta transparência)
- **Disponibilidade:** Este é um servidor temporário para demonstração

---

## 🧪 Testando a API

Um script de teste completo está disponível em `teste_api.py`. Para executá-lo:

```bash
python3 teste_api.py
```

O script irá:
1. Converter uma imagem local para base64
2. Testar 4 configurações diferentes (Círculo, Quadrado, Hexágono, Triângulo)
3. Salvar as imagens resultantes
4. Exibir um relatório de sucesso/falha

---

## 📞 Suporte

Para dúvidas, sugestões ou relatar problemas, entre em contato através do repositório do projeto.

---

## 📄 Licença

Esta API foi criada para fins de demonstração e uso educacional.

---

**Versão:** 2.0  
**Última Atualização:** Novembro 2025
