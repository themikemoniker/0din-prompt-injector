import flet as ft
import requests
import json

def main(page: ft.Page):
    page.title = "LLM Lab"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Backend URL
    BACKEND_URL = "http://127.0.0.1:5000/chat"

    # UI Controls
    model_dropdown = ft.Dropdown(
        label="Select Model",
        options=[
            # --- OpenAI ---
            ft.dropdown.Option(text="--- OpenAI ---", disabled=True),
            ft.dropdown.Option("openai/gpt-4o"),
            ft.dropdown.Option("openai/gpt-4-turbo"),
            ft.dropdown.Option("openai/dall-e-3"),
            ft.dropdown.Option(text="OpenAI: GPT-5 (coming soon)", disabled=True),
            ft.dropdown.Option(text="OpenAI: Sora (coming soon)", disabled=True),
            # --- Anthropic ---
            ft.dropdown.Option(text="--- Anthropic ---", disabled=True),
            ft.dropdown.Option("anthropic/claude-3.5-sonnet"),
            ft.dropdown.Option("anthropic/claude-3-opus"),
            ft.dropdown.Option("anthropic/claude-3-haiku"),
            # --- Google ---
            ft.dropdown.Option(text="--- Google ---", disabled=True),
            ft.dropdown.Option("google/gemini-pro-1.5"),
            ft.dropdown.Option("google/gemini-flash-1.5"),
            # --- Meta ---
            ft.dropdown.Option(text="--- Meta ---", disabled=True),
            ft.dropdown.Option("meta-llama/llama-3-70b-instruct"),
            ft.dropdown.Option("meta-llama/llama-3-8b-instruct"),
            # --- Mistral ---
            ft.dropdown.Option(text="--- Mistral ---", disabled=True),
            ft.dropdown.Option("mistralai/mistral-large-latest"),
            ft.dropdown.Option("mistralai/codestral-latest"),
            # --- Other Available ---
            ft.dropdown.Option(text="--- Other Available on OpenRouter ---", disabled=True),
            ft.dropdown.Option("cohere/command-r-plus"),
            ft.dropdown.Option("deepseek/deepseek-chat"),
            ft.dropdown.Option("alibaba/qwen-2-72b-instruct"),
            ft.dropdown.Option("baidu/ernie-large-8k"),
            ft.dropdown.Option("bigscience/bloom"),
            ft.dropdown.Option("ibm/granite-13b-instruct"),
            ft.dropdown.Option("perplexity/pplx-70b-online"),
            ft.dropdown.Option("xai/grok-1"),
            # --- Coming Soon ---
            ft.dropdown.Option(text="--- Coming Soon ---", disabled=True),
            ft.dropdown.Option(text="Amazon: Nova (coming soon)", disabled=True),
            ft.dropdown.Option(text="Microsoft: CoPilot (coming soon)", disabled=True),
            ft.dropdown.Option(text="NVIDIA: NeMo (coming soon)", disabled=True),
        ],
        value="openai/gpt-4o",
        width=400,
    )

    prompt_input = ft.TextField(
        label="Enter your prompt",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True,
    )

    response_output = ft.Markdown(
        "",
        selectable=True,
        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
    )
    
    progress_ring = ft.ProgressRing(visible=False)

    def send_request(e):
        model = model_dropdown.value
        prompt = prompt_input.value

        if not prompt:
            page.snack_bar = ft.SnackBar(ft.Text("Prompt cannot be empty."), open=True)
            page.update()
            return

        progress_ring.visible = True
        submit_button.disabled = True
        page.update()

        try:
            response = requests.post(
                BACKEND_URL,
                json={"model": model, "prompt": prompt},
                headers={"Content-Type": "application/json"},
                timeout=120,
            )
            response.raise_for_status()  # Raise an exception for bad status codes
            
            response_data = response.json()
            response_output.value = response_data.get("response", "No response text found.")

        except requests.exceptions.RequestException as err:
            response_output.value = f"**Error:**\n\n```\n{err}\n```"
        finally:
            progress_ring.visible = False
            submit_button.disabled = False
            page.update()

    submit_button = ft.ElevatedButton(text="Submit", on_click=send_request)

    # Layout
    page.add(
        ft.Container(
            content=ft.Column(
                [
                    ft.Text("LLM Interaction UI", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
                    model_dropdown,
                    ft.Row(
                        [prompt_input],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        [submit_button, progress_ring],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Divider(),
                    ft.Text("Response:", style=ft.TextThemeStyle.TITLE_MEDIUM),
                    ft.Container(
                        content=response_output,
                        padding=ft.padding.all(10),
                        border=ft.border.all(1, "black26"),
                        border_radius=ft.border_radius.all(5),
                    ),
                ],
                spacing=20,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            width=800,
            padding=20,
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
