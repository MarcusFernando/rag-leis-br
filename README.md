# Consulta de legislação com busca híbrida e MCP

[![testes](https://github.com/MarcusFernando/rag-leis-br/actions/workflows/testes.yml/badge.svg?branch=main)](https://github.com/MarcusFernando/rag-leis-br/actions/workflows/testes.yml)

Projeto de portfólio. Implementação preparada por worker de IA sob direção de Marcus Fernando; não há declaração de desenvolvimento integral sem assistência. O projeto busca trechos: não é resposta jurídica, não substitui conferência profissional e não certifica vigência, atualidade, integralidade nem exatidão de conversão/OCR.

## O que contém

Índice de 6.028 trechos de dez normas; busca vetorial e BM25 com fusão, seguida de deduplicação por artigo; ferramentas MCP `buscar_lei` e `citar_artigo` por stdio. Retornos incluem trecho, título, artigo, URL oficial, tipo de origem, hash e, para itens do acervo, commit. Nos complementos oficiais há data de captura e hash, não commit do acervo. A consulta por título usa correspondência parcial; verifique a norma retornada. Artigos longos podem ocupar vários trechos, e citações são limitadas a 20 trechos.

Os dados são textos reais de atos oficiais públicos, não dados sintéticos; podem incluir nomes de signatários. O índice é uma fotografia, não é atualizado por este candidato. Ponteiros oficiais não garantem que o conteúdo convertido seja a edição em vigor. A primeira execução da busca pode baixar um modelo; exige rede e depende do repositório do modelo. Mudanças do modelo ou bibliotecas podem alterar resultados. Não há gerador de respostas nem sistema de atualização neste candidato.

## Como executar

Requer Python 3.11 ou 3.12 e os pacotes especificados. Em ambiente virtual:

    python -m venv .venv
    . .venv/bin/activate
    pip install -r requirements.txt
    python -m unittest -v
    python servidor.py

O último comando inicia servidor MCP em stdio, para ser invocado por cliente MCP, não é uma interface de linha de comando interativa. Configure o cliente para executar `python servidor.py` no diretório deste projeto usando o Python do ambiente virtual. O teste de protocolo inicia um cliente real e exercita as duas ferramentas. Não exponha o processo em rede sem autenticação e avaliação de segurança próprias.

## Fonte e direitos dos dados

Oito normas derivam do acervo público https://github.com/ctresb/leis no commit `2dac3a272eed1121f8dc38aab80fe563d713656d`. O arquivo `LICENCA-ACERVO.txt`, no mesmo commit, diz que a licença MIT cobre os scripts do acervo e que textos das normas são atos oficiais não protegidos por direito autoral, citando incorretamente o art. 8º, I, da Lei 9.610/1998. O inciso pertinente aos textos de leis e demais atos oficiais é o art. 8º, IV. Veja também https://www.planalto.gov.br/ccivil_03/leis/l9610.htm . A licença do acervo não é automaticamente licença deste código.

Os outros dois documentos foram capturados diretamente da Câmara: Lei 9.609, publicação original https://www2.camara.leg.br/legin/fed/lei/1998/lei-9609-19-fevereiro-1998-364738-publicacaooriginal-1-pl.html , e LC 214, texto indicado como atualizado https://www2.camara.leg.br/legin/fed/leicom/2025/leicomplementar-214-16-janeiro-2025-796905-normaatualizada-pl.html . Os hashes e horários de captura constam em cada metadado do índice; não se atribui o texto desses complementos ao commit do acervo. As URLs oficiais específicas das demais normas constam em seus metadados e nos resultados das consultas.

O fastembed utiliza versão ONNX quantizada distribuída em `qdrant/paraphrase-multilingual-MiniLM-L12-v2-onnx-Q`; verifique também os termos desse artefato. Modelo de embeddings: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, licenciado Apache-2.0 segundo https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 . O modelo e as dependências não estão incluídos no repositório; consulte suas respectivas licenças.

## Avaliação e limites

Em 31/10/2026, gate independente C com escopo restrito avaliou dez perguntas pré-definidas: 9/10 no top-5, limiar 8/10; a pergunta 4, definição de empregado, falhou (alvo CLT art. 3º). O gate não certificou vigência, atualização semanal real ou execução futura. Essa é uma amostra pequena, não uma medida geral de qualidade. A avaliação da adaptação local está em `GOLDEN-RESULTADO.json`: são dez casos, não novo gate independente. Não houve reranker nem avaliação de respostas geradas.

Houve pull do acervo registrado no reflog em 08/11/2026, mas o reflog, sozinho, não prova que toda a rotina semanal terminou com sucesso. Não amplie por isso o escopo do gate histórico.

## Estado

Publicado como portfólio em 09/12/2026, depois de revisão independente; sem integração com outros sistemas. O código do projeto está sob a licença MIT em `LICENSE`. A licença do acervo de terceiros está separada em `LICENCA-ACERVO.txt`; seu aviso é preservado sem edição.
