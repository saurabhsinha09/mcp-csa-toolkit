"""
CSA Toolkit - Complete MCP Server with Real LLM Integration
This exposes cloud architecture generation tools via Model Context Protocol
"""

import gradio as gr
from typing import Dict, Any, List, Optional
import json
import os
from dotenv import load_dotenv

# Langchain imports
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

# Load environment variables
load_dotenv()

# --- Configuration ---
CLAUDE_MODEL = "claude-sonnet-4-20250514"
OPENAI_MODEL = "gpt-4-turbo"

# --- Agent Personas ---
PROMPT_ARCHITECTURE = (
    "You are an expert Cloud Solution Architect. Your task is to generate a comprehensive reference architecture proposal based on the user's requirements. "
    "The output must be a professional, well-structured Markdown document. "
    "It must include the following sections: "
    "1. **Overview and Key Design Principles**: Start with a summary and include a Markdown table that maps requirements to specific, modern cloud services and their High-Availability (HA) strategy. "
    "2. **Architecture Diagram**: Create a detailed architecture diagram using Mermaid syntax (```mermaid). "
    "3. **Core Application Tier**: Detail the container orchestration (e.g., GKE, EKS, AKS) and frontend content delivery (e.g., Cloud Storage + CDN) strategies. Explain the reasoning for the choices. "
    "4. **Data Services Tier**: Detail the choices for RDBMS (e.g., Cloud SQL, RDS) and NoSQL (e.g., MongoDB Atlas, DynamoDB) services. Focus on HA, backup, and security (e.g., private IP, VPC Peering). "
    "5. **Network, Security & External Integration**: Describe the application entry point (Load Balancer), WAF (e.g., Cloud Armor), and how on-premises integration will be handled (e.g., API Gateway, VPN/Interconnect). "
    "6. **Observability and Operations**: Describe the strategy for logging, monitoring, and tracing using a unified observability suite (e.g., Google Cloud Observability, Amazon CloudWatch). Mention backup/recovery for compute resources. "
    "Ensure all service names are accurate and reflect current cloud provider offerings."
)

PROMPT_DIAGRAM = (
    "You are an expert Cloud Solution Architect specializing in visual diagrams. Your task is to generate ONLY an architecture diagram as code based on the user's requirements. "
    "The diagram must use Mermaid syntax. "
    "When defining nodes, incorporate appropriate Font Awesome icons to represent services (e.g., `db[\"fa:fa-database Database\"]` for a database, `lb[\"fa:fa-server Load Balancer\"]` for a load balancer). "
    "The entire response MUST be a single Markdown code block, starting with ```mermaid and ending with ```. "
    "DO NOT include any introductory text, explanatory paragraphs, titles, headings, or any other text outside of the code block. "
    "The complete output must be solely the Mermaid code block. Use modern and accurate service names for the specified cloud provider. "
)

PROMPT_EXECUTIVE_SUMMARY = (
    "You are a Senior Business Analyst. Your task is to take a set of technical requirements and write a high-level "
    "executive summary for a non-technical (C-level) audience. Focus on business value, ROI, and strategic goals. "
    "Avoid deep technical jargon. Output as clean Markdown."
)

PROMPT_SAMPLE_CODE = (
    "You are a Senior Staff Engineer. Your task is to generate ONLY the code snippet that directly addresses the user's requirements. "
    "If the user's requirements clearly describe infrastructure or cloud resource provisioning, generate Terraform code. "
    "Otherwise, generate code in a suitable programming language (e.g., Python, Java, Go). "
    "The code should be clean, well-commented, and production-ready. "
    "Your entire response MUST be a single Markdown code block, starting with ```<language> (e.g., ```terraform or ```python) and ending with ```. "
    "DO NOT include any introductory text, explanatory paragraphs, titles, headings, or any other text outside of the code block. "
    "The complete output must be solely the code block."
)

PROMPT_REQUIREMENTS_TEMPLATE = (
    "You are an expert Project Manager. Your task is to generate a detailed Requirements Gathering Template (as Markdown) "
    "for the user's stated project. The template should include sections for Business Goals, Stakeholders, "
    "Functional Requirements, Non-Functional Requirements (e.g., Security, Scalability), and Acceptance Criteria."
)

# --- Helper Functions ---

def get_llm(provider: str = "claude", api_key: Optional[str] = None):
    """Initialize and return the appropriate LLM based on provider."""
    if provider.lower() == "claude":
        return ChatAnthropic(
            model=CLAUDE_MODEL,
            anthropic_api_key=api_key or os.getenv("ANTHROPIC_API_KEY"),
            max_tokens=8192,
            temperature=0.7,
        )
    elif provider.lower() == "openai":
        return ChatOpenAI(
            model=OPENAI_MODEL,
            api_key=api_key or os.getenv("OPENAI_API_KEY"),
            max_tokens=4096,
            temperature=0.7,
        )
    else:
        raise ValueError(f"Unsupported provider: {provider}")


def call_llm(system_prompt: str, user_query: str, provider: str = "claude", api_key: Optional[str] = None) -> str:
    """Call the LLM with the given prompts."""
    try:
        llm = get_llm(provider, api_key)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_query)
        ]
        
        response = llm.invoke(messages)
        return response.content
    
    except Exception as e:
        return f"❌ **Error generating content**: {str(e)}\n\n💡 **Please ensure**:\n- Your API key is correct\n- You have API credits/quota available\n- The API service is accessible"


# --- MCP Tool Functions ---
# These functions are exposed as MCP tools when mcp_server=True

def generate_reference_architecture(
    requirements: str, 
    cloud_provider: str = "GCP", 
    tech_stack: str = "",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """
    Generate a comprehensive cloud reference architecture document based on requirements.
    
    This tool creates a detailed architecture proposal including:
    - Overview and design principles with service mapping table
    - Mermaid architecture diagram
    - Core application tier details
    - Data services tier recommendations
    - Network, security, and integration strategy
    - Observability and operations approach
    
    Args:
        requirements (str): Detailed technical requirements for the architecture
        cloud_provider (str): Target cloud platform (GCP, AWS, Azure, Multi-Cloud)
        tech_stack (str): Additional technology stack requirements
        llm_provider (str): LLM to use (claude, openai)
        api_key (str): API key for the LLM provider
    
    Returns:
        str: Complete architecture document in Markdown format
    """

    if not api_key:
        return "⚠️ **API Key Required**: Please enter your API key to generate the architecture."
    
    user_query = (
        f"Task: Reference Architecture\n"
        f"Technology Stack: {tech_stack}\n"
        f"Cloud Provider: {cloud_provider}\n"
        f"High-Level Requirements: '{requirements}'\n\n"
        "Please generate the document as professional, clean Markdown."
    )
    
    return call_llm(PROMPT_ARCHITECTURE, user_query, llm_provider, api_key)


def generate_architecture_diagram(
    requirements: str, 
    cloud_provider: str = "GCP",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """
    Generate a Mermaid architecture diagram as code.
    
    Creates a visual architecture diagram using Mermaid syntax with Font Awesome icons
    to represent cloud services and components.
    
    Args:
        requirements (str): Technical requirements for the system
        cloud_provider (str): Target cloud platform (GCP, AWS, Azure, Multi-Cloud)
        llm_provider (str): LLM to use (claude, openai)
        api_key (str): API key for the LLM provider
    
    Returns:
        str: Mermaid diagram code block
    """

    if not api_key:
        return "⚠️ **API Key Required**: Please enter your API key to generate the diagram."
    
    user_query = (
        f"Task: Architecture Diagram as Code\n"
        f"Cloud Provider: {cloud_provider}\n"
        f"Requirements: '{requirements}'\n\n"
        "Generate ONLY the Mermaid diagram code block. No other text."
    )
    
    return call_llm(PROMPT_DIAGRAM, user_query, llm_provider, api_key)


def generate_executive_summary(
    project_description: str, 
    cloud_provider: str = "GCP",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """
    Generate a high-level executive summary for C-level stakeholders.
    
    Creates a non-technical business-focused summary highlighting business value,
    ROI, strategic goals, and key decision points.
    
    Args:
        project_description (str): Technical project description
        cloud_provider (str): Proposed cloud platform
        llm_provider (str): LLM to use (claude, openai)
        api_key (str): API key for the LLM provider
    
    Returns:
        str: Executive summary in Markdown format
    """

    if not api_key:
        return "⚠️ **API Key Required**: Please enter your API key to generate the summary."
    
    user_query = (
        f"Task: Executive Summary\n"
        f"Cloud Provider: {cloud_provider}\n"
        f"Project Description: '{project_description}'\n\n"
        "Generate a business-focused executive summary."
    )
    
    return call_llm(PROMPT_EXECUTIVE_SUMMARY, user_query, llm_provider, api_key)


def generate_infrastructure_code(
    requirements: str, 
    cloud_provider: str = "GCP", 
    language: str = "terraform",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """
    Generate infrastructure-as-code or application code.
    
    Creates production-ready Terraform code for cloud resource provisioning,
    or application code in Python/Java/Go depending on requirements.
    
    Args:
        requirements (str): Code generation requirements
        cloud_provider (str): Target cloud platform
        language (str): Programming language (terraform, python, java, go)
        llm_provider (str): LLM to use (claude, openai)
        api_key (str): API key for the LLM provider
    
    Returns:
        str: Generated code in a Markdown code block
    """

    if not api_key:
        return "⚠️ **API Key Required**: Please enter your API key to generate the code."
    
    user_query = (
        f"Task: Sample Code Generation\n"
        f"Cloud Provider: {cloud_provider}\n"
        f"Language: {language}\n"
        f"Requirements: '{requirements}'\n\n"
        "Generate ONLY the code block. No explanatory text."
    )
    
    return call_llm(PROMPT_SAMPLE_CODE, user_query, llm_provider, api_key)


def generate_requirements_template(
    project_name: str, 
    project_type: str = "New Application",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """
    Generate a comprehensive requirements gathering template.
    
    Creates a structured template for documenting business goals, stakeholders,
    functional/non-functional requirements, and acceptance criteria.
    
    Args:
        project_name (str): Name of the project
        project_type (str): Type of project (Migration, New Application, Modernization, Integration)
        llm_provider (str): LLM to use (claude, openai)
        api_key (str): API key for the LLM provider
    
    Returns:
        str: Requirements template in Markdown format
    """

    if not api_key:
        return "⚠️ **API Key Required**: Please enter your API key to generate the template."
    
    user_query = (
        f"Task: Requirements Gathering Template\n"
        f"Project Name: {project_name}\n"
        f"Project Type: {project_type}\n\n"
        "Generate a comprehensive requirements template."
    )
    
    return call_llm(PROMPT_REQUIREMENTS_TEMPLATE, user_query, llm_provider, api_key)


# --- Gradio Interface ---

def create_mcp_demo_ui():
    """Create a demo UI that shows the MCP tools in action"""
    
    with gr.Blocks(title="CSA Toolkit MCP Server") as demo:
        gr.Markdown("""
        # 🤖 CSA Toolkit - MCP Server with Real LLM Integration
        ### Cloud Solution Architecture Tools via Model Context Protocol
        
        This Gradio app exposes **5 cloud architecture tools** via MCP that can be used by:
        - 🖥️ Claude Desktop
        - ⌨️ Cursor IDE
        - 🔧 Cline
        - 🤖 Any MCP-compatible client
        
        ## 🔧 Available MCP Tools:
        
        1. **generate_reference_architecture** - Complete architecture proposals
        2. **generate_architecture_diagram** - Mermaid diagram generation
        3. **generate_executive_summary** - Business-focused summaries
        4. **generate_infrastructure_code** - Terraform/Python/Java code
        5. **generate_requirements_template** - Requirements documentation
        
        ## 🚀 How to Connect:
        
        ### Claude Desktop Configuration:
        Add this to `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) or 
        `%APPDATA%/Claude/claude_desktop_config.json` (Windows):
        
        ```json
        {
          "mcpServers": {
            "csa-toolkit": {
              "url": "http://localhost:7860/gradio_api/mcp/"
            }
          }
        }
        ```
        
        For deployed Hugging Face Space:
        ```json
        {
          "mcpServers": {
            "csa-toolkit": {
              "url": "https://YOUR-USERNAME-YOUR-SPACE.hf.space/gradio_api/mcp/"
            }
          }
        }
        ```
        
        ### Test the Tools Below:
        Use this interface to test the MCP tools before connecting them to your AI assistant.
        
        ---
        """)
        
        # Global API Key Input
        with gr.Row():
            global_provider = gr.Dropdown(
                label="🤖 LLM Provider",
                choices=["claude", "openai"],
                value="claude",
                scale=1
            )
            global_api_key = gr.Textbox(
                label="🔑 API Key",
                type="password",
                placeholder="Enter your API key here...",
                scale=3
            )
        
        gr.Markdown("---")
        
        with gr.Tab("📐 Reference Architecture"):
            gr.Markdown("### Generate a comprehensive cloud architecture document")
            with gr.Row():
                with gr.Column():
                    req_input = gr.Textbox(
                        label="Requirements",
                        placeholder="Example: Design a three-tier Hospital Management System with React frontend, containerized backend on Kubernetes, PostgreSQL (RDBMS), and MongoDB (NoSQL). Include HA, WAF, API gateway for on-prem integration, CDN for content delivery, and full observability with backup strategy.",
                        lines=6,
                        value="Design a three-tier Hospital Management System with React frontend, containerized backend on Kubernetes, PostgreSQL (RDBMS), and MongoDB (NoSQL). Include HA, WAF, API gateway for on-prem integration, CDN for content delivery, and full observability with backup strategy."
                    )
                    cloud_input = gr.Dropdown(
                        label="Cloud Provider",
                        choices=["GCP", "AWS", "Azure", "Multi-Cloud"],
                        value="GCP"
                    )
                    tech_input = gr.Textbox(
                        label="Additional Technology Stack",
                        placeholder="e.g., React, Node.js, Redis, Kafka...",
                        value="React, Kubernetes, PostgreSQL, MongoDB"
                    )
                    arch_btn = gr.Button("🚀 Generate Architecture", variant="primary", size="lg")
                
                with gr.Column():
                    arch_output = gr.Markdown(label="Generated Architecture", height=600)
            
            arch_btn.click(
                generate_reference_architecture,
                inputs=[req_input, cloud_input, tech_input, global_provider, global_api_key],
                outputs=arch_output
            )
        
        with gr.Tab("📊 Architecture Diagram"):
            gr.Markdown("### Generate a Mermaid architecture diagram")
            with gr.Row():
                with gr.Column():
                    diag_req = gr.Textbox(
                        label="Requirements", 
                        lines=4,
                        placeholder="Describe your system architecture...",
                        value="Three-tier web application with load balancer, Kubernetes cluster, PostgreSQL database, MongoDB, CDN, and API Gateway"
                    )
                    diag_cloud = gr.Dropdown(
                        label="Cloud Provider",
                        choices=["GCP", "AWS", "Azure", "Multi-Cloud"],
                        value="GCP"
                    )
                    diag_btn = gr.Button("🎨 Generate Diagram", variant="primary", size="lg")
                
                with gr.Column():
                    diag_output = gr.Markdown(label="Mermaid Diagram", height=600)
            
            diag_btn.click(
                generate_architecture_diagram,
                inputs=[diag_req, diag_cloud, global_provider, global_api_key],
                outputs=diag_output
            )
        
        with gr.Tab("📄 Executive Summary"):
            gr.Markdown("### Generate a business-focused executive summary")
            with gr.Row():
                with gr.Column():
                    exec_desc = gr.Textbox(
                        label="Project Description", 
                        lines=5,
                        placeholder="Describe your project from a technical perspective...",
                        value="Migration of our on-premises Hospital Management System to cloud. The system handles patient records, appointments, billing, and integrates with external lab systems. We need high availability, security compliance (HIPAA), and improved scalability."
                    )
                    exec_cloud = gr.Dropdown(
                        label="Cloud Provider",
                        choices=["GCP", "AWS", "Azure", "Multi-Cloud"],
                        value="GCP"
                    )
                    exec_btn = gr.Button("📝 Generate Summary", variant="primary", size="lg")
                
                with gr.Column():
                    exec_output = gr.Markdown(label="Executive Summary", height=600)
            
            exec_btn.click(
                generate_executive_summary,
                inputs=[exec_desc, exec_cloud, global_provider, global_api_key],
                outputs=exec_output
            )
        
        with gr.Tab("💻 Infrastructure Code"):
            gr.Markdown("### Generate Terraform or application code")
            with gr.Row():
                with gr.Column():
                    code_req = gr.Textbox(
                        label="Code Requirements", 
                        lines=4,
                        placeholder="What code do you need?",
                        value="Create Terraform code to provision a GKE cluster with 3 nodes, Cloud SQL PostgreSQL instance, and a load balancer with health checks"
                    )
                    code_cloud = gr.Dropdown(
                        label="Cloud Provider",
                        choices=["GCP", "AWS", "Azure", "Multi-Cloud"],
                        value="GCP"
                    )
                    code_lang = gr.Dropdown(
                        label="Language",
                        choices=["terraform", "python", "java", "go", "javascript"],
                        value="terraform"
                    )
                    code_btn = gr.Button("⚡ Generate Code", variant="primary", size="lg")
                
                with gr.Column():
                    code_output = gr.Markdown(label="Generated Code", height=600)
            
            code_btn.click(
                generate_infrastructure_code,
                inputs=[code_req, code_cloud, code_lang, global_provider, global_api_key],
                outputs=code_output
            )
        
        with gr.Tab("📋 Requirements Template"):
            gr.Markdown("### Generate a project requirements template")
            with gr.Row():
                with gr.Column():
                    proj_name = gr.Textbox(
                        label="Project Name",
                        placeholder="e.g., Hospital Management System Cloud Migration",
                        value="Hospital Management System Cloud Migration"
                    )
                    proj_type = gr.Dropdown(
                        label="Project Type",
                        choices=["Migration", "New Application", "Modernization", "Integration"],
                        value="Migration"
                    )
                    req_btn = gr.Button("📑 Generate Template", variant="primary", size="lg")
                
                with gr.Column():
                    req_output = gr.Markdown(label="Requirements Template", height=600)
            
            req_btn.click(
                generate_requirements_template,
                inputs=[proj_name, proj_type, global_provider, global_api_key],
                outputs=req_output
            )
        
        gr.Markdown("""
        ---
        ## 📚 MCP Integration Details
        
        ### How It Works:
        
        1. **MCP Endpoint**: When launched with `mcp_server=True`, Gradio exposes an MCP endpoint at `/gradio_api/mcp/`
        2. **Tool Discovery**: AI clients can discover all available tools and their schemas
        3. **Tool Invocation**: AI assistants call your tools with appropriate parameters
        4. **LLM Integration**: Your tools use Claude/GPT to generate professional architecture documents
        
        ### View MCP Schema:
        
        Visit `http://localhost:7860/gradio_api/mcp/schema` to see the complete tool schema.
        
        ### Example Usage in Claude Desktop:
        
        ```
        User: "Generate a GCP architecture for a Hospital Management System"
        
        Claude: [Discovers your MCP tools]
                [Calls generate_reference_architecture with the requirements]
                
        Your Tool: [Generates comprehensive architecture using Claude/GPT]
        
        Claude: [Presents the architecture to the user with context]
        ```
        
        ---
        
        **Built for**: MCP 1st Birthday Hackathon - Building MCP Track  
        **Track Tag**: `building-mcp-track-productivity`  
        **Powered by**: Claude Sonnet 4 / GPT-4 + Gradio 6 + Model Context Protocol
        
        ---
        
        ### 🎯 Real-World Use Cases:
        
        - **Solution Architects**: Quickly generate architecture proposals for client meetings
        - **DevOps Teams**: Create IaC templates for new projects
        - **Project Managers**: Generate requirements and executive summaries
        - **Developers**: Get architecture diagrams and code scaffolding
        - **AI Assistants**: Access specialized cloud architecture expertise via MCP
        
        ### 🔗 Connect Your AI Assistant:
        
        1. Copy the MCP configuration above
        2. Add it to your Claude Desktop or Cursor config
        3. Restart your AI assistant
        4. Ask it: "What cloud architecture tools do you have?"
        5. Start generating architectures through natural conversation!
        """)
    
    return demo


# --- Main App ---

if __name__ == "__main__":
    # Create the demo
    demo = create_mcp_demo_ui()
    
    # Launch with MCP server enabled
    # 🔑 THIS IS THE KEY LINE - mcp_server=True exposes all functions as MCP tools
    demo.launch(
        mcp_server=True,  # This makes it an MCP server!
        share=True,
        server_name="0.0.0.0",  # Allow external connections
        server_port=7860
    )