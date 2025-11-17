# 🚀 Deploy no EasyPanel - Guia Completo

## 📋 Sobre o EasyPanel

O EasyPanel é uma plataforma moderna de hospedagem que facilita o deploy de aplicações Docker. É perfeito para sua API!

---

## ⚡ Método 1: Deploy via GitHub (RECOMENDADO)

### Passo 1: Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome do repositório: `api-moldura-imagens`
3. Marque **"Public"**
4. Clique em **"Create repository"**

### Passo 2: Fazer Upload dos Arquivos

1. Extraia o arquivo `api-moldura-easypanel.zip`
2. Na página do repositório GitHub, clique em **"uploading an existing file"**
3. Arraste TODOS os arquivos:
   - `app.py`
   - `requirements.txt`
   - `Dockerfile`
   - `.dockerignore`
   - `docker-compose.yml`
4. Clique em **"Commit changes"**

### Passo 3: Conectar ao EasyPanel

1. Acesse seu painel EasyPanel
2. Clique em **"Create Project"** ou **"New Project"**
3. Nome do projeto: `api-moldura`
4. Clique em **"Create"**

### Passo 4: Adicionar Serviço

1. Dentro do projeto, clique em **"Add Service"**
2. Escolha **"App"**
3. Configure:
   - **Name**: `api-moldura`
   - **Source**: GitHub
   - **Repository**: Selecione `api-moldura-imagens`
   - **Branch**: `main` ou `master`
   - **Build Type**: Dockerfile
   - **Dockerfile Path**: `./Dockerfile`

### Passo 5: Configurar Porta e Domínio

1. Em **"Networking"**:
   - **Port**: `5000`
   - **Protocol**: HTTP
2. Em **"Domain"**:
   - Clique em **"Add Domain"**
   - Use o domínio fornecido pelo EasyPanel (ex: `api-moldura.easypanel.host`)
   - Ou configure seu domínio próprio

### Passo 6: Deploy

1. Clique em **"Deploy"**
2. Aguarde o build (2-3 minutos)
3. Quando o status ficar **"Running"**, sua API está no ar! ✅

### Passo 7: Obter URL

Sua URL será algo como:
```
https://api-moldura.easypanel.host/processar-moldura
```

Ou com seu domínio:
```
https://api.seu-dominio.com/processar-moldura
```

---

## ⚡ Método 2: Deploy via Docker Registry

### Passo 1: Build da Imagem Localmente

```bash
cd api-moldura
docker build -t api-moldura:latest .
```

### Passo 2: Push para Docker Hub

```bash
# Login no Docker Hub
docker login

# Tag da imagem
docker tag api-moldura:latest seu-usuario/api-moldura:latest

# Push
docker push seu-usuario/api-moldura:latest
```

### Passo 3: Deploy no EasyPanel

1. No EasyPanel, crie novo projeto
2. Adicione serviço tipo **"App"**
3. Escolha **"Docker Image"**
4. Imagem: `seu-usuario/api-moldura:latest`
5. Porta: `5000`
6. Deploy

---

## ⚡ Método 3: Deploy Direto (Upload de Arquivos)

Alguns painéis EasyPanel permitem upload direto:

1. Crie novo projeto
2. Escolha **"Upload Files"** ou **"Git"**
3. Faça upload do ZIP
4. Configure Dockerfile
5. Deploy

---

## 🔧 Configurações Avançadas

### Variáveis de Ambiente (Opcional)

No EasyPanel, em **"Environment Variables"**, adicione:

```
FLASK_ENV=production
PYTHONUNBUFFERED=1
MAX_WORKERS=2
```

### Health Check

Configure health check no EasyPanel:
- **Path**: `/health`
- **Port**: `5000`
- **Interval**: `30s`
- **Timeout**: `10s`

### Recursos

Configure recursos (opcional):
- **CPU**: 0.5 - 1 core
- **Memory**: 512MB - 1GB
- **Storage**: 1GB

### Auto Deploy

Ative **"Auto Deploy"** para que a API seja atualizada automaticamente quando você fizer push no GitHub.

---

## 🧪 Testar a API

Após o deploy, teste:

```bash
# Health check
curl https://sua-url.easypanel.host/health

# Informações
curl https://sua-url.easypanel.host/

# Processar imagem
curl -X POST https://sua-url.easypanel.host/processar-moldura \
  -H "Content-Type: application/json" \
  -d '{
    "foto_base64": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
    "moldura_linkURL": "https://files.manuscdn.com/user_upload_by_module/session_file/310419663029831784/aoYuAbOzRQbVABhN.png",
    "forma": "Círculo"
  }' \
  --output teste.png
```

---

## 📊 Monitoramento

### Ver Logs

No painel EasyPanel:
1. Acesse seu serviço `api-moldura`
2. Clique em **"Logs"**
3. Veja logs em tempo real

### Métricas

EasyPanel fornece métricas automáticas:
- CPU usage
- Memory usage
- Network traffic
- Request count

### Restart

Se precisar reiniciar:
1. Acesse o serviço
2. Clique em **"Restart"**

---

## 🔄 Atualizar a API

### Via GitHub (Automático)

1. Faça alterações no código localmente
2. Commit e push para GitHub
3. Se "Auto Deploy" estiver ativo, atualiza automaticamente
4. Senão, clique em **"Redeploy"** no EasyPanel

### Via Docker Image

1. Build nova imagem
2. Push para Docker Hub com mesma tag
3. No EasyPanel, clique em **"Redeploy"**

---

## 🌐 Domínio Personalizado

### Adicionar Seu Domínio

1. No EasyPanel, vá em **"Domains"**
2. Clique em **"Add Domain"**
3. Digite: `api.seu-dominio.com`
4. Configure DNS:
   - Tipo: `CNAME`
   - Nome: `api`
   - Valor: `fornecido-pelo-easypanel.com`
5. Aguarde propagação (até 24h)

### SSL Automático

EasyPanel configura SSL (HTTPS) automaticamente via Let's Encrypt!

---

## 🐛 Solução de Problemas

### Build Failed

**Causa**: Erro no Dockerfile ou dependências

**Solução**:
- Verifique logs de build
- Confirme que todos os arquivos estão no repositório
- Teste build localmente: `docker build -t teste .`

### Container Crashing

**Causa**: Erro na aplicação ou porta incorreta

**Solução**:
- Verifique logs do container
- Confirme que a porta é 5000
- Teste localmente: `docker run -p 5000:5000 api-moldura`

### 502 Bad Gateway

**Causa**: Container não está respondendo na porta correta

**Solução**:
- Verifique configuração de porta (deve ser 5000)
- Confirme que health check está passando
- Restart do serviço

### Out of Memory

**Causa**: Processamento de imagens grandes

**Solução**:
- Aumente memória do container (1GB recomendado)
- Configure no EasyPanel: Settings → Resources

---

## 💰 Custos

O EasyPanel geralmente oferece:
- **Plano Gratuito**: Recursos limitados
- **Plano Básico**: ~$5-10/mês
- **Plano Pro**: ~$20-30/mês

Verifique os planos disponíveis no seu EasyPanel.

---

## ✅ Checklist Final

- [ ] Arquivos enviados para GitHub
- [ ] Projeto criado no EasyPanel
- [ ] Serviço configurado com Dockerfile
- [ ] Porta 5000 configurada
- [ ] Domínio configurado
- [ ] Deploy realizado com sucesso
- [ ] Health check passando
- [ ] Teste de requisição funcionando
- [ ] SSL ativo (HTTPS)

---

## 📞 Suporte

- **Documentação EasyPanel**: https://easypanel.io/docs
- **Comunidade**: Discord do EasyPanel
- **GitHub Issues**: Para problemas com o código

---

## 🎯 Vantagens do EasyPanel

✅ Deploy simples via Docker  
✅ SSL automático  
✅ Logs em tempo real  
✅ Métricas integradas  
✅ Auto deploy via GitHub  
✅ Domínio personalizado  
✅ Health checks automáticos  
✅ Restart automático em caso de falha  

---

**Boa sorte com seu deploy! 🚀**

Sua API estará online 24/7 com alta disponibilidade!
