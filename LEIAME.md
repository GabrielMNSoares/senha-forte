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
- `paginas/guia.py` — o guia de documentos.
- `assets/guia1/` — as seis imagens. Enquanto não existirem, aparece o espaço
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
