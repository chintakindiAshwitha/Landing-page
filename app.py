
import streamlit as st

st.set_page_config(
    page_title="Ashwitha Boutique",
    page_icon="👗",
    layout="wide"
)

st.markdown("""
<style>

.main{
    padding:0;
}

.hero{
    background: linear-gradient(135deg,#ff6b81,#ffb6c1);
    padding:80px 20px;
    text-align:center;
    color:white;
    border-radius:15px;
}

.hero h1{
    font-size:55px;
}

.hero p{
    font-size:22px;
}

.section{
    padding:40px 10px;
}

.feature-box{
    background:#fff5f7;
    padding:25px;
    border-radius:12px;
    text-align:center;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
    height:100%;
}

.testimonial{
    background:#f9f9f9;
    padding:20px;
    border-radius:12px;
    margin-bottom:15px;
}

.footer{
    text-align:center;
    background:#222;
    color:white;
    padding:20px;
    border-radius:10px;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# HERO SECTION
st.markdown("""
<div class="hero">
<h1>👗 Ashwitha Boutique</h1>
<p>House of Fashion & Professional Stitching Training</p>
<p>Learn Stitching in Just One Month!</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ABOUT SECTION
st.header("✨ About Us")

st.write("""
Welcome to **Ashwitha Boutique**, the perfect destination for fashion lovers.

We specialize in stitching all varieties of blouses and provide professional
stitching training where students can learn the complete basics and advanced
techniques within one month.
""")

st.write("---")

# FEATURES
st.header("🌟 Our Specialities")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-box">
    <h3>✂️ One Month Training</h3>
    <p>Learn stitching from basics to advanced techniques in just one month.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
    <h3>👚 Designer Blouses</h3>
    <p>Customized blouse stitching with modern and traditional designs.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-box">
    <h3>💃 Fashion Boutique</h3>
    <p>Latest fashion trends and quality tailoring services.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("---")

# COURSES
st.header("🎓 Stitching Course")

st.success("Learn Stitching in Just 30 Days")

st.markdown("""
### Course Includes

- Basic Stitching Techniques
- Measurement Taking
- Cutting Methods
- Blouse Stitching
- Neck Designs
- Sleeve Designs
- Machine Handling
- Finishing Techniques

### Duration
📅 1 Month

### Suitable For
✔ Beginners

✔ Housewives

✔ Students

✔ Fashion Enthusiasts
""")

st.write("---")

# GALLERY SECTION
st.header("👗 Blouse Varieties We Stitch")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.info("Princess Cut Blouse")

with col2:
    st.info("Boat Neck Blouse")

with col3:
    st.info("Designer Blouse")

with col4:
    st.info("Bridal Blouse")

st.write("---")

# TESTIMONIALS
st.header("❤️ What Our Students Say")

st.markdown("""
<div class="testimonial">
⭐⭐⭐⭐⭐ <br>
"I learned blouse stitching within one month. Excellent training!"
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="testimonial">
⭐⭐⭐⭐⭐ <br>
"Very friendly teaching and practical learning experience."
</div>
""", unsafe_allow_html=True)

st.write("---")

# CONTACT
st.header("📞 Contact Us")

st.write("📍 Ashwitha Boutique")
st.write("📱 +91 XXXXX XXXXX")
st.write("📧 ashwithaboutique@gmail.com")

st.button("Enroll Now")

# FOOTER
st.markdown("""
<div class="footer">
© 2026 Ashwitha Boutique | House of Fashion
</div>
""", unsafe_allow_html=True)
