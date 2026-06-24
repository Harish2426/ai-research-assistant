def create_plan(model, question):

    try:

        prompt = f"""
        You are an AI planner.

        Break the task into steps.

        Task:
        {question}
        """

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"Planner Error: {e}"