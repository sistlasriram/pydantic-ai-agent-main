# Pydantic AI Search Agent

Video explanation: https://youtu.be/YAo3w7UZmTk

## Deploy on Render

1. Push this project folder to a GitHub repository.
2. In Render, choose **New → Blueprint** and connect that repository. Render will read `render.yaml`.
3. Enter `GROQ_API_KEY` and `TAVILY_API_KEY` when prompted. Keep these values in Render's environment settings; do not commit them to the repository.
4. Deploy the service. Render will install `requirements.txt` and start Streamlit on the port provided by Render.

The included Blueprint uses Render's free web-service plan, which may spin down after inactivity.
