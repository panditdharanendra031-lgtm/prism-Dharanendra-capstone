"""
PRISM Streamlit UI - Web Interface for Multi-Agent System
Provides interactive query interface for the PRISM orchestrator.
"""

import streamlit as st
import json
import sys
from pathlib import Path
from datetime import datetime

# Add src directory to path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

try:
    from orchestrator.orchestrator import PrismConductor
    from database import list_all_employees, get_location_coords
except ImportError:
    # Try alternate import path
    try:
        from src.orchestrator.orchestrator import PrismConductor
        from src.database import list_all_employees, get_location_coords
    except ImportError:
        st.error("Failed to import PRISM modules. Please ensure you're running from the correct directory.")
        st.stop()

# Configure Streamlit page
st.set_page_config(
    page_title="PRISM - Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1rem;
    }
    .response-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #0066cc;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
    .error-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #dc3545;
    }
    .info-box {
        background-color: #d1ecf1;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #17a2b8;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "conductor" not in st.session_state:
    st.session_state.conductor = PrismConductor()

if "query_history" not in st.session_state:
    st.session_state.query_history = []

if "current_response" not in st.session_state:
    st.session_state.current_response = None


def format_execution_log(execution_log):
    """Format execution log for display."""
    formatted = []
    for agent_name, result in execution_log:
        status = "✓" if result.get("success") else "✗"
        confidence = result.get("confidence", 0)
        reasoning = result.get("reasoning", "")
        formatted.append({
            "Agent": agent_name,
            "Status": status,
            "Confidence": f"{confidence:.2f}",
            "Reasoning": reasoning
        })
    return formatted


def display_response(response):
    """Display formatted response."""
    if not response:
        st.error("No response received")
        return

    # Main response
    if "response" in response:
        st.markdown("### Response")
        st.markdown(f"""
        <div class="response-box">
        {response['response']}
        </div>
        """, unsafe_allow_html=True)

    # Confidence score
    if "confidence" in response:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Confidence", f"{response['confidence']:.2%}")
        with col2:
            if response.get("execution_log"):
                agent_count = len(response["execution_log"])
                st.metric("Agents Used", agent_count)
        with col3:
            status = "Success" if response.get("status") == "success" else "Partial"
            st.metric("Status", status)

    # Execution log
    if response.get("execution_log"):
        st.markdown("### Execution Trace")
        with st.expander("View agent execution details"):
            log_data = format_execution_log(response["execution_log"])
            st.dataframe(log_data, use_container_width=True)

    # Raw JSON
    with st.expander("View raw JSON response"):
        st.json(response)


def main():
    """Main Streamlit application."""

    # Header
    st.markdown("""
    # 🤖 PRISM - Polyglot Retrieval Intelligence System
    ### Multi-Agent AI for Structured & Mixed-Source Information
    """)

    st.markdown("""
    **PRISM** is an enterprise-grade multi-agent system that answers complex queries by routing
    them to specialized agents, synthesizing results, and validating output quality.
    """)

    # Sidebar
    with st.sidebar:
        st.markdown("## Configuration")

        # Mode selection
        mode = st.radio(
            "Select Mode",
            ["Query", "Database", "About"],
            help="Choose how to interact with PRISM"
        )

        st.markdown("---")
        st.markdown("### System Status")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Agents Available", "6")
        with col2:
            st.metric("Employees", "497")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Cities", "12")
        with col2:
            st.metric("Departments", "10")

        st.markdown("---")
        st.markdown("### Quick Tips")
        st.info("""
        **Example Queries:**
        - "Tell me about Raghav Kumar"
        - "What's the weather in Paris?"
        - "Search for latest AI news"
        - "Track machine learning trends"
        - "List all employees in Engineering"
        """)

    # Main content based on mode
    if mode == "Query":
        display_query_mode()
    elif mode == "Database":
        display_database_mode()
    else:
        display_about_mode()


def display_query_mode():
    """Display query interface."""
    st.markdown("## Ask PRISM")

    # Query input
    query = st.text_area(
        "Enter your query:",
        placeholder="Example: What's the weather where Raghav works?",
        height=100
    )

    # Options
    col1, col2 = st.columns(2)
    with col1:
        enable_human_approval = st.checkbox("Enable Human Approval", value=False)
    with col2:
        auto_approve = st.checkbox("Auto-Approve", value=True)

    # Submit button
    if st.button("🔍 Submit Query", use_container_width=True, type="primary"):
        if not query.strip():
            st.error("Please enter a query")
            return

        with st.spinner("Processing query..."):
            try:
                # Execute query
                conductor = st.session_state.conductor
                response = conductor.orchestrate(
                    query=query,
                    auto_approve=auto_approve
                )

                # Store in history
                st.session_state.query_history.append({
                    "timestamp": datetime.now().isoformat(),
                    "query": query,
                    "response": response
                })

                st.session_state.current_response = response

                # Display success
                st.success("Query processed successfully!")
                st.markdown("---")
                display_response(response)

            except Exception as e:
                st.error(f"Error processing query: {str(e)}")
                st.markdown("### Troubleshooting")
                st.info(f"""
                **Error Details:** {str(e)}

                **Tips:**
                - Ensure the database is initialized
                - Check if all agents are properly loaded
                - Try a simpler query first
                """)

    # Query history
    if st.session_state.query_history:
        st.markdown("---")
        st.markdown("## Query History")

        for i, item in enumerate(reversed(st.session_state.query_history[-5:])):
            with st.expander(f"📝 {item['query'][:50]}... ({item['timestamp']})"):
                st.write(f"**Query:** {item['query']}")
                if item['response']:
                    display_response(item['response'])


def display_database_mode():
    """Display database exploration."""
    st.markdown("## Database Explorer")

    tab1, tab2, tab3 = st.tabs(["Employees", "Locations", "Statistics"])

    with tab1:
        st.markdown("### Employee Database")

        search_term = st.text_input("Search employees by name:", placeholder="Enter name")

        try:
            employees = list_all_employees()

            if search_term:
                employees = [
                    e for e in employees
                    if search_term.lower() in e['name'].lower()
                ]

            if employees:
                st.dataframe(employees, use_container_width=True)
                st.metric("Total Found", len(employees))
            else:
                st.info("No employees found matching your search")
        except Exception as e:
            st.error(f"Error loading employees: {str(e)}")

    with tab2:
        st.markdown("### Locations")

        try:
            from database import conn
            import sqlite3

            # Show all locations
            db_conn = sqlite3.connect("../data/employees.db")
            db_conn.row_factory = sqlite3.Row
            cursor = db_conn.cursor()

            cursor.execute("""
                SELECT location_name, latitude, longitude, region FROM locations
                ORDER BY region, location_name
            """)

            locations = [dict(row) for row in cursor.fetchall()]
            db_conn.close()

            st.dataframe(locations, use_container_width=True)

            # Map visualization (if folium available)
            try:
                import folium
                from streamlit_folium import st_folium

                m = folium.Map(location=[20, 0], zoom_start=2)

                for loc in locations:
                    folium.Marker(
                        location=[loc['latitude'], loc['longitude']],
                        popup=f"{loc['location_name']}<br>{loc['region']}",
                        tooltip=loc['location_name']
                    ).add_to(m)

                st_folium(m, width=700, height=500)
            except ImportError:
                st.info("Install `folium` and `streamlit-folium` for map view")

        except Exception as e:
            st.error(f"Error loading locations: {str(e)}")

    with tab3:
        st.markdown("### Statistics")

        try:
            import sqlite3

            db_conn = sqlite3.connect("../data/employees.db")
            cursor = db_conn.cursor()

            # Department stats
            cursor.execute("""
                SELECT department, COUNT(*) as count FROM employees
                GROUP BY department ORDER BY count DESC
            """)
            dept_stats = cursor.fetchall()

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Employees by Department**")
                for dept, count in dept_stats:
                    st.write(f"- {dept}: {count}")

            with col2:
                st.markdown("**Employees by Gender**")
                cursor.execute("""
                    SELECT gender, COUNT(*) as count FROM employees
                    GROUP BY gender
                """)
                gender_stats = cursor.fetchall()
                for gender, count in gender_stats:
                    st.write(f"- {gender}: {count}")

            # City stats
            st.markdown("**Employees by City**")
            cursor.execute("""
                SELECT location, COUNT(*) as count FROM employees
                GROUP BY location ORDER BY count DESC
            """)
            city_stats = cursor.fetchall()

            import pandas as pd
            df = pd.DataFrame(city_stats, columns=['City', 'Count'])
            st.bar_chart(df.set_index('City'))

            db_conn.close()

        except Exception as e:
            st.error(f"Error loading statistics: {str(e)}")


def display_about_mode():
    """Display about information."""
    st.markdown("## About PRISM")

    tab1, tab2, tab3 = st.tabs(["Overview", "Architecture", "Features"])

    with tab1:
        st.markdown("""
        ### PRISM System Overview

        **PRISM** (Polyglot Retrieval Intelligence for Structured & Mixed-source Information)
        is a sophisticated multi-agent orchestration system designed for enterprise-grade
        query processing.

        #### Key Characteristics
        - **Manager Pattern**: Central conductor routes queries intelligently
        - **6 Specialist Agents**: Each handles specific data domains
        - **Quality Critics**: Input validation and output groundedness checking
        - **Human-in-the-Loop**: Escalation for low-confidence responses
        - **Real-Time Search**: Integration with Tavily API

        #### Data Sources
        - 497 employees across 12 global cities
        - Geographic and weather data
        - News articles and knowledge base
        - Real-time web search capability
        """)

    with tab2:
        st.markdown("""
        ### System Architecture

        ```
        User Query
            ↓
        [InputRelevanceCritic] - Validates query
            ↓
        [PrismConductor] - Analyzes & routes
            ↓
        [Specialist Agents]
        ├─ EmployeeAgent
        ├─ LocationAgent
        ├─ WeatherAgent
        ├─ NewsAgent
        ├─ RAGAgent
        └─ TavilyAgent (Real-time Search)
            ↓
        [SynthesisAgent] - Combines results
            ↓
        [GroundednessCritic] - Validates confidence
            ↓
        [HumanApprovalAgent] - Optional review
            ↓
        Final Response
        ```
        """)

    with tab3:
        st.markdown("""
        ### Features

        #### Query Types Supported
        1. **Employee Lookup** - Search HR database
        2. **Geographic Queries** - Location-based information
        3. **Weather Information** - Current conditions
        4. **News Search** - Article discovery
        5. **Knowledge Base** - Policy and guidelines
        6. **Real-Time Search** - Web and trending topics

        #### Quality Assurance
        - Input relevance validation
        - Confidence scoring (0-1 scale)
        - Groundedness verification
        - Human-in-the-loop approval
        - Comprehensive execution logging

        #### Data Management
        - SQLite database with 497 employees
        - 12 global cities with coordinates
        - 10 departments
        - Gender-balanced workforce (47.9% M, 52.1% F)
        - Mock news articles
        - Knowledge base documents
        """)

    # Footer
    st.markdown("---")
    st.markdown("""
    ### Resources
    - 📚 [Documentation](https://github.com/prism-capstone)
    - 🔧 [Setup Guide](SETUP.md)
    - 📊 [Architecture](ARCHITECTURE_VERIFICATION.md)
    - 🌐 [Tavily Integration](TAVILY_INTEGRATION.md)
    """)


if __name__ == "__main__":
    main()
