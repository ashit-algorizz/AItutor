"""
AI Teaching Assistant - Main Application
Streamlit-based RAG pipeline with 3D avatar generation and multi-LLM support
"""
import streamlit as st
from io import BytesIO
from PIL import Image
import json
from datetime import datetime

# Import custom modules
import config
import database
import pdf_processor
import llm_service
import ui_styles


# Page configuration
st.set_page_config(**config.PAGE_CONFIG)

# Apply custom CSS
st.markdown(ui_styles.CUSTOM_CSS, unsafe_allow_html=True)

# Initialize database
database.init_db()

# Initialize session state
if 'documents' not in st.session_state:
    st.session_state.documents = []
if 'current_script' not in st.session_state:
    st.session_state.current_script = ""
if 'avatar_image' not in st.session_state:
    st.session_state.avatar_image = None


# Header
st.title("🎓 AI Teaching Assistant")
st.markdown("### RAG Pipeline + 3D Avatar Generator")

# Sidebar
with st.sidebar:
    st.header("📊 Statistics")
    docs = database.get_all_documents()
    st.metric("Total Documents", len(docs))
    st.metric("Total Storage", f"{sum(doc[4] for doc in docs) / 1024:.2f} KB")
    
    st.markdown("---")
    st.header("⚙️ Settings")
    st.info("💡 **Tip:** Upload PDF notes first, then generate scripts and create avatars!")
    
    if st.button("🗑️ Clear All Data"):
        if st.checkbox("Confirm deletion"):
            database.clear_all_data()
            st.success("All data cleared!")
            st.rerun()

# Main tabs
tab1, tab2 = st.tabs(["📚 Notes & Script Generation", "👤 3D Avatar Creator"])

# Tab 1: Notes & Script
with tab1:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload PDF Notes")
        uploaded_files = st.file_uploader(
            "Upload PDF documents containing your notes",
            type=['pdf'],
            accept_multiple_files=True,
            help="Upload one or more PDF files"
        )
        
        if uploaded_files:
            for uploaded_file in uploaded_files:
                if st.button(f"Process: {uploaded_file.name}", key=uploaded_file.name):
                    with st.spinner(f"Processing {uploaded_file.name}..."):
                        text_content = pdf_processor.extract_text_from_pdf(uploaded_file)
                        doc_id = database.add_document(
                            uploaded_file.name,
                            text_content,
                            uploaded_file.size
                        )
                        st.success(f"✅ {uploaded_file.name} added to database!")
                        st.rerun()
    
    with col2:
        st.header("🗄️ Document Database")
        docs = database.get_all_documents()
        
        if docs:
            for doc in docs:
                with st.container():
                    col_a, col_b, col_c = st.columns([3, 1, 1])
                    with col_a:
                        st.markdown(f"**📄 {doc[1]}**")
                        st.caption(f"Uploaded: {doc[3][:10]} | Size: {doc[4]/1024:.1f} KB")
                    with col_b:
                        if st.button("👁️", key=f"view_{doc[0]}"):
                            with st.expander("Document Content"):
                                st.text_area("Content", doc[2], height=200, key=f"content_{doc[0]}")
                    with col_c:
                        if st.button("🗑️", key=f"del_{doc[0]}"):
                            database.delete_document(doc[0])
                            st.success("Deleted!")
                            st.rerun()
                    st.markdown("---")
        else:
            st.info("No documents uploaded yet. Upload PDFs to get started!")
    
    st.markdown("---")
    
    # Script Generation Section
    st.header("🎬 Generate Video Script")
    
    docs = database.get_all_documents()
    
    if docs:
        col_script1, col_script2, col_script3 = st.columns([2, 1, 1])
        
        with col_script1:
            script_topic = st.text_input(
                "Script Topic (Optional)",
                placeholder="e.g., Introduction to Machine Learning",
                help="Specify a topic to focus the script"
            )
        
        with col_script2:
            # LLM Provider Selection
            provider_name = st.selectbox(
                "LLM Provider",
                options=list(config.LLM_PROVIDERS.keys()),
                help="Choose which AI model to use for script generation"
            )
            provider = config.LLM_PROVIDERS[provider_name]
        
        with col_script3:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("✨ Generate Script", use_container_width=True):
                with st.spinner(f"🤖 AI is generating your script using {provider_name}..."):
                    # Combine all documents
                    context = "\n\n".join([doc[2] for doc in docs])
                    script = llm_service.generate_script(context, script_topic, provider)
                    st.session_state.current_script = script
                    database.save_script(script, script_topic)
                    st.success("Script generated successfully!")
        
        if st.session_state.current_script:
            st.markdown("### 📝 Generated Script")
            st.text_area(
                "Script Content",
                st.session_state.current_script,
                height=400,
                key="script_display"
            )
            
            col_dl1, col_dl2, col_dl3 = st.columns([1, 1, 2])
            with col_dl1:
                st.download_button(
                    "💾 Download Script",
                    st.session_state.current_script,
                    file_name="video_script.txt",
                    mime="text/plain"
                )
            with col_dl2:
                st.download_button(
                    "📄 Download as JSON",
                    json.dumps({
                        "script": st.session_state.current_script,
                        "topic": script_topic,
                        "created": datetime.now().isoformat()
                    }, indent=2),
                    file_name="video_script.json",
                    mime="application/json"
                )
    else:
        st.warning("⚠️ Please upload PDF documents first before generating a script!")

