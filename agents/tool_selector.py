def choose_tool(model, question):

    prompt = f"""
    You are a tool selection agent.

    Available tools:

    1. calculator
       - mathematical calculations

    2. search
       - latest news
       - current information

    3. rag
       - resume
       - projects
       - skills
       - education

    4. planner
       - research tasks
       - create plans
       - multi-step tasks

    5. chat
       - normal conversation

    Return ONLY one word:

    calculator
    search
    rag
    planner
    chat

    Question:
    {question}
    """

    response = model.generate_content(prompt)

    return response.text.strip().lower()
