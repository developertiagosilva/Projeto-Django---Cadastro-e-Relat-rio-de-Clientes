# Projeto Django - Cadastro e Relatório de Clientes

## Sobre o Projeto

Este projeto foi desenvolvido com foco didático para o aprendizado prático do framework Django utilizando Python e PostgreSQL.

O objetivo principal é compreender o fluxo completo de uma aplicação web, desde a criação de formulários HTML até a persistência e consulta de dados em banco de dados relacional.

## Conceitos Estudados

Durante o desenvolvimento deste projeto foram abordados os seguintes conceitos:

* Estrutura de projetos e aplicações Django
* Configuração de URLs do projeto e dos aplicativos
* Criação e utilização de Views
* Renderização de Templates HTML
* Utilização de arquivos estáticos (CSS)
* Criação de formulários HTML manuais
* Processamento de requisições GET e POST
* Utilização do CSRF Token para segurança
* Criação de Models com Django ORM
* Integração com PostgreSQL
* Migrations e gerenciamento de banco de dados
* Inserção de registros utilizando o ORM do Django
* Consulta de dados através do método `objects.all()`
* Envio de dados da View para os Templates
* Criação de relatórios dinâmicos utilizando Template Tags
* Navegação entre páginas através de URLs nomeadas

## Fluxo da Aplicação

```text
Usuário
    ↓
Formulário HTML
    ↓
View Django
    ↓
Model
    ↓
PostgreSQL
    ↓
Consulta de Dados
    ↓
Relatório HTML
```

## Funcionalidades

### Cadastro de Clientes

* Nome
* E-mail
* Telefone
* Data de Nascimento

### Relatório de Clientes

* Listagem completa dos registros cadastrados
* Consulta dos dados armazenados no PostgreSQL
* Exibição dinâmica através de templates Django

## Tecnologias Utilizadas

* Python
* Django
* PostgreSQL
* HTML5
* CSS3
* Django ORM

## Objetivo Educacional

Este projeto foi desenvolvido como laboratório de estudos para compreender a arquitetura MVC/MVT do Django, a comunicação entre templates, views e models, além da integração com banco de dados PostgreSQL utilizando boas práticas de desenvolvimento web.
