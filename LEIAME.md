# Senha Forte — camada educativa

Design do Claude Design + conteúdo e busca do projeto, já mesclados.

## Rodar

    pip install --upgrade "streamlit>=1.64"
    streamlit run app.py

**Exige Streamlit 1.64 ou mais novo.** A 1.63 não tem `st.space()` nem `key=`
em expander, e o app quebra com AttributeError.

## Arquivos

- `.streamlit/config.toml` — o tema (cores, fontes, tamanhos, cantos). Sozinho
  entrega a maior parte do visual.
- `estilo.py` — o CSS de acabamento, o helper `espaco()` e `espaco_imagem()`.
- `conteudo.py` — perguntas frequentes e a busca. **É aqui que se edita o
  conteúdo**; as páginas não têm texto solto de FAQ.
- `paginas/inicio.py` — gancho, busca e os três cartões de guia.
- `paginas/guia.py` — guia 1, documentos.
- `paginas/guia_fotos.py` — guia 2, fotos e localização.
- `paginas/guia_senhas.py` — guia 3, senhas e vazamentos.
- `assets/guia1/` — as quatro imagens do guia 1. Enquanto não existirem, aparece o espaço
  reservado tracejado; assim que o arquivo entrar com o nome certo, a imagem
  aparece sozinha, sem mexer no código.

## Nomes das imagens (assets/guia1/)

1. `conversa_golpe.png`
2. `comparacao_documento.png`
3. `finalidade_escrita.png`
4. `tarja_falsa.png`
5. `tela_upload.png`
6. `tela_resultado.png`

Nenhuma delas pode usar documento real — só documento fictício criado pelo
grupo.

## Pendências

- `LINK_DOCUMENTOS` em `paginas/guia.py`: trocar pela âncora/URL real do módulo.
- `registrar_evento()` em `paginas/guia.py`: ligar quando o `metricas.py` existir.

## Imagens dos guias 2 e 3

Ainda não há nenhuma. O dicionário IMAGENS em `estilo.py` tem `"guia2"` e
`"guia3"` vazios de propósito: guia sem imagem cadastrada simplesmente não
mostra espaço reservado. Para acrescentar, basta preencher o dicionário e
colocar o arquivo em `assets/guia2/` ou `assets/guia3/`.
