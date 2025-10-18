import streamlit as st 

st.title("Cadastro de clientes")
nome = st.text_input("Nome do cliente")
end = st.text_input("Endereço")
data = st.date_input("Data de Nascimento")
tipo = st.selectbox("Tipo do cliente", ["Pessoa Física", "Pessoa jurídica"])
register = st.button("Cadastrar Cliente")
if register:
    with open ("clientes.csv", "a", encoding="utf8") as arquivos:
        arquivos.write(f"{nome}, {end}, {data}, {tipo}\n")
        st.success("Cliente cadastrado com sucesso")