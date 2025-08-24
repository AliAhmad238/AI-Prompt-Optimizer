import streamlit as st
import streamlit as st
from engine import AdvancedPromptOptimizer
from llm_optimizer import optimize_with_llm, PERSONAS, get_accurate_token_count, optimize_with_agent
from translations import get_text, get_persona_options, get_persona_key_from_display
from dotenv import load_dotenv
import os

load_dotenv()

cost_model = {
    "GPT-4": (0.01, 0.03),
    "GPT-5": (0.012, 0.04),  # Premium pricing for latest model
    "Claude Opus": (0.015, 0.075),
    "Claude Sonnet": (0.003, 0.015),
    "LLaMA 2": (0.012, 0.04),
    "Custom": (None, None),
}

def initialize_language():
    """Initialize language from query params or session state."""
    # Get query parameters (modern way)
    query_params = st.query_params
    
    # Check if language is in URL parameters
    if "lang" in query_params:
        lang_code = query_params["lang"]
        # Map language codes back to full names
        lang_map = {"en": "English", "ar": "Arabic", "fr": "French"}
        selected_lang = lang_map.get(lang_code, "English")
    elif "language" in st.session_state:
        selected_lang = st.session_state.language
    else:
        selected_lang = "English"
    
    return selected_lang

def set_language_url(language):
    """Update URL with language parameter."""
    lang_codes = {"English": "en", "Arabic": "ar", "French": "fr"}
    lang_code = lang_codes.get(language, "en")
    st.query_params["lang"] = lang_code

def format_cost(tokens, cost_per_k):
    return f"${tokens * cost_per_k / 1000:.4f}"

def run_chat_interface(language="English"):
    """Chat interface for agent-based interactions"""
    
    # Initialize chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    
    # Display chat messages
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input(get_text("chat_placeholder", language)):
        # Add user message to chat history
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate assistant response
        with st.chat_message("assistant"):
            response = "🤖 Advanced agent functionality coming soon! This will include:\n\n" \
                      "• Memory of conversation context\n" \
                      "• Interactive clarification questions\n" \
                      "• Multi-turn optimization refinement\n" \
                      "• Personalized optimization strategies\n\n" \
                      f"For now, you asked: '{prompt}'"
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.chat_messages.append({"role": "assistant", "content": response})

def display_mcp_connection_info():
    with st.expander("🔌 Connect to MCP Server", expanded=False):
        st.subheader("Setup with your AI assistant")
        
        # Tab selection with local SVG icons
        import base64
        
        # Read and encode SVG files
        def get_svg_icon(filename):
            try:
                with open(f"assets/{filename}", "r") as f:
                    svg_content = f.read()
                    return f"data:image/svg+xml;base64,{base64.b64encode(svg_content.encode()).decode()}"
            except:
                return ""
        
        vscode_icon = get_svg_icon("vscode.svg")
        cursor_icon = get_svg_icon("cursor.svg") 
        claude_icon = get_svg_icon("claude-color.svg")
        
        tab1, tab2, tab3, tab4 = st.tabs([
            "VSCode", 
            "Cursor", 
            "Claude Code", 
            "Claude Desktop"
        ])
        
        # Add custom CSS for tab icons using local SVGs
        st.markdown(
            f"""
            <style>
            .stTabs [data-baseweb="tab-list"] button[data-testid="stTab"]:nth-child(1) {{
                background-image: url('{vscode_icon}');
                background-size: 16px 16px;
                background-repeat: no-repeat;
                background-position: 8px center;
                padding-left: 32px;
            }}
            .stTabs [data-baseweb="tab-list"] button[data-testid="stTab"]:nth-child(2) {{
                background-image: url('{cursor_icon}');
                background-size: 16px 16px;
                background-repeat: no-repeat;
                background-position: 8px center;
                padding-left: 32px;
            }}
            .stTabs [data-baseweb="tab-list"] button[data-testid="stTab"]:nth-child(3) {{
                background-image: url('{claude_icon}');
                background-size: 16px 16px;
                background-repeat: no-repeat;
                background-position: 8px center;
                padding-left: 32px;
            }}
            .stTabs [data-baseweb="tab-list"] button[data-testid="stTab"]:nth-child(4) {{
                background-image: url('{claude_icon}');
                background-size: 16px 16px;
                background-repeat: no-repeat;
                background-position: 8px center;
                padding-left: 32px;
            }}
            </style>
            """,
            unsafe_allow_html=True,
        )
        
        with tab1:
            st.markdown("Copy the snippet below into `.vscode/mcp.json`:")
            st.code(
                """
{
  "servers": {
    "promptcraft-hosted": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://bm-prompt-enhancer.fastmcp.app/mcp"]
    }
  }
}
                """,
                language="json",
            )
        
        with tab2:
            st.markdown("Copy the snippet below into `~/.cursor/mcp.json`:")
            st.code(
                """
{
  "mcpServers": {
    "promptcraft-hosted": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://bm-prompt-enhancer.fastmcp.app/mcp"]
    }
  }
}
                """,
                language="json",
            )
        
        with tab3:
            st.markdown("Run this command in your CLI:")
            st.code(
                "claude mcp add promptcraft-hosted -c npx -a '-y,mcp-remote,https://bm-prompt-enhancer.fastmcp.app/mcp'",
                language="bash"
            )
        
        with tab4:
            st.markdown("Copy the snippet below into `claude_desktop_config.json`:")
            st.code(
                """
{
  "mcpServers": {
    "promptcraft-hosted": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://bm-prompt-enhancer.fastmcp.app/mcp"]
    }
  }
}
                """,
                language="json",
            )

def main():
    st.set_page_config(layout="wide", page_title="Prompt Optimizer")
    
    # Add custom CSS for text wrapping in st.code and language selector styling
    st.markdown(
        """
        <style>
        .stCodeBlock {
            overflow-x: auto;
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        .stCodeBlock code {
            white-space: pre-wrap !important;
            word-wrap: break-word !important;
            overflow-wrap: break-word !important;
        }
        
        /* Language selector styling */
        div[data-testid="column"]:last-child .stSelectbox {
            margin-top: 20px;
        }
        
        div[data-testid="column"]:last-child .stSelectbox > label {
            font-size: 16px !important;
            font-weight: 500 !important;
        }
        
        /* Make language selector compact */
        div[data-testid="column"]:last-child .stSelectbox > div > div {
            min-height: 35px;
        }
        
        /* Right align the language selector */
        div[data-testid="column"]:last-child {
            display: flex;
            flex-direction: column;
            align-items: flex-end;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # Initialize language from URL params or session state
    current_language = initialize_language()
    
    # Header with language selector in top-right corner
    header_col1, header_col2 = st.columns([3, 1])
    
    with header_col1:
        st.title(get_text("welcome_title", current_language))
        st.title(get_text("main_title", current_language))
    
    with header_col2:
        # Language selector in top-right with better styling
        def on_language_change():
            selected = st.session_state.language_selector
            st.session_state.language = selected
            set_language_url(selected)
        
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)  # Add spacing
        st.markdown("**🌍 Language**")
        selected_language = st.selectbox(
            "Select Language",
            ["English", "العربية", "Français"],
            index=["English", "العربية", "Français"].index(
                "العربية" if current_language == "Arabic" else 
                "Français" if current_language == "French" else "English"
            ),
            key="language_selector",
            on_change=on_language_change,
            label_visibility="collapsed"
        )
        
        # Map display names back to internal language codes
        language_map = {"English": "English", "العربية": "Arabic", "Français": "French"}
        selected_language = language_map.get(selected_language, "English")
    
    # Update session state
    st.session_state.language = selected_language

    display_mcp_connection_info()

    col1, col2 = st.columns([0.6, 0.4])  # 60/40 split for better space utilization

    with col1:
        st.subheader(get_text("llm_cost", selected_language))
        model = st.selectbox(get_text("select_llm_model", selected_language), list(cost_model.keys()))

        if model == "Custom":
            input_cost = st.number_input(get_text("input_cost", selected_language), 0.01, 1.0, 0.03)
            output_cost = st.number_input(get_text("output_cost", selected_language), 0.01, 1.0, 0.06)
        else:
            input_cost, output_cost = cost_model[model]

        st.subheader(get_text("optimization_model", selected_language))
        
        # Create columns for the optimizer section
        opt_col1, opt_col2 = st.columns([1, 1])
        
        with opt_col1:
            optimizer_model = st.selectbox(
                get_text("choose_optimizer", selected_language), 
                [
                    "spaCy + Lemminflect",
                    "GPT-5 (Simple LLM Optimization)", 
                    "GPT-5 Search (Agent-Based with Search)", 
                    "Agent (Chat Interface)"
                ]
            )

        persona = "Default"
        api_key_input = ""
        tavily_api_key_input = ""
        aggressiveness = 1.0  # Initialize default value
        
        # Handle different optimizer configurations
        if optimizer_model in ["GPT-5 (Simple LLM Optimization)", "GPT-5 Search (Agent-Based with Search)"]:
            with opt_col2:
                persona_options = get_persona_options(selected_language)
                selected_persona_display = st.selectbox(
                    get_text("choose_persona", selected_language), 
                    persona_options
                )
                # Convert display name back to original key for API calls
                persona = get_persona_key_from_display(selected_persona_display, selected_language)
            
            # API Keys in the same row
            api_col1, api_col2 = st.columns([1, 1])
            with api_col1:
                api_key_input = st.text_input(
                    get_text("api_key_optional", selected_language), 
                    type="password", 
                    help=get_text("api_key_help", selected_language)
                )
            
            if optimizer_model == "GPT-5 Search (Agent-Based with Search)":
                with api_col2:
                    tavily_api_key_input = st.text_input(
                        get_text("tavily_api_key_optional", selected_language), 
                        type="password", 
                        help=get_text("tavily_api_key_help", selected_language)
                    )
        
        elif optimizer_model == "spaCy + Lemminflect":
            with opt_col2:
                aggressiveness = st.slider(
                    get_text("optimization_level", selected_language),
                    0.0,
                    1.0,
                    0.7,
                    help=get_text("optimization_level_help", selected_language),
                )
        
        elif optimizer_model == "Agent (Chat Interface)":
            with opt_col2:
                persona_options = get_persona_options(selected_language)
                selected_persona_display = st.selectbox(
                    get_text("choose_persona", selected_language), 
                    persona_options
                )
                # Convert display name back to original key for API calls
                persona = get_persona_key_from_display(selected_persona_display, selected_language)
            
            # API Keys for agent
            api_col1, api_col2 = st.columns([1, 1])
            with api_col1:
                api_key_input = st.text_input(
                    get_text("api_key_optional", selected_language), 
                    type="password", 
                    help="Required for agent functionality"
                )
            with api_col2:
                tavily_api_key_input = st.text_input(
                    get_text("tavily_api_key_optional", selected_language), 
                    type="password", 
                    help="Optional for search capabilities"
                )

        # Show different interfaces based on optimizer choice
        if optimizer_model == "Agent (Chat Interface)":
            # Chat interface takes over the main area
            st.markdown("---")
            st.subheader(get_text("chat_with_agent", selected_language))
            run_chat_interface(selected_language)
            return  # Exit early for chat interface
        else:
            # Traditional prompt optimization interface
            prompt = st.text_area(
                get_text("original_prompt", selected_language), 
                height=200, 
                placeholder=get_text("prompt_placeholder", selected_language)
            )

    # Optimization button and results (only for non-chat interfaces)
    if st.button(get_text("optimize_button", selected_language), type="primary"):
        if optimizer_model == "spaCy + Lemminflect":
            optimizer = AdvancedPromptOptimizer()
            optimized, orig_toks, new_toks = optimizer.optimize(prompt, aggressiveness)
            
        elif optimizer_model == "GPT-5 (Simple LLM Optimization)":
            api_key = api_key_input if api_key_input else os.getenv("AIMLAPI_API_KEY")
            if not api_key or api_key == "<YOUR_API_KEY>":
                st.error("Please set your AIMLAPI_API_KEY in the .env file or enter it above.")
                return
            
            optimized = optimize_with_llm(prompt, api_key, persona)
            
            orig_toks = get_accurate_token_count(prompt, "gpt-5")
            new_toks = get_accurate_token_count(optimized, "gpt-5")
            
        elif optimizer_model == "GPT-5 Search (Agent-Based with Search)":
            api_key = api_key_input if api_key_input else os.getenv("AIMLAPI_API_KEY")
            tavily_api_key = tavily_api_key_input if tavily_api_key_input else os.getenv("TAVILY_API_KEY")
            if not api_key or api_key == "<YOUR_API_KEY>":
                st.error("Please set your AIMLAPI_API_KEY in the .env file or enter it above.")
                return
            
            optimized = optimize_with_agent(prompt, api_key, persona, tavily_api_key=tavily_api_key)
            
            orig_toks = get_accurate_token_count(prompt, "gpt-5")
            new_toks = get_accurate_token_count(optimized, "gpt-5")

        if orig_toks == 0:
            st.warning("Please enter a valid prompt.")
            return

        # Calculate savings
        token_savings = orig_toks - new_toks
        percent_savings = (token_savings / orig_toks) * 100 if orig_toks > 0 else 0
        input_cost_savings = token_savings * input_cost / 1000
        output_cost_savings = token_savings * output_cost / 1000
        total_cost_savings = input_cost_savings + output_cost_savings

        with col1:
            st.subheader(get_text("optimized_prompt", selected_language))
            st.code(optimized, language="text")

            # Add download button
            st.download_button(
                get_text("download_prompt", selected_language),
                optimized,
                file_name="optimized_prompt.txt",
            )

        with col2:
            st.subheader(get_text("optimization_results", selected_language))
            
            # Show method-specific info
            if optimizer_model == "GPT-5 Search (Agent-Based with Search)":
                st.info("🔍 Research-Enhanced Optimization with intelligent search integration.")
            elif optimizer_model == "GPT-5 (Simple LLM Optimization)":
                st.info("⚡ Fast LLM-based optimization without search.")
            elif optimizer_model == "spaCy + Lemminflect":
                st.info("🔧 Rule-based linguistic optimization.")

            # Token Savings - Percentage First
            st.markdown(
                f"""
                <div style=\"background-color:#f0f2f6;padding:15px;border-radius:10px;margin-bottom:15px;">
                    <h3 style=\"color:#2e86c1;margin-top:0;\">Token Reduction</h3>
                    <div style=\"font-size:28px;font-weight:bold;color:#27ae60;text-align:center;\">
                        {percent_savings:.1f}%
                    </div>
                    <div style=\"text-align:center;color:#7f8c8d;font-size:14px;\">
                        {token_savings} {get_text("tokens_saved", selected_language)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Cost Savings - Percentage First
            if orig_toks > 0 and (input_cost + output_cost) > 0:
                cost_percent_savings = (
                    total_cost_savings
                    / (orig_toks * (input_cost + output_cost) / 1000)
                    * 100
                )
            else:
                cost_percent_savings = 0
            st.markdown(
                f"""
                <div style=\"background-color:#f0f2f6;padding:15px;border-radius:10px;margin-bottom:15px;">
                    <h3 style=\"color:#2e86c1;margin-top:0;\">Cost Reduction</h3>
                    <div style=\"font-size:28px;font-weight:bold;color:#27ae60;text-align:center;\">
                        {cost_percent_savings:.1f}%
                    </div>
                    <div style=\"text-align:center;color:#7f8c8d;font-size:14px;\">
                        ${total_cost_savings:.4f} {get_text("saved_per_call", selected_language)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Visual indicator with percentage
            st.progress(min(1.0, max(0.0, percent_savings / 100)))
            st.caption(f"Prompt reduced to {100-percent_savings:.1f}% of original size")
            
            # Detailed Breakdown
            with st.expander(get_text("cost_analysis", selected_language)):
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown(
                        f"**Input Cost**\n\n"
                        f"Original: {format_cost(orig_toks, input_cost)}\n\n"
                        f"Optimized: {format_cost(new_toks, input_cost)}\n\n"
                        f"Saved: {format_cost(token_savings, input_cost)}"
                    )
                with col_b:
                    st.markdown(
                        f"**Output Cost**\n\n"
                        f"Original: {format_cost(orig_toks, output_cost)}\n\n"
                        f"Optimized: {format_cost(new_toks, output_cost)}\n\n"
                        f"Saved: {format_cost(token_savings, output_cost)}"
                    )

            # Optimization report
            with st.expander(get_text("applied_optimizations", selected_language)):
                if optimizer_model == "GPT-5 Search (Agent-Based with Search)":
                    st.markdown("🤖 **Agent-Based Optimization**")
                    st.markdown("• Intelligent search query generation")
                    st.markdown("• Context-aware prompt enhancement")
                    st.markdown("• Persona-specific optimization")
                    st.markdown("• Autonomous decision-making process")
                elif optimizer_model == "GPT-5 (Simple LLM Optimization)":
                    st.markdown("⚡ **Simple LLM Optimization**")
                    st.markdown("• Direct prompt optimization")
                    st.markdown("• Persona-specific guidelines")
                    st.markdown("• Fast processing")
                    st.markdown("• No search enhancement")
                else:
                    st.markdown("🔧 **Rule-Based Optimization**")
                    st.markdown(f"• Optimization aggressiveness: {aggressiveness*100:.0f}%")

                st.markdown("### Share Your Savings")
                optimization_method = {
                    "spaCy + Lemminflect": f"Rule-based (Level: {aggressiveness*100:.0f}%)",
                    "GPT-5 (Simple LLM Optimization)": f"Simple LLM ({persona})",
                    "GPT-5 Search (Agent-Based with Search)": f"Agent+Search ({persona})"
                }
                st.code(
                    f"Saved {token_savings} tokens (${total_cost_savings:.4f}) with #PromptOptimizer\n"
                    f"Method: {optimization_method.get(optimizer_model, 'Unknown')}"
                )

if __name__ == "__main__":
    main()