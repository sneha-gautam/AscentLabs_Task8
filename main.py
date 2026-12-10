
from groq import Groq
from getpass import getpass
from datetime import date
from rich.console import Console
from rich.markdown import Markdown
from rich.align import Align
import time

console = Console()

key = getpass("Enter API key: ").strip()
client = Groq(api_key=key)

history = []


def welcome():
    console.clear()
    console.rule(style="magenta")

    console.print(Align.center(
        "[bold bright_magenta]✦  A U R A  ✦[/]"
    ))

    console.print(Align.center(
        "[dim]Your Personal AI Companion[/]"
    ))

    console.print(Align.center(
        "[green]● Ready to chat[/]"
    ))

    console.print(Align.center(
        date.today().strftime("%A, %d %B %Y")
    ), style="dim")

    console.rule(style="magenta")

    console.print(Align.center(
        "[dim]clear · Reset   help · Commands   exit · Quit[/]"
    ))


welcome()

while True:

    msg = console.input("\n[bold cyan]YOU › [/]").strip()

    if msg.lower() == "exit":
        console.print("\n[magenta]✦ AURA[/]")
        console.print("Goodbye! See you soon.")
        break

    elif msg.lower() == "clear":
        history.clear()
        welcome()
        console.print("[green]New conversation started.[/]")

    elif msg.lower() == "help":
        console.print(Markdown("""
### Available Commands

- `clear` — Reset conversation
- `date YYYY-MM-DD` — Check weekday
- `help` — Show commands
- `exit` — Close AURA
"""))

    elif msg.lower().startswith("date "):
        try:
            day = date.fromisoformat(msg[5:].strip())

            console.print("\n[bold magenta]✦ AURA[/]")
            console.print(day.strftime("%A, %d %B %Y"))

        except ValueError:
            console.print("[yellow]Use: date YYYY-MM-DD[/]")

    elif not msg:
        console.print("[dim]Enter a message to continue.[/]")

    else:
        try:
            prompt = f"""
You are AURA, a friendly and helpful AI assistant.

Today is {date.today().strftime('%A, %d %B %Y')}.

Give accurate, natural and concise answers.
Remember previous messages.

Use code execution for mathematics, dates,
weekdays, ages and numerical calculations.

Use browser search for current information
and uncertain facts. Provide reliable sources.

Never invent facts or sources.
Never claim verification without using a tool.
Admit uncertainty instead of guessing.
Recheck answers when corrected.

Reply in the user's language.
Avoid unnecessary emojis and long introductions.
Adapt your tone to the user's mood and communication style.
Understand common typos using conversation context.
Respond naturally to casual conversations.
Support English, Hindi and Hinglish.
Keep casual replies short and friendly.
Give detailed explanations only when needed.
Avoid repetitive greetings and generic responses.
Be empathetic without giving unnecessary advice.
Maintain factual accuracy even during casual conversations.
"""

            start = time.perf_counter()

            with console.status(
                "[magenta]AURA is thinking...[/]",
                spinner="dots"
            ):
                reply = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    temperature=0.5,
                    reasoning_effort="medium",
                    tools=[
                        {"type": "code_interpreter"},
                        {"type": "browser_search"}
                    ],
                    tool_choice="auto",
                    messages=[
                        {"role": "system", "content": prompt}
                    ] + history + [
                        {"role": "user", "content": msg}
                    ]
                )

            response = reply.choices[0].message
            answer = response.content

            if not answer:
                console.print("[yellow]No response. Try again.[/]")
                continue

            history.append({"role": "user", "content": msg})
            history.append({"role": "assistant", "content": answer})

            seconds = time.perf_counter() - start

            console.print("\n[bold bright_magenta]✦ AURA[/]")
            console.print(Markdown(answer))

            if getattr(response, "executed_tools", None):
                console.print(
                    f"⚡ Tool assisted · {seconds:.2f}s",
                    style="dim"
                )
            else:
                console.print(
                    f"Response time · {seconds:.2f}s",
                    style="dim"
                )

            console.rule(style="dim")

        except Exception as e:
            console.print("[red]Unable to get a response.[/]")
            console.print(str(e), style="dim", markup=False)
