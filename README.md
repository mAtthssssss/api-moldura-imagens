# 🖼️ API de Processamento de Molduras em Imagens

## 🚀 Início Rápido

### URL da API
```
https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura
```

### Exemplo Básico (cURL)
```bash
curl -X POST https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/processar-moldura \
  -H "Content-Type: application/json" \
  -d '{
    "foto_base64": "SUA_IMAGEM_EM_BASE64",
    "moldura_linkURL": "https://files.manuscdn.com/user_upload_by_module/session_file/310419663029831784/aoYuAbOzRQbVABhN.png",
    "forma": "Círculo",
    "angulo": 0,
    "tamanho_x": 500,
    "tamanho_y": 500
  }' \
  --output resultado.png
```

## 📦 Arquivos Incluídos

- **`app.py`** - Código-fonte da API Flask
- **`teste_api.py`** - Script de teste automatizado
- **`DOCUMENTACAO.md`** - Documentação completa da API
- **`exemplo_n8n.json`** - Configuração para n8n
- **`foto_teste.jpg`** - Imagem de exemplo para testes

## 🎯 Parâmetros Principais

### Obrigatórios
- `foto_base64` - Imagem em base64
- `moldura_linkURL` - URL da moldura (PNG transparente)
- `forma` - Círculo, Quadrado, Triângulo, Pentágono, Hexágono

### Opcionais
- `angulo` - Rotação em graus (padrão: 0)
- `tamanho_x` - Largura em pixels (padrão: largura original)
- `tamanho_y` - Altura em pixels (padrão: altura original)
- `posicao_x` - Deslocamento horizontal (padrão: 0)
- `posicao_y` - Deslocamento vertical (padrão: 0)

## 🧪 Testar a API

Execute o script de teste incluído:

```bash
python3 teste_api.py
```

Isso irá gerar 4 imagens de exemplo com diferentes configurações.

## 📚 Documentação Completa

Consulte o arquivo **`DOCUMENTACAO.md`** para:
- Exemplos em Python, JavaScript e cURL
- Lista completa de parâmetros
- Tratamento de erros
- Dicas de otimização

## 🔧 Uso com n8n

Importe o arquivo **`exemplo_n8n.json`** no seu workflow n8n para integração rápida.

### Estrutura do JSON para n8n:

```json
{
  "foto_base64": "{{ $json.data.base64 }}",
  "id": "{{ $('Dados').item.json.id }}",
  "moldura_linkURL": "URL_DA_SUA_MOLDURA",
  "forma": "Círculo",
  "angulo": 0,
  "posicao_x": 0,
  "posicao_y": 0,
  "posicao_z": 0,
  "tamanho_x": 500,
  "tamanho_y": 500,
  "tamanho_z": 1
}
```

## 🎨 Formas Disponíveis

| Forma | Descrição |
|-------|-----------|
| `Círculo` | Recorte circular perfeito |
| `Quadrado` | Recorte quadrado/retangular |
| `Triângulo` | Recorte triangular |
| `Pentágono` | Recorte pentagonal |
| `Hexágono` | Recorte hexagonal |

## 💡 Exemplos de Uso

### 1. Foto de Perfil Circular
```json
{
  "forma": "Círculo",
  "angulo": 0,
  "tamanho_x": 400,
  "tamanho_y": 400
}
```

### 2. Design Moderno com Hexágono
```json
{
  "forma": "Hexágono",
  "angulo": 30,
  "tamanho_x": 600,
  "tamanho_y": 600
}
```

### 3. Efeito Diamante
```json
{
  "forma": "Quadrado",
  "angulo": 45,
  "tamanho_x": 500,
  "tamanho_y": 500
}
```

## ⚠️ Notas Importantes

- A API retorna sempre imagens em formato **PNG**
- Use molduras com **fundo transparente** para melhores resultados
- Tamanho recomendado: **400x400 a 800x800 pixels**
- Timeout da requisição: **30 segundos**

## 🌐 Status da API

Verifique se a API está online acessando:
```
https://5000-ide5mgqgjkt6uujoo5qsx-841ce496.manusvm.computer/
```

Você verá uma resposta JSON com informações sobre a API.

---

**Versão:** 2.0  
**Criado com:** Python, Flask, Pillow
