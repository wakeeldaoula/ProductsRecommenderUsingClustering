import streamlit as st
import pickle

st.title("Products Recommender System")

try:
    with open("Trained_dataset.pkl", 'rb') as f:
        data = pickle.load(f)

    
    
    if isinstance(data, dict):
        st.success("Multiple objects loaded successfully!")
        
        st.subheader("Available Data Objects")
        for key, value in data.items():
            st.write(f"**{key}:** {type(value).__name__}")
        
        if 'dataset' in data:
            dataset = data['dataset']
            st.subheader("Dataset")
            st.dataframe(dataset)
            
        if 'model' in data:
            st.subheader("Model Information")
            st.write(f"Model type: {type(data['model']).__name__}")
            
    else:
        dataset = data
        st.subheader("Dataset")
        st.dataframe(dataset)
        
except FileNotFoundError:
    st.error("File not found. Please check the file path.")
except Exception as e:
    st.error(f"Error: {e}")


