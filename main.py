import argparse
import asyncio


DEFAULT_TASK = "Can you give me the graph of survived and died in dataset Titanic-Dataset.csv?"


def parse_task(argv=None):
    parser = argparse.ArgumentParser(description="Analyze a CSV in the Docker working directory.")
    parser.add_argument("--task", default=DEFAULT_TASK, help="Question including the CSV filename")
    task = parser.parse_args(argv).task.strip()
    if not task:
        parser.error("--task cannot be blank")
    return task


async def main(task=DEFAULT_TASK):
    from teams.analyzer_gpt import getDataAnalyzerTeam
    from models.openai_model_client import get_model_client
    from config.docker_util import getDockerCommandLineCodeExecutor,start_docker_container,stop_docker_container

    openai_model_client = get_model_client()
    docker=getDockerCommandLineCodeExecutor()
    team=getDataAnalyzerTeam(docker,openai_model_client)
    try:
        await start_docker_container(docker)
        async for message in team.run_stream(task=task):
            print(message)
        
    except Exception as e:
        print("Error during Docker container operation:", e)
    finally:
        await stop_docker_container(docker)

if (__name__ == "__main__"):
    asyncio.run(main(parse_task()))