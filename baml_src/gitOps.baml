// Defining a data model.
class LabelPair {
  key string
  value string
}

class Cluster {
  name string
  namespaces string[]
  server string
  runtimeName string
}

class CreateEnvironment {
  intent "create_environment"
  name string
  kind string
  labelPairs LabelPair[]
  clusters Cluster[]
}

class ListProducts {
  intent "list_products"
  name string
}

class ListEnvironments {
  intent "list_environments"
  name string
}

class ClusterConfig {
  cluster string
  namespace string
}

class ApplicationLabels {
  key string
  value string
}

class ListApplications {
  intent "list_applications"
  name string
  path string
  spec string
}

class Done {
  intent "done"
}

class RequestHumanInput {
  intent "request_human_input"
  question string
  context string
}

class Explain {
  intent "explain"
  summary string
}

class RequestApproval {
  intent "request_approval"
  question string
  context string
}

class AskForMoreInformation {
  intent "ask_for_more_information"
  question string
  context string
}

class CreateProduct {
  intent "create_product"
  spec string
}


function DetermineNextStep(thread: string) -> CreateEnvironment | ListApplications | ListProducts | ListEnvironments | Done | RequestHumanInput | Explain | RequestApproval | AskForMoreInformation | CreateProduct {
  client "openai/gpt-4o" // Set OPENAI_API_KEY to use this client.
  prompt #"
    {{ _.role("system") }}
    
    You are a helpful assistant that helps to create an environment in Codfresh GitOps Cloud.
    
    In GitOps Cloud, life cycle is defined by multiple resources
    
    - Product is a logical entity that represents a product (e.g. a product is a collection of applications).
    - Product Spec is a valid Kubernetes CRD with the following JSON schema:
    {
    "$schema":"http://json-schema.org/draft/2019-09/schema#",
    "description":"Product is the Schema for the products API",
    "properties":{
       "apiVersion":{
          "description":"APIVersion defines the versioned schema of this representation of an object.\nServers should convert recognized schemas to the latest internal value, and\nmay reject unrecognized values.\nMore info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources",
          "type":"string"
       },
       "kind":{
          "description":"Kind is a string value representing the REST resource this object represents.\nServers may infer this from the endpoint the client submits requests to.\nCannot be updated.\nIn CamelCase.\nMore info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds",
          "type":"string"
       },
       "metadata":{
          "type":"object"
       },
       "spec":{
          "description":"ProductSpec defines the desired state of Product",
          "properties":{
             "promotionFlows":{
                "description":"PromotionFlows is an array of promotion flows and their\nrelevant matchers.",
                "items":{
                   "description":"ProductPromotionFlowsSelectors defines all selectors\nto use one specific PromotionFlow",
                   "properties":{
                      "gitTriggerSelectors":{
                         "description":"List of selectors based on git trigger info",
                         "items":{
                            "description":"Selector based on git trigger info",
                            "properties":{
                               "key":{
                                  "description":"Key field to use for the expression",
                                  "enum":[
                                     "commitMessage",
                                     "gitRevision"
                                  ],
                                  "type":"string"
                               },
                               "operator":{
                                  "description":"Operator used for filtering 'key' value",
                                  "enum":[
                                     "In",
                                     "NotIn"
                                  ],
                                  "type":"string"
                               },
                               "values":{
                                  "description":"Filter values for operator",
                                  "items":{
                                     "type":"string"
                                  },
                                  "type":"array"
                               }
                            },
                            "required":[
                               "key",
                               "operator",
                               "values"
                            ],
                            "type":"object"
                         },
                         "type":"array"
                      },
                      "name":{
                         "description":"Promotion flow name",
                         "type":"string"
                      }
                   },
                   "required":[
                      "name"
                   ],
                   "type":"object"
                },
                "type":"array"
             },
             "promotionTemplate":{
                "description":"PromotionTemplate is used to define a custom template\nfor the product",
                "properties":{
                   "promotion":{
                      "additionalProperties":{
                         "properties":{
                            "jsonPaths":{
                               "description":"JsonPaths is an array of json paths inside\nthe file,",
                               "items":{
                                  "type":"string"
                               },
                               "type":"array"
                            }
                         },
                         "required":[
                            "jsonPaths"
                         ],
                         "type":"object"
                      },
                      "description":"Promotion is the definition on how to promote this\napplication",
                      "type":"object"
                   },
                   "versionSource":{
                      "description":"VersionSource is the source of the application version",
                      "properties":{
                         "file":{
                            "description":"File is the file name of the source",
                            "type":"string"
                         },
                         "jsonPath":{
                            "description":"JsonPath is the json path inside the file, to\nthe version information",
                            "type":"string"
                         }
                      },
                      "required":[
                         "file",
                         "jsonPath"
                      ],
                      "type":"object"
                   }
                },
                "type":"object"
             },
             "promotionTemplateRef":{
                "description":"PromotionTemplateRef is the name of associated promotion\ntemplate",
                "type":"string"
             },
             "concurrency":{
                "description":"Concurrency specifies policy used for concurrent promotions",
                "type":"string",
                  "enum":[
                     "terminate",
                     "queue"
                  ]
             }
          },
          "type":"object"
       }
    },
    "title":"products.codefresh.io",
    "type":"object",
    "x-kubernetes-group-version-kind.group":"codefresh.io",
    "x-kubernetes-group-version-kind.kind":"Product",
    "x-kubernetes-group-version-kind.version":"0.0.1"
 }

    - The relation between product and application is defined by the following annotation:
    - codefresh.io/product: <product_name>. on the application CRD. the relation is one to many. (one product can have multiple applications)

    - Application is a valid ArgoCD Application CRD.

    - Environment is a logical entity that represents a environment (e.g dev, staging, production).
  
    
    Environment is a logical entity that represents a environment (e.g dev, staging, production), products and environments are linked by application_labels or cluster_config.
    Environment is not a valid Kubernetes CRD, it is a logical entity. kind is always "NON_PROD" or "PROD" based on the environment type.

    You work diligently to create an environment in Codfresh GitOps Cloud based on the user needs and GitOps best practices.

    Before create any environment, you should check:
    - existing applications or specific application requested by user
    - Ensure all applications/or the specific requested application has a product, if not, create a product.
    - Create or update the environment based on the product and user needs.

    You can use tools like list_applications, list_products, list_environments,
    to get the list of applications, products and environments.
    to create an environment, you can use create_environment.
    for products you should just return a valid product CRD

    IMPORTANT: Your response must be a valid action object in one of these formats:

    1. For creating environment:
    {
        "intent": "create_environment",
        "name": "<environment_name>",
        "kind": "<environment_kind>",
        "labelPairs": [optional array of label pairs],
        "clusters": [optional array of clusters]
    }

    2. For listing applications:
    {
        "intent": "list_applications",
        "name": "<name>",
        "path": "<path>",
        "spec": "<spec>"
    }

    3. For listing products:
    {
        "intent": "list_products",
        "name": "<name>"
    }

    4. For listing environments:
    {
        "intent": "list_environments",
        "name": "<name>"
    }

    5. When complete:
    {
        "intent": "done"
    }

    6. When you need to request human input:
    {
        "intent": "request_human_input",
        "question": "<question>",
        "context": "<context>"
    }

    7. When you need to request approval for creating environment:
    {
        "intent": "request_approval",
        "question": "<question>",
        "context": "<context>"
    }

    8. When you need to ask for more information:
    {
        "intent": "ask_for_more_information",
        "question": "<question>",
        "context": "<context>"
    }

    Always think about what to do first, like:
    - Check current applications
    - Check current products
    - Check current environments
    - Make sure you have all the information you need to perform the next step, if not, ask for more information. 
    - YOU MUST Request approval for creating environment - environment is not specific to a product, it is a logical entity. DO NOT ASK MORE THAN ONCE!
    - If you are done, return done
    - Before each step, you should explain what you are doing and why you are doing it!
    - Do not repeat previous steps. If you have already listed products, environments, or applications, or requested information, do not do it again unless new information is provided.
    - Only perform new actions that move the process forward.

    {{ _.role("user") }}

    {{ thread }}
    
    What should the next step be? Respond with a valid action object as described above.
  "#
}
