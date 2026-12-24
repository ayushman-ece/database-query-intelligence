import streamlit as st
import pandas as pd
import plotly.express as px

from db_analyzer import (
    initialize_database,
    get_tables,
    get_table_details,
    execute_read_query,
    get_database_size
)


st.set_page_config(
    page_title="Database Query Intelligence",
    page_icon="🗄️",
    layout="wide"
)

initialize_database()

if "query_history" not in st.session_state:
    st.session_state.query_history = []


st.title("🗄️ Database Performance & Query Intelligence")

st.caption(
    "Explore SQLite databases, execute read-only queries "
    "and monitor query performance."
)


tables = get_tables()

total_rows = sum(
    get_table_details(table)["rows"]
    for table in tables
)


# Overview
st.header("Database Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Tables", len(tables))
c2.metric("Total Records", total_rows)
c3.metric("Database Size", f"{get_database_size()} KB")


st.divider()


# Schema explorer
st.header("Database Schema Explorer")

if tables:

    selected_table = st.selectbox(
        "Select a table",
        tables
    )

    details = get_table_details(selected_table)

    st.subheader(f"Table: {selected_table}")

    schema = pd.DataFrame(
        details["columns"],
        columns=[
            "Column ID",
            "Column Name",
            "Data Type",
            "Not Null",
            "Default Value",
            "Primary Key"
        ]
    )

    st.dataframe(
        schema,
        use_container_width=True,
        hide_index=True
    )

    st.metric("Records in Selected Table", details["rows"])


st.divider()


# SQL editor
st.header("SQL Query Editor")

st.caption(
    "Only read-only SELECT and WITH queries are supported."
)

default_query = "SELECT * FROM customers;"

query = st.text_area(
    "Write your SQL query",
    value=default_query,
    height=130
)


if st.button("▶ Execute Query", type="primary"):

    try:

        result, execution_time = execute_read_query(query)

        st.session_state.query_history.append({
            "Query": query.strip(),
            "Execution Time (ms)": execution_time,
            "Rows Returned": len(result),
            "Status": "Success"
        })

        st.session_state.last_result = result

        st.success(
            f"Query executed successfully in {execution_time} ms."
        )

    except Exception as error:

        st.session_state.query_history.append({
            "Query": query.strip(),
            "Execution Time (ms)": 0,
            "Rows Returned": 0,
            "Status": "Failed"
        })

        st.error(f"Query failed: {error}")


# Results
st.header("Query Results")

if "last_result" in st.session_state:

    result = st.session_state.last_result

    st.metric("Rows Returned", len(result))

    st.dataframe(
        result,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Query Results",
        data=result.to_csv(index=False).encode("utf-8"),
        file_name="query_results.csv",
        mime="text/csv"
    )

else:
    st.info("Execute a query to view results.")


st.divider()


# History
st.header("Query Performance History")

history = st.session_state.query_history

if history:

    history_df = pd.DataFrame(history)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    successful = history_df[
        history_df["Status"] == "Success"
    ]

    if not successful.empty:

        fig = px.bar(
            successful.reset_index(),
            x="index",
            y="Execution Time (ms)",
            title="Query Execution Time",
            labels={"index": "Query Number"}
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.download_button(
        "Download Query History",
        data=history_df.to_csv(index=False).encode("utf-8"),
        file_name="query_history.csv",
        mime="text/csv"
    )

else:
    st.info("No queries have been executed yet.")


st.caption(
    "Execution time is measured locally and may vary "
    "with system load and database size."
)