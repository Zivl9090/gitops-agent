from langchain.tools import Tool
from gitops_api import GitOpsAPI
from gitops_api import CreateEnvironmentArgs

api = GitOpsAPI()

def create_environment(data):
    env_args = CreateEnvironmentArgs(
        name=data.name,
        kind=data.kind,
        labelPairs=data.labelPairs if hasattr(data, 'labelPairs') else None,
        clusters=data.clusters if hasattr(data, 'clusters') else None
    )
    return api.create_environment(env_args)

def list_applications():
    return api.list_applications()

def list_products():
    return api.list_products()

def list_environments():
    return api.list_environments()


# create_environment = Tool(
#     name="create_environment",
#     func=create_environment,
#     description="Creates an environment in the GitOps Cloud.",
# )

# list_applications = Tool(
#     name="list_applications",
#     func=list_applications,
#     description="Lists all applications in the GitOps Cloud.",
# )

# list_products = Tool(
#     name="list_products",
#     func=list_products,
#     description="Lists all products in the GitOps Cloud.",
# )   

# list_environments = Tool(
#     name="list_environments",
#     func=list_environments,
#     description="Lists all environments in the GitOps Cloud.",
# )

# tools = [create_environment, list_applications, list_products, list_environments]