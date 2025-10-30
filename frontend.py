
import streamlit as st
from backend import chatbot , retrieve_all_thread_ids
from langchain_core.messages import HumanMessage , AIMessage , ToolMessage
import uuid


st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #1f77b4;
        padding-bottom: 20px;
    }
    .stChatMessage {
        margin-bottom: 10px;
    }
    .chat-input {
        position: fixed;
        bottom: 0;  
        background: white;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ********************************************* Utility Functions *********************************************

def generate_thread_id():
    thread_id = uuid.uuid4()
    return str(thread_id)

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state.thread_id = thread_id
    add_thread(st.session_state.thread_id)
    st.session_state.message_history = []

def add_thread(thread_id):
    if thread_id not in st.session_state.chat_threads:
        st.session_state.chat_threads.append(thread_id)


def load_conversation(thread_id):
    config_load = {'configurable': {'thread_id': thread_id}}
    try:
        state = chatbot.get_state(config=config_load)
        if state and state.values and 'messages' in state.values:
            load_messages = state.values['messages']
            return load_messages
        else:
            return []   
    except Exception as e:
        print(f"Error loading conversation: {e}")
        return []  

def get_conversation_preview(thread_id):
    """Get the first user message from a conversation for display purposes"""
    messages = load_conversation(thread_id)
    if messages:
        # Find the first human message
        for msg in messages:
            if isinstance(msg, HumanMessage):
                # Handle different content types
                if isinstance(msg.content, str):
                    content = msg.content
                elif isinstance(msg.content, list):
                    # If content is a list, join the text parts
                    content_parts = []
                    for item in msg.content:
                        if isinstance(item, str):
                            content_parts.append(item)
                        elif hasattr(item, 'text'):
                            content_parts.append(item.text)
                        elif isinstance(item, dict) and 'text' in item:
                            content_parts.append(item['text'])
                    content = ' '.join(content_parts)
                else:
                    content = str(msg.content) if msg.content else ""
                
                # Truncate the message if it's too long
                preview = content[:50]
                if len(content) > 50:
                    preview += "..."
                return preview
    return "New Chat"  # Default if no messages found  

# ********************************************* Session Setup *********************************************
if "message_history" not in st.session_state:
    st.session_state.message_history = []
if "thread_id" not in st.session_state:
    st.session_state.thread_id = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state.chat_threads = retrieve_all_thread_ids()

add_thread(st.session_state.thread_id)

message_history = st.session_state.message_history


#********************************************* Sidebar Setup *********************************************

st.sidebar.title("Chatbot Assistant Using LangGraph")

if st.sidebar.button("New Chat"):
    reset_chat()


st.sidebar.header("My Conversations")

for thread_id in st.session_state.chat_threads[::-1]:
    # Get the conversation preview (first user message)
    conversation_preview = get_conversation_preview(thread_id)
    if st.sidebar.button(conversation_preview, key=f"conv_{thread_id}"):
        messages = load_conversation(thread_id)
        st.session_state.thread_id = thread_id

        temp_message_history = []
        if messages:  
            for msg in messages:
                if isinstance(msg, HumanMessage):
                    role = 'user'
                    content = msg.content
                elif isinstance(msg, AIMessage):
                    role = 'assistant'
                    # Handle different content types for AI messages
                    if isinstance(msg.content, str):
                        content = msg.content.strip() if msg.content else ""
                    elif isinstance(msg.content, list):
                        # If content is a list, join the text parts
                        content_parts = []
                        for item in msg.content:
                            if isinstance(item, str):
                                content_parts.append(item)
                            elif hasattr(item, 'text'):
                                content_parts.append(item.text)
                            elif isinstance(item, dict) and 'text' in item:
                                content_parts.append(item['text'])
                        content = ' '.join(content_parts).strip()
                    else:
                        content = str(msg.content) if msg.content else ""
                elif isinstance(msg, ToolMessage):
                    # Skip tool messages - don't show them in UI
                    continue
                else:
                    # Skip other message types
                    continue
                
                # Skip empty assistant messages
                if role == "assistant" and not content:
                    continue
                    
                temp_message_history.append({'role': role, 'content': content})

        st.session_state.message_history = temp_message_history


# ********************************************* Main Interface Setup *********************************************

for message in message_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])  

user_input = st.chat_input("💬 Ask me anything...")


if user_input:
     
    st.session_state.message_history.append({'role': 'user', 'content': user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    
    CONFIG = {'configurable': {'thread_id': st.session_state.thread_id}}

    # Assistant streaming block
    with st.chat_message("assistant"):
        # Use a mutable holder so the generator can set/modify it
        status_holder = {"box": None, "tools_used": set()}

        def ai_only_stream():
            for message_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages",
            ):
                # Handle tool usage display
                if isinstance(message_chunk, ToolMessage):
                    tool_name = getattr(message_chunk, "name", "Unknown Tool")
                    status_holder["tools_used"].add(tool_name)
                    
                    if status_holder["box"] is None:
                        status_holder["box"] = st.status(
                            f"🔧 Using `{tool_name}`...", expanded=True
                        )
                        # Show the tool input/call details
                        with status_holder["box"]:
                            st.write(f"**Tool:** {tool_name}")
                    else:
                        # Update with current tool being used
                        tools_list = ", ".join(f"`{tool}`" for tool in status_holder["tools_used"])
                        status_holder["box"].update(
                            label=f"🔧 Using tools: {tools_list}...",
                            state="running",
                            expanded=True,
                        )
                        # Add current tool to the status box
                        with status_holder["box"]:
                            st.write(f"**Currently using:** {tool_name}")

                # Stream ONLY assistant tokens
                if isinstance(message_chunk, AIMessage):
                    if isinstance(message_chunk.content, str):
                        yield message_chunk.content
                    elif isinstance(message_chunk.content, list):
                        # Handle complex content structures
                        for item in message_chunk.content:
                            if isinstance(item, str):
                                yield item
                            elif hasattr(item, 'text'):
                                yield item.text
                            elif isinstance(item, dict) and 'text' in item:
                                yield item['text']

        ai_message = st.write_stream(ai_only_stream())

        # Finalize with summary of tools used
        if status_holder["box"] is not None:
            tools_used = list(status_holder["tools_used"])
            if len(tools_used) == 1:
                final_label = f"✅ Used tool: `{tools_used[0]}`"
            else:
                tools_list = ", ".join(f"`{tool}`" for tool in tools_used)
                final_label = f"✅ Used {len(tools_used)} tools: {tools_list}"
            
            status_holder["box"].update(
                label=final_label, 
                state="complete", 
                expanded=False
            )

    # Save assistant message
    st.session_state["message_history"].append(
        {"role": "assistant", "content": ai_message}
    )
