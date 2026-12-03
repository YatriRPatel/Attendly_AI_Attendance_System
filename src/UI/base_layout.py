import streamlit as st


def style_background_home():
    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#C4B1AE !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Quantico:ital,wght@0,400;0,700;1,400;1,700&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
            #MainMenu, footer, header {
                visibility: hidden;
            }
            .block-container {
                padding-top: 1.5rem; !important;
            }
            
            h1{
                font-family: 'Quantico', sans-serif;
                font-size: 3.5 rem; !important;
                line-height: 1.1; !important;
                margin-bottom: 0rem; !important;
                color: black !important;
            }
            h2{
                font-family: 'Quantico', sans-serif;
                font-size: 3.5 rem; !important;
                line-height: 1.1; !important;
                margin-bottom: 0rem; !important;
                color: black !important;
            }

            h3, h4, p {
    font-family: 'Outfit', sans-serif;
    color: black !important;
}
            
            body, label, span, li,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] {
    color: black !important;
}


h1, h2, h3, h4, h5, h6 {
    color: black !important;
}
          
[data-testid="stImage"] [data-testid="stToolbar"] {
    display: none !important;
}

[data-testid="stImage"] button {
    display: none !important;
}
            
            button{
                border-radius: 1.5rem !important;
                background-color: #CAB7A2 !important;
                color: black !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #BFB59E !important;
                color: black !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: black !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}

                </style>, """
            , unsafe_allow_html=True)