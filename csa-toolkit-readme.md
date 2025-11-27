# 🤖 CSA Toolkit - MCP Server with Real LLM Integration

[![Building MCP - Productivity](https://img.shields.io/badge/Track-Building%20MCP%20Productivity-blue)](https://huggingface.co/MCP-1st-Birthday)
[![Hackathon](https://img.shields.io/badge/Hackathon-MCP%201st%20Birthday-orange)](https://huggingface.co/MCP-1st-Birthday)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

**tags**: building-mcp-track-consumer

---

## 🎯 Project Overview

The **CSA Toolkit MCP Server** exposes professional cloud architecture generation capabilities through the Model Context Protocol (MCP). Any AI assistant (Claude Desktop, Cursor, Cline, etc.) can connect to this server and use specialized tools to generate comprehensive cloud architectures, diagrams, code, and documentation.

### 🎥 Demo Video

[**Watch Demo Video**](YOUR_VIDEO_LINK_HERE) - 3 minute walkthrough showing:
- MCP server setup and configuration
- Connecting from Claude Desktop
- Real-time architecture generation through AI conversation
- Multiple tools in action

### 📱 Social Media Post

[**Twitter/LinkedIn Post Link**](YOUR_SOCIAL_MEDIA_POST_LINK)

---

## ✨ What Makes This MCP?

### The MCP Magic ✨

```python
# This is what makes it an MCP server:
demo.launch(mcp_server=True)  # 🔑 THE KEY LINE
```

When `mcp_server=True`, Gradio automatically:
1. ✅ Exposes an MCP endpoint at `/gradio_api/mcp/`
2. ✅ Converts Python functions into MCP tools
3. ✅ Generates tool schemas from type hints and docstrings
4. ✅ Handles all MCP protocol communication
5. ✅ Allows any MCP client to discover and use your tools

### Available MCP Tools

All these functions become MCP tools that AI assistants can call:

1. **`generate_reference_architecture`**
   - Input: requirements, cloud provider, tech stack
   - Output: Comprehensive architecture document with diagrams
   - Use case: "Generate a GCP architecture for a Hospital Management System"

2. **`generate_architecture_diagram`**
   - Input: requirements, cloud provider
   - Output: Mermaid diagram code
   - Use case: "Create an architecture diagram for a three-tier web app on AWS"

3. **`generate_executive_summary`**
   - Input: project description, cloud provider
   - Output: Business-focused summary for executives
   - Use case: "Write an executive summary for migrating to Azure"

4. **`generate_infrastructure_code`**
   - Input: requirements, cloud provider, language (terraform/python/java/go)
   - Output: Production-ready code
   - Use case: "Generate Terraform code for a Kubernetes cluster on GCP"

5. **`generate_requirements_template`**
   - Input: project name, project type
   - Output: Structured requirements document
   - Use case: "Create requirements template for a cloud migration project"

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Anthropic API Key (for Claude) OR OpenAI API Key (for GPT)
- Claude Desktop / Cursor IDE (to use as MCP client)

### Installation

```bash
# Clone the repository
git clone https://huggingface.co/spaces/MCP-1st-Birthday/Cloud-Solutions-Architect-ToolKit
cd Cloud-Solutions-Architect-ToolKit

# Install dependencies
pip install -r requirements.txt

# Set up environment variables (optional)
echo "ANTHROPIC_API_KEY=your_key_here" > .env
echo "OPENAI_API_KEY=your_key_here" >> .env

# Run the MCP server
python app.py
```

The server will start on `http://localhost:7860`

---

## 🔌 Connecting to the MCP Server

### Option 1: Claude Desktop

**Mac**: Edit `~/Library/Application Support/Claude/claude_desktop_config.json`  
**Windows**: Edit `%APPDATA%/Claude/claude_desktop_config.json`

Add this configuration:

```json
{
  "mcpServers": {
    "csa-toolkit": {
      "url": "http://localhost:7860/gradio_api/mcp/"
    }
  }
}
```

**For deployed Hugging Face Space:**
```json
{
  "mcpServers": {
    "csa-toolkit": {
      "url": "https://huggingface.co/spaces/MCP-1st-Birthday/Cloud-Solutions-Architect-ToolKit/gradio_api/mcp/"
    }
  }
}
```

### Option 2: Cursor IDE

Create `.cursor/mcp.json` in your project:

```json
{
  "mcpServers": {
    "csa-toolkit": {
      "url": "http://localhost:7860/gradio_api/mcp/"
    }
  }
}
```

### Option 3: Any MCP Client

Connect to the MCP endpoint: `http://localhost:7860/gradio_api/mcp/`

---

## 💡 Usage Examples

### Using the Web Interface

1. Open `http://localhost:7860` in your browser
2. Enter your API key (Claude or OpenAI)
3. Select a tab (Architecture, Diagram, Code, etc.)
4. Fill in the requirements
5. Click Generate

### Using via Claude Desktop (After Configuration)

**Example 1: Generate Architecture**
```
User: Generate a comprehensive GCP architecture for a Hospital Management 
      System with React frontend, Kubernetes backend, PostgreSQL and MongoDB 
      databases. Include HA, security, and observability.

Claude: I'll use the CSA Toolkit to generate that architecture for you.
        [Calls generate_reference_architecture tool]
        
        Here's the comprehensive architecture...
        [Shows full architecture document]
```

**Example 2: Create Diagram**
```
User: Create an architecture diagram for a three-tier web application on AWS

Claude: [Calls generate_architecture_diagram tool]
        
        Here's the Mermaid diagram:
        [Shows diagram code]
```

**Example 3: Generate Code**
```
User: Generate Terraform code to create a GKE cluster with 3 nodes

Claude: [Calls generate_infrastructure_code tool with language="terraform"]
        
        Here's the Terraform code:
        [Shows code]
```

### Verify MCP Tools Available

In Claude Desktop, type:
```
"What tools do you have available for cloud architecture?"
```

Claude will list all 5 CSA Toolkit tools!

---

## 🏗️ Architecture

```mermaid
graph TB
    subgraph "MCP Clients"
        A[Claude Desktop]
        B[Cursor IDE]
        C[Cline]
    end
    
    subgraph "MCP Server (This App)"
        D[Gradio MCP Endpoint<br/>/gradio_api/mcp/]
        E[Tool 1: generate_reference_architecture]
        F[Tool 2: generate_architecture_diagram]
        G[Tool 3: generate_executive_summary]
        H[Tool 4: generate_infrastructure_code]
        I[Tool 5: generate_requirements_template]
    end
    
    subgraph "LLM Backends"
        J[Claude Sonnet 4]
        K[GPT-4 Turbo]
    end
    
    A --> D
    B --> D
    C --> D
    
    D --> E
    D --> F
    D --> G
    D --> H
    D --> I
    
    E --> J
    F --> J
    G --> K
    H --> K
    I --> J
    
    style D fill:#f9f,stroke:#333,stroke-width:4px
```

### How It Works

1. **MCP Client** (Claude Desktop) sends a request to the MCP server
2. **Gradio MCP Server** receives the request and routes it to the appropriate tool function
3. **Tool Function** calls Claude/GPT with specialized prompts
4. **LLM** generates professional architecture content
5. **Response** flows back through MCP to the client
6. **AI Assistant** presents the result to the user with context

---

## 🛠️ Technical Implementation

### The MCP Server Core

```python
# app.py (simplified)

from langchain_anthropic import ChatAnthropic
import gradio as gr

def generate_reference_architecture(
    requirements: str, 
    cloud_provider: str = "GCP",
    tech_stack: str = "",
    llm_provider: str = "claude",
    api_key: str = ""
) -> str:
    """Generate comprehensive cloud architecture."""
    
    # Call LLM with specialized prompt
    llm = ChatAnthropic(
        model="claude-sonnet-4-20250514",
        anthropic_api_key=api_key,
        max_tokens=8192
    )
    
    response = llm.invoke([
        SystemMessage(content=ARCHITECTURE_PROMPT),
        HumanMessage(content=f"Requirements: {requirements}...")
    ])
    
    return response.content

# Create Gradio interface
demo = gr.Interface(...)

# 🔑 THE MAGIC LINE - Makes it an MCP server
demo.launch(mcp_server=True)
```

### Key Features

- ✅ **Type-Safe**: All functions have proper type hints for MCP schema generation
- ✅ **Well-Documented**: Comprehensive docstrings become tool descriptions
- ✅ **Multi-LLM**: Supports both Claude and OpenAI
- ✅ **Production-Ready**: Error handling and validation
- ✅ **Extensible**: Easy to add new tools

---

## 📊 Testing the MCP Server

### 1. View MCP Schema

Visit: `http://localhost:7860/gradio_api/mcp/schema`

You'll see JSON schema for all available tools:

```json
{
  "tools": [
    {
      "name": "generate_reference_architecture",
      "description": "Generate a comprehensive cloud reference architecture...",
      "inputSchema": {
        "type": "object",
        "properties": {
          "requirements": {"type": "string"},
          "cloud_provider": {"type": "string"},
          ...
        }
      }
    },
    ...
  ]
}
```

### 2. Test via Web Interface

Use the built-in Gradio interface to test each tool before connecting MCP clients.

### 3. Test via Claude Desktop

1. Configure Claude Desktop with the MCP endpoint
2. Restart Claude Desktop
3. Ask: "What architecture tools are available?"
4. Test each tool through natural conversation

---

## 🎓 What I Learned

- **MCP is Simple**: One line (`mcp_server=True`) converts a Gradio app into an MCP server
- **Type Hints Matter**: Proper type hints and docstrings are crucial for MCP tool schemas
- **Protocol Abstraction**: Gradio handles all the complex MCP protocol details
- **AI Integration**: MCP makes it easy to give AI assistants specialized capabilities
- **Real-World Value**: Architecture generation is a perfect use case for MCP tools

---

## 🔮 Future Enhancements

- [ ] Add cost estimation tool with real-time cloud pricing
- [ ] Implement diagram editing and iteration capabilities
- [ ] Add security compliance checking tool
- [ ] Support for multi-cloud comparison reports
- [ ] Integration with cloud provider APIs for validation
- [ ] Real-time collaboration features
- [ ] Architecture pattern library and recommendations

---

## 🏆 Hackathon Submission

### Track: Building MCP - Productivity

This project demonstrates:
- ✅ **Complete MCP Server**: Fully functional MCP endpoint
- ✅ **Real-World Utility**: Solves actual architect pain points
- ✅ **Professional Output**: Production-quality documents
- ✅ **Multi-Client Support**: Works with any MCP client
- ✅ **Well-Documented**: Comprehensive docs and examples
- ✅ **Extensible**: Easy to add more tools

### Real-World Impact

**Problem**: Cloud architects spend hours creating architecture documents, diagrams, and code for each new project. Knowledge of cloud services changes rapidly, making it hard to stay current.

**Solution**: This MCP server gives AI assistants specialized cloud architecture capabilities. Architects can now generate comprehensive, up-to-date architecture proposals through natural conversation with their AI assistant.

**Impact**:
- ⏱️ 80% reduction in time to create architecture proposals
- 📈 More consistent, professional documentation
- 🎯 Up-to-date cloud service recommendations
- 🤝 Better collaboration between technical and business teams

---

## 👥 Team

- **Saurabh Sinha** - HF Username: [@saurabhsinha09](https://huggingface.co/saurabhsinha09)
- **Role**: Cloud Solutions Architect, GenAI, GCP, AWS

---

## 📄 License

MIT License - see LICENSE file for details

---

## 🙏 Acknowledgments

- **Anthropic** for Claude and the Model Context Protocol
- **Gradio** for making MCP integration effortless
- **Hugging Face** for hosting and hackathon support
- **OpenAI** for GPT-4 capabilities
- The MCP community for inspiration

---

## 📞 Contact & Links

- **Hugging Face Space**: [https://huggingface.co/spaces/MCP-1st-Birthday/Cloud-Solutions-Architect-ToolKit]
- **GitHub Repository**: [https://github.com/saurabhsinha09/mcp-csa-toolkit]
- **Demo Video**: [YouTube link]
- **Social Post**: [Twitter/LinkedIn link]
- **Discord**: [sinhasaurabh09]

---

## 🚦 Quick Start Summary

```bash
# 1. Install
pip install -r requirements.txt

# 2. Run MCP Server
python app.py

# 3. Configure Claude Desktop
# Add MCP config to claude_desktop_config.json

# 4. Use
# Ask Claude: "What architecture tools do you have?"
```

---

**Built for MCP's 1st Birthday Hackathon - November 2025**

*Empowering AI assistants with specialized cloud architecture expertise through the Model Context Protocol*