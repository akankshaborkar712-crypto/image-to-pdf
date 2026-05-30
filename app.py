import streamlit as st
from PIL import Image
import io

st.set_page_config(page_title="Free Image to PDF Converter", page_icon="📸")

st.title("📸 Professional Image to PDF Converter")
st.write("Apni images ko bina quality khoye ek single PDF mein badlein!")

uploaded_files = st.file_uploader("Apni JPEG/PNG Images chunein", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

if uploaded_files:
    st.success(f"{len(uploaded_files)} Images upload ho gayi hain!")
    pdf_name = st.text_input("Aapki PDF ka kya naam rakhna hai?", "MyDocument")
    
    if st.button("Convert to PDF 🚀"):
        try:
            image_list = []
            # Pehli image ko open karte hain (Index 0 lagaya hai taaki upload error na aaye)
            first_image = Image.open(uploaded_files[0]).convert('RGB')
            
            for file in uploaded_files[1:]:
                img = Image.open(file).convert('RGB')
                image_list.append(img)
                
            pdf_buffer = io.BytesIO()
            first_image.save(pdf_buffer, format="PDF", save_all=True, append_images=image_list)
            pdf_data = pdf_buffer.getvalue()
            
            st.download_button(
                label="📥 Apni PDF Download Karein",
                data=pdf_data,
                file_name=f"{pdf_name}.pdf",
                mime="application/pdf"
            )
            st.balloons()
            
        except Exception as e:
            st.error(f"Kuch gadbad hui: {e}")
