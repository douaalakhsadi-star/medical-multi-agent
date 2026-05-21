from langgraph.graph import StateGraph, END

from backend.app.state import MedicalState

from backend.app.nodes.supervisor import supervisor
from backend.app.nodes.diagnostic_agent import diagnostic_agent
from backend.app.nodes.physician_review import physician_review
from backend.app.nodes.report_agent import report_agent


builder = StateGraph(MedicalState)

# Nodes
builder.add_node("supervisor", supervisor)
builder.add_node("diagnostic_agent", diagnostic_agent)
builder.add_node("physician_review", physician_review)
builder.add_node("report_agent", report_agent)

# Entry point
builder.set_entry_point("supervisor")


#  Routing dynamique
builder.add_conditional_edges(
    "supervisor",
    lambda state: state["next"],
    {
        "diagnostic_agent": "diagnostic_agent",
        "physician_review": "physician_review",
        "report_agent": "report_agent",
    }
)

# Retour au supervisor
builder.add_edge("diagnostic_agent", "supervisor")
builder.add_edge("physician_review", "supervisor")

# Fin
builder.add_edge("report_agent", END)

graph = builder.compile()