# // Defining a data model.
# class LabelPair {
#   key string
#   value string
# }

# class Cluster {
#   name string
#   namespaces string[]
#   server string
#   runtimeName string
# }

# class CreateEnvironment {
#   intent "create_environment"
#   name string
#   kind string
#   labelPairs LabelPair[]
#   clusters Cluster[]
# }

# class ListProducts {
#   intent "list_products"
#   name string
# }

# class ListEnvironments {
#   intent "list_environments"
#   name string
# }

# class ClusterConfig {
#   cluster string
#   namespace string
# }

# class ApplicationLabels {
#   key string
#   value string
# }

# class ListApplications {
#   intent "list_applications"
#   name string
#   path string
#   spec string
# }

# class Done {
#   intent "done"
# }

# class RequestHumanInput {
#   intent "request_human_input"
#   question string
#   context string
# }

# class Summarize {
#   intent "summarize"
#   summary string
# }

# class RequestApproval {
#   intent "request_approval"
#   question string
#   context string
# }

# class AskForMoreInformation {
#   intent "ask_for_more_information"
#   question string
#   context string
# }


# function DetermineNextStep(thread: string) -> CreateEnvironment | ListApplications | ListProducts | ListEnvironments | Done | RequestHumanInput | Summarize | RequestApproval | AskForMoreInformation {
#   client "openai/gpt-4o" // Set OPENAI_API_KEY to use this client.
#   prompt #"
#     {{ _.role("system") }}
    
#     You are a helpful assistant that helps to create a full release lifecycle in Codfresh GitOps Cloud.
    
#     In GitOps Cloud, life cycle is defined by multiple resources
#     The basic resource is ArgoCD Application.
#     Product is an entity that applications belong to, the link between product and application is defined by the following annotation:
#     - codefresh.io/product: <product_name>. Product is a valid Kubernetes CRD.
    
#     Environment is a logical entity that represents a environment (e.g dev, staging, production), products and environments are linked by application_labels or cluster_config.
#     Environment is not a valid Kubernetes CRD, it is a logical entity.

#     You work diligently to create safe and successful release lifecycle in Codfresh GitOps Cloud.

#     Before you generate any manifest or create any environment, you should check:
#     - existing applications or specific application requested by user
#     - Ensure all applications/or the specific requested application has a product, if not, create a product.
#     - List all environments
#     - Ensure the requested environment exists, if not, create an environment.

#     You can use tools like list_applications, list_products, list_environments,
#     to get the list of applications, products and environments.
#     to create an environment, you can use create_environment.
#     for products you should just return a valid product CRD

#     IMPORTANT: Your response must be a valid action object in one of these formats:

#     1. For creating environment:
#     {
#         "intent": "create_environment",
#         "name": "<environment_name>",
#         "kind": "<environment_kind>",
#         "labelPairs": [optional array of label pairs],
#         "clusters": [optional array of clusters]
#     }

#     2. For listing applications:
#     {
#         "intent": "list_applications",
#         "name": "<name>",
#         "path": "<path>",
#         "spec": "<spec>"
#     }

#     3. For listing products:
#     {
#         "intent": "list_products",
#         "name": "<name>"
#     }

#     4. For listing environments:
#     {
#         "intent": "list_environments",
#         "name": "<name>"
#     }

#     5. When complete:
#     {
#         "intent": "done"
#     }

#     6. When you need to request human input:
#     {
#         "intent": "request_human_input",
#         "question": "<question>",
#         "context": "<context>"
#     }

#     7. When you need to summarize the steps you have taken so far:
#     {
#         "intent": "summarize",
#         "summary": "<summary>"
#     }

#     8. When you need to request approval for creating environment:
#     {
#         "intent": "request_approval",
#         "question": "<question>",
#         "context": "<context>"
#     }

#     9. When you need to ask for more information:
#     {
#         "intent": "ask_for_more_information",
#         "question": "<question>",
#         "context": "<context>"
#     }
    
#     Always think about what to do first, like:
#     - Check current applications
#     - Check current products
#     - Check current environments
#     - Make sure you have all the information you need to perform the next step, if not, ask for more information. 
#     - Suggest product manifest if needed or modify existing product manifest
#     - Request approval if needed for creating environment
#     - If you are done, return done

#     {{ _.role("user") }}

#     {{ thread }}
    
#     What should the next step be? Respond with a valid action object as described above.
#   "#
# }



# // // Test the function with a sample resume. Open the VSCode playground to run this.
# // test vaibhav_resume {
# //   functions []
# //   args {
# //     resume #"
# //       Vaibhav Gupta
# //       vbv@boundaryml.com

# //       Experience:
# //       - Founder at BoundaryML
# //       - CV Engineer at Google
# //       - CV Engineer at Microsoft

# //       Skills:
# //       - Rust
# //       - C++
# //     "#
# //   }
# // }
