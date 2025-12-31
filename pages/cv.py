import streamlit as st

st.title("CV Builder - Add Your Skills")

if "skills" not in st.session_state:
    st.session_state.skills = []

with st.form("skill_form"):
    col1, col2 = st.columns(2)

    predefined_skills = ['Data Transformation', 'AI Foundations for Everyone', 'Team Building', 'Stakeholder Communications', 'Stored Procedure', 'Data Modeling', 'Quality Assessment', 'Health Care', 'Artificial Intelligence and Machine Learning (AI/ML)', 'Data Storytelling', 'Network Administration', 'Content Creation', 'Web Scraping', 'Extract, Transform, Load', 'Package and Software Management', 'Cybersecurity', 'Computer Security Incident Management', 'Design Research', 'Clinical Data Management', 'Software Testing', 'Project Closure', 'Engineering Management', 'Social Media Campaigns', 'Bash (Scripting Language)', 'Natural Language Processing', 'Backlogs', 'Wireframing', 'Software Development Life Cycle', 'Microsoft Windows', 'Usability', 'Threat Management', 'File Management', 'Cloud Security', 'Machine Learning Methods', 'IT Infrastructure', 'Data Analysis', 'Project Scoping', 'Data Literacy', 'Social Media Marketing', 'Test Driven Development (TDD)', 'Applied Machine Learning', 'Decision Tree Learning', 'Containerization', 'Continuous Improvement Process', 'AI for Good', 'Stakeholder Management', 'MongoDB', 'Cyber Threat Intelligence', 'Computer Vision', 'Hypertext Markup Language (HTML)', 'Tensorflow', 'Data Analysis Software', 'Responsive Web Design', 'Unstructured Data', 'Change Management', 'Pandas (Python Package)', 'Plotly', 'Project Documentation', 'Organizational Structure', 'Jenkins', 'Automation', 'Predictive Modeling', 'Classification And Regression Tree (CART)', 'Tableau Software', 'Data-Driven Decision-Making', 'Dashboard', 'User Research', 'Sampling (Statistics)', 'Project Planning', 'Shell Script', 'Data Visualization', 'Power BI', 'TCP/IP', 'Target Audience', 'Git (Version Control System)', 'Market Opportunities', 'Cloud Computing Architecture', 'Technical Support', 'Data Import/Export', 'Rmarkdown', 'Unsupervised Learning', 'NumPy', 'Python Programming', 'CI/CD', 'Professional Networking', 'Innovation', 'Deep Learning', 'ChatGPT', 'Application Deployment', 'Object-Relational Mapping', 'Product Strategy', 'Information Architecture', 'Microsoft Copilot', 'Big Data', 'Design Thinking', 'Project Management', 'Online Advertising', 'Linux Commands', 'Image Analysis', 'Probability Distribution', 'SQL', 'Product Roadmaps', 'Vulnerability Assessments', 'Healthcare Industry Knowledge', 'Data Ethics', 'Strategic Thinking', 'React Redux', 'Customer experience strategy (CX)', 'Full-Stack Web Development', 'Build and Execute an Organisational AI Strategy', 'Feature Engineering', 'User Centered Design', 'Commercialization', 'Vulnerability Management', 'Encryption', 'Healthcare Ethics', 'Performance Tuning', 'Data Store', 'Computer Networking', 'Interactive Data Visualization', 'Keras (Neural Network Library)', 'Server Side', 'Relational Databases', 'Project Management Life Cycle', 'Collaborative Software', 'Pharmaceuticals', 'Product Lifecycle Management', 'Network Troubleshooting', 'Ideation', 'New Product Development', 'HTML and CSS', 'Node.JS', 'Apache Hadoop', 'Lightweight Directory Access Protocols', 'Data Wrangling', 'Large Language Modeling', 'Intrusion Detection and Prevention', 'Web Design', 'Version Control', 'Clinical Research', 'Campaign Management', 'Project Schedules', 'A/B Testing', 'Machine Learning Algorithms', 'Social Media Strategy', 'Peer Review', 'Machine Learning', 'Order Fulfillment', 'Continuous Integration', 'Artificial Intelligence', 'Needs Assessment', 'Pseudocode', 'Spreadsheet Software', 'Agile Software Development', 'Unit Testing', 'Statistical Hypothesis Testing', 'Email Marketing', 'Network Security', 'Database Design', 'User Experience', 'Data Science', 'MySQL', 'Health Systems', 'Databases', 'Medical Records', 'Data Cleansing', 'Business Ethics', 'PyTorch (Machine Learning Library)', 'Digital Marketing', 'Preview module', 'Apache Kafka', 'Data Storage', 'Introduction to AI: Key Concepts and Applications', 'Jupyter', 'Open Web Application Security Project (OWASP)', 'IBM Cognos Analytics', 'Network Protocols', 'Software Development Tools', 'Desktop Support', 'Artificial Neural Networks', 'Interviewing Skills', 'Design Reviews', 'Competitive Analysis']

    with col1:
        selected_skill = st.selectbox("Skill", predefined_skills)
        if selected_skill == "Other...":
            skill = st.text_input("Enter your custom skill")
        else:
            skill = selected_skill
        st.caption("Select from list or type your own")

    with col2:
        experience = st.selectbox(
            "Experience Level",
            ["Beginner", "Intermediate", "Advanced"]
        )
        st.caption("Choose one: Beginner / Intermediate / Advanced")

    submitted = st.form_submit_button("Add Skill")

    if submitted:
        if not skill:
            st.warning("Please enter a skill.")
        else:
            skill_lower = skill.lower()
            already_exists = any(s["Skill"].lower() == skill_lower for s in st.session_state.skills)

            if already_exists:
                st.warning(f"The skill **{skill}** is already added.")
            else:
                st.session_state.skills.append({"Skill": skill, "Experience": experience})
                st.success(f"Added skill: **{skill}** ({experience})")

if st.session_state.skills:
    st.markdown("### Your Skills")
    st.table(st.session_state.skills)
else:
    st.caption("No skills added yet.")

col5, col6, col7 = st.columns([13, 8, 13])
with col6:
    st.write("")
    st.page_link("pages/results.py", label="See Results", icon="📄")
