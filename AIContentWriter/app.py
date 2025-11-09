# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import openai

app = Flask(__name__)
CORS(app)

# Set your OpenAI API key here
openai.api_key = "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"

@app.route('/generate', methods=['POST'])
def generate_content():
    try:
        # Extracting the data from the request
        data = request.json
        job_title = data.get('job_title', '')
        responsibilities = data.get('responsibilities', '')
        keywords = data.get('keywords', '')

        # Create a prompt for the AI to generate content
        prompt = (
            f"Write a LinkedIn job description for a {job_title}. "
            f"The role involves {responsibilities}. The ideal candidate "
            f"should have experience with {keywords}. The description should "
            f"be engaging and optimized for LinkedIn."
        )

        # Call the OpenAI API
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=150,
            temperature=0.7
        )

        # Extract the generated text
        generated_text = response.choices[0].text.strip()

        # Send the generated text back as a JSON response
        return jsonify({"job_description": generated_text}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
