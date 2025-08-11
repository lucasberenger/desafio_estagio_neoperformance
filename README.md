# Desafio Estágio Neoperformance

### Tarefa 1 - Coleta de Dados

A resolução da primeira tarefa encontra-se na pasta "coleta_dados". A planilha com os dados coletados está nesse [link](https://docs.google.com/spreadsheets/d/1ClKbJJ4horyRbfhaJC_RsTjK4cOSYqhayv5csxT_Rvg/edit?usp=sharing).
Para melhor compatibilidade, o projeto está dockerizado. 
Para rodá-lo, basta seguir os seguintes passsos:

1. Confira se você tem instalado o [Docker](https://www.docker.com/products/docker-desktop/) e ele esteja sendo executado.

2. Abra o terminal dentro do diretório do projeto e rode o seguinte comando: ```docker build -t neoperformance_etl .```

3. Depois, basta rodar ```docker run -v $(pwd)/data:/data neoperformance_etl```. Esse comando iniciará o container, executará o script e irá salvar a planilha gerada na pasta data, que automaticamente será criada dentro de coleta_dados/.

### Tarefa 2 - Proposta de Automação na Cloud

Para essa tarefa, escolhi 4 serviços da GCP para utilizar, sendo eles: **Cloud Container Registry**, **Cloud Scheduler**, **Cloud Run** e **Cloud Storage**.

- O primeiro serviço, Cloud Container Registry, é necessário para fazer o upload da nossa imagem Docker.
- Depois, temos o Cloud Scheduler, que será o responsável por agendar a execução diária da ETL.
- O terceiro serviço rodará o container de forma serverless, quando acionado pelo Scheduler, executando o script. Para isso, é necessário que o container exponha uma porta HTTP, o que seria muito simples de fazer e eu faria com Fast API, criando um endpoint que executaria o script.
- Por último, o Storage será usado para armazenar o arquivo excel gerado. Além das planilhas, seria interessante também armazenar arquivos de log.

Diagrama 

![Diagrama Automação](images/image.png)

### Tarefa 3 - Limpeza de Dados

A resolução dessa tarefa está dentro da pasta "limpeza_dados". O arquivo main.py faz o tratamento dos dados e os salva em um arquivo Excel. Para obter a análise dos dados e as respostas das perguntas, o arquivo analise.py gera os dados no terminal.

1. Quais os 5 melhores produtos em termos de faturamento (Receita) - por mês?
R: Os 5 melhores produtos são: Celular, Disco, Xadrez, Bota e Mochila.

2. Quais os top 5 produtos que menos trazem cliques para o site, por mês?
R: Os 5 produtos que menos trazem cliques são: Carro, Moeda, Piano, Régua e Caneta.

3. Quais 5 produtos tem o melhor valor médio (Receita) por transação - no ano?
R: Os 5 produtos são: Apito, Caneta, Livro, Televisão e Moeda.

4. Existe algum outro insight, positivo ou negativo, que vale ser destacado?
R: Os produtos Bicicleta, Tênis, Óculos, Rádio, Clips e Caderno são os top 5 produtos que possuem um número alto de cliques, no entanto deixam a desejar na hora de converter em vendas. 


### Ferramentas utilizadas

- ChatGPT para análise auxílio de conceitos, ferramentas e revisão de código. 
- Documentação Python
- Pandas
- yfinance (lib para pegar dados do Yahoo Finance)
- RapidFuzz
