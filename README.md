# Simulação Educacional de Ransomware

## 1. Objetivo
Demonstrar, em ambiente local e controlado, o funcionamento básico da criptografia de arquivos e sua recuperação por meio de uma chave.

## 2. Ferramentas utilizadas
- Python
- Biblioteca Cryptography
- Termux (Android)
- Git e GitHub

## 3. Estrutura do projeto
- `arquivos_teste/`: arquivos originais utilizados na demonstração.
- `scripts/`: scripts Python do projeto.
- `evidencias/arquivos_criptografados/`: cópias criptografadas.
- `evidencias/arquivos_recuperados/`: arquivos recuperados.
- `evidencias/inventario.txt`: inventário dos arquivos.
- `chave.key`: chave utilizada na criptografia e descriptografia.
- `mensagem_resgate.txt`: mensagem fictícia para fins educacionais.

## 4. Etapas realizadas
1. Criação de arquivos de teste.
2. Geração de uma chave criptográfica.
3. Criptografia de cópias dos arquivos.
4. Descriptografia dos arquivos utilizando a mesma chave.
5. Comparação dos arquivos originais com os recuperados.

## 5. Resultados
A demonstração foi concluída com sucesso. Os três arquivos foram criptografados e posteriormente recuperados.

A comparação com o comando `diff -r` não apresentou diferenças entre os arquivos originais e os recuperados.

## 6. Segurança e limitações
Este projeto é uma simulação educacional local. Não realiza invasão, propagação, persistência, ocultação ou transmissão de dados.

Os arquivos originais foram preservados durante os testes.

## 7. Aprendizados
- Uso de criptografia simétrica.
- Geração e utilização de chaves.
- Manipulação de arquivos com Python.
- Organização de evidências técnicas.
- Comparação e validação de arquivos recuperados.

## 8. Estudo teórico: Keylogger

### O que é?
Keylogger é um tipo de ferramenta capaz de registrar entradas realizadas pelo teclado. Pode ser utilizado de forma legítima em contextos autorizados de monitoramento, mas também pode ser empregado por criminosos para capturar informações digitadas sem consentimento.

### Como funciona?
De maneira geral, um Keylogger monitora entradas do teclado e registra as informações capturadas. Dependendo de sua implementação, os dados podem ser armazenados localmente ou enviados para outro sistema.

### Principais riscos
- Captura de senhas e credenciais.
- Exposição de informações pessoais.
- Comprometimento de contas.
- Roubo de dados confidenciais.

### Medidas de prevenção
- Utilizar antivírus e ferramentas de segurança atualizadas.
- Manter o sistema operacional atualizado.
- Evitar instalar programas de fontes desconhecidas.
- Não abrir anexos ou links suspeitos.
- Utilizar autenticação multifator.
- Verificar permissões e comportamentos suspeitos de aplicativos.

### Relação com o projeto
Neste trabalho, o Keylogger foi abordado por meio de estudo teórico, sem implementação ou captura real de entradas do teclado.

O objetivo foi compreender seu funcionamento geral, seus riscos e as principais medidas de prevenção.

## 9. Reflexão sobre defesa e prevenção

### Como essas ameaças podem chegar a um sistema?
Malwares podem utilizar vulnerabilidades em softwares desatualizados, arquivos maliciosos, downloads de fontes não confiáveis e técnicas de engenharia social, como phishing.

Falhas humanas, como abrir anexos suspeitos ou compartilhar credenciais, também podem facilitar incidentes de segurança.

### Medidas de proteção

**1. Antivírus e ferramentas de detecção**
- Utilizar soluções de segurança atualizadas.
- Realizar verificações periódicas.
- Investigar alertas e comportamentos suspeitos.

**2. Firewall**
- Controlar conexões de entrada e saída.
- Bloquear comunicações não autorizadas.
- Revisar regras de rede periodicamente.

**3. Sandboxing**
- Executar arquivos suspeitos em ambientes isolados.
- Evitar utilizar dados pessoais em testes.
- Impedir que experimentos afetem o sistema principal.

**4. Conscientização do usuário**
- Identificar mensagens de phishing.
- Evitar downloads desconhecidos.
- Não compartilhar senhas.
- Utilizar autenticação multifator.

**5. Backups**
- Manter cópias de segurança atualizadas.
- Armazenar backups em locais separados.
- Testar periodicamente a recuperação dos arquivos.

### Conclusão

A realização deste projeto demonstrou como a criptografia pode ser utilizada em uma simulação de ransomware e como arquivos podem ser recuperados com a chave correta.

O estudo teórico sobre Keylogger permitiu compreender os riscos relacionados à captura não autorizada de informações digitadas.

Concluo que a segurança digital depende tanto de ferramentas técnicas quanto de boas práticas dos usuários. Prevenção, monitoramento, atualizações e backups são fundamentais para reduzir os riscos.

## 10. Evidências do projeto

As imagens abaixo registram as etapas realizadas durante a simulação:

### 1. Criptografia dos arquivos
![Criptografia](images/01-criptografia.jpg)

### 2. Descriptografia dos arquivos
![Descriptografia](images/02-descriptografia.jpg)

### 3. Validação da recuperação
![Validação](images/03-validacao.jpg)

### 4. Repositório no GitHub
![GitHub](images/04-github.jpg)

### 5. Detalhes do repositório
![GitHub detalhes](images/05-github-detalhes.jpg)