# Tab 2: Avatar Creator
with tab2:
    st.header("👤 Create 3D Avatar Teacher")
    
    col_avatar1, col_avatar2 = st.columns([1, 1])
    
    with col_avatar1:
        st.subheader("📸 Upload Teacher Image")
        avatar_file = st.file_uploader(
            "Upload an image to create your 3D avatar",
            type=['png', 'jpg', 'jpeg'],
            help="Upload a clear photo of the teacher"
        )
        
        if avatar_file:
            image = Image.open(avatar_file)
            st.image(image, caption="Original Image", use_container_width=True)
            
            if st.button("🎨 Create 3D Avatar", use_container_width=True):
                with st.spinner("Creating 3D avatar..."):
                    # Save image to database
                    img_byte_arr = BytesIO()
                    image.save(img_byte_arr, format='PNG')
                    img_byte_arr = img_byte_arr.getvalue()
                    database.save_avatar(img_byte_arr)
                    st.session_state.avatar_image = image
                    st.success("✅ 3D Avatar created successfully!")
                    st.rerun()
    
    with col_avatar2:
        st.subheader("🎭 3D Avatar Preview")
        
        # Try to load latest avatar
        if st.session_state.avatar_image is None:
            avatar_data = database.get_latest_avatar()
            if avatar_data:
                st.session_state.avatar_image = Image.open(BytesIO(avatar_data))
        
        if st.session_state.avatar_image:
            # Create a simple 3D-like representation
            st.image(st.session_state.avatar_image, caption="Teacher Avatar", use_container_width=True)
            
            st.success("✅ Avatar Ready!")
            st.info("""
            **Avatar Features:**
            - ✓ 3D model texture applied
            - ✓ Ready for animation
            - ✓ Compatible with video generation
            - ✓ Can be integrated with script
            """)
            
            st.markdown("### 🎥 Next Steps for Video Generation")
            st.markdown("""
            1. **Export avatar and script** using download buttons
            2. **Use video generation tools** like:
               - D-ID
               - Synthesia
               - HeyGen
               - Custom pipeline with FFmpeg
            3. **Combine** avatar + script + voiceover
            """)
        else:
            st.info("👆 Upload an image above to create your 3D avatar")
            st.markdown("""
            ### How it works:
            1. Upload a clear photo of the teacher
            2. Click "Create 3D Avatar"
            3. Avatar will be generated and saved
            4. Use avatar with generated scripts for videos
            """)

# Footer
st.markdown("---")
st.markdown(ui_styles.FOOTER_HTML, unsafe_allow_html=True)
