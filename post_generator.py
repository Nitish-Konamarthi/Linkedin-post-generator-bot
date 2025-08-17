from llm_helper import llm
from few_shot import FewShotPosts

# Initialize FewShotPosts once to be more efficient
try:
    few_shot_handler = FewShotPosts()
except FileNotFoundError:
    print("Error: 'data/processed_posts.json' not found. Please run preprocess.py first.")
    few_shot_handler = None

def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    if length == "Medium":
        return "6 to 10 lines"
    if length == "Long":
        return "11 to 15 lines"
    return "a few lines" # Default case

def generate_post(length, language, tag, tone):
    """
    Generates a post by invoking the LLM with a detailed prompt.
    Now includes tone and asks for hashtags.
    """
    prompt = get_prompt(length, language, tag, tone)
    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error generating post: {e}"

def get_prompt(length, language, tag, tone):
    """
    Constructs the prompt for the LLM, now including tone and a request for hashtags.
    """
    length_str = get_length_str(length)

    prompt = f'''
    Generate a LinkedIn post using the below information. No preamble.

    1) Topic: {tag}
    2) Tone: {tone}
    3) Length: {length_str}
    4) Language: {language}
    If Language is Hinglish then it means it is a mix of Hindi and English. 
    The script for the generated post should always be in the English alphabet.

    After the post, on a new line, provide 3 to 5 relevant hashtags. Do not add any introductory text like "Here are some hashtags:" before them.
    '''
    
    if few_shot_handler:
        examples = few_shot_handler.get_filtered_posts(length, language, tag)

        if len(examples) > 0:
            prompt += "\n\nUse a writing style similar to the following examples:"

            for i, post in enumerate(examples):
                post_text = post.get('text', '')
                prompt += f'\n\n--- Example {i+1} ---\n{post_text}'

                if i == 1: # Use max two samples
                    break

    return prompt

if __name__ == "__main__":
    if few_shot_handler:
        # Example call with the new 'tone' argument
        print(generate_post("Medium", "English", "Mental Health", "Inspirational"))
