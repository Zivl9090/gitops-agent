from baml_client.sync_client import b
from baml_client.types import ListApplications, ListProducts, ListEnvironments, CreateEnvironment
from tools import create_environment, list_applications, list_products, list_environments

def thread_to_prompt(thread) -> str:
    return "\n".join([msg["content"] for msg in thread["messages"]])

def handle_next_step(thread):
    while True:
        next_step = b.DetermineNextStep(thread_to_prompt(thread))
        
        if next_step.intent == 'list_applications':
            applications = list_applications()
            thread["messages"].append({"role": "assistant", "content": str(applications)})
        elif next_step.intent == 'list_products':
            products = list_products()
            thread["messages"].append({"role": "assistant", "content": str(products)})
        elif next_step.intent == 'list_environments':
            environments = list_environments()
            thread["messages"].append({"role": "assistant", "content": str(environments)})
        elif next_step.intent == 'create_environment':
            environment = create_environment(next_step)
            thread["messages"].append({"role": "assistant", "content": str(environment)})
        elif next_step.intent == 'request_human_input':
            answer = input(next_step.question)
            thread["messages"].append({"role": "user", "content": answer})
        elif next_step.intent == 'request_approval':
            answer = input(next_step.question)
            thread["messages"].append({"role": "user", "content": answer})
        elif next_step.intent == 'ask_for_more_information':
            answer = input(next_step.question)
            thread["messages"].append({"role": "user", "content": answer})
        elif next_step.intent == 'done':
            break
        else:
            print("Unexpected intent: ", next_step.intent, "Done for now.")
            break

handle_next_step({"id": "123", "messages": [{"role": "user", "content": "Hi, I want to create a new environments for my products, please help me to create it."}]})