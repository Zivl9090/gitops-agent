from gql import gql, Client
from gql.transport.requests import RequestsHTTPTransport
from dotenv import load_dotenv
from typing import TypedDict, List, Optional, Dict, Union
import os

# Type definitions
class LabelPair(TypedDict):
    key: str
    value: str

class Cluster(TypedDict):
    name: str
    namespaces: List[str]
    server: str
    runtimeName: str

class CreateEnvironmentArgs(TypedDict):
    name: str
    kind: str
    labelPairs: List[LabelPair]
    clusters: List[Cluster]

class ApplicationMetadata(TypedDict):
    name: str
    kind: str
    version: str
    namespace: str
    runtime: str
    cluster: str

class ApplicationStatus(TypedDict):
    syncStatus: str

class ApplicationDestination(TypedDict):
    name: str
    server: str
    namespace: str

class Application(TypedDict):
    metadata: ApplicationMetadata
    isGitSource: bool
    status: ApplicationStatus
    destination: ApplicationDestination

class ApplicationSetMetadata(TypedDict):
    name: str
    group: str
    kind: str
    version: str
    namespace: str
    favorite: bool
    uid: str
    runtime: str

class ApplicationSet(TypedDict):
    metadata: ApplicationSetMetadata
    syncStatus: str

class ProductComponent(TypedDict):
    id: str
    name: str
    favorite: bool
    type: str

class PageInfo(TypedDict):
    startCursor: str
    endCursor: str
    hasNextPage: bool
    hasPrevPage: bool

load_dotenv()

class GitOpsAPI:
    def __init__(self):
        self.transport = RequestsHTTPTransport(
            url="https://g.codefresh.io/2.0/api/graphql",
            headers={'Authorization': f'Bearer {os.getenv("CODEFRESH_API_KEY")}'}
        )
        self.client = Client(
            transport=self.transport,
            fetch_schema_from_transport=False  # Disable schema fetching
        )

    def list_applications(
        self,
        filters: Optional[Dict[str, str]] = None,
        sort: Optional[Dict[str, str]] = None
    ) -> List[Union[Application, ApplicationSet]]:
        query = gql("""
            fragment ApplicationListItemForErrorsFragment on Application {
                metadata {
                    name
                    kind
                    version
                    namespace
                    runtime
                    cluster
                }
                isGitSource
                status {
                    syncStatus
                }
                destination {
                    name
                    server
                    namespace
                }
            }

            fragment ApplicationSetListItemForErrorsFragment on ApplicationSet {
                metadata {
                    name
                    group
                    kind
                    version
                    namespace
                    favorite
                    uid
                    runtime
                }
                syncStatus
            }

            query applicationsTreeWithErrors($filters: ApplicationTreeFilterArgs, $sort: ApplicationTreeSortArg) {
                applicationsTree(filters: $filters, sort: $sort) {
                    ... on Application {
                        ...ApplicationListItemForErrorsFragment
                    }
                    ... on ApplicationSet {
                        ...ApplicationSetListItemForErrorsFragment
                    }
                }
            }
        """)
        return self.client.execute(query, variable_values={'filters': filters, 'sort': sort})

    def list_environments(self, filters=None):
        query = gql("""
            query ($filters: EnvironmentFilterArgs) {
                environments(filters: $filters) {
                    id
                    name
                    kind
                    clusters {
                        runtimeName
                        name
                        server
                        namespaces
                    }
                }
            }
        """)
        return self.client.execute(query, variable_values={'filters': filters})
    
    def create_environment(self, environment: CreateEnvironmentArgs) -> Dict[str, str]:
        query = gql("""
            fragment EnvironmentFragment on Environment {
                id
                name
                kind
                position
                clusters {
                    name
                    namespaces
                    server
                    runtimeName
                }
                labelPairs
            }

            mutation CreateEnvironment($environment: CreateEnvironmentArgs!) {
                createEnvironment(environment: $environment) {
                    ...EnvironmentFragment
                }
            }
        """)
        return self.client.execute(query, variable_values={'environment': environment})
    
    def list_products(
        self,
        filters: Optional[Dict[str, str]] = None,
        sort: Optional[Dict[str, str]] = None,
        pagination: Optional[Dict[str, Union[int, str]]] = None
    ) -> Dict[str, Dict[str, List[ProductComponent]]]:
        query = gql("""
            query ProductComponentsPage($filters: ProductComponentFilterArgs, $sort: ProductComponentSortArg, $pagination: SlicePaginationArgs) {
                productComponentsPage(filters: $filters, sort: $sort, pagination: $pagination) {
                    edges {
                        node {
                            id
                            name
                            favorite
                            type
                        }
                        cursor
                    }
                    pageInfo {
                        startCursor
                        endCursor
                        hasNextPage
                        hasPrevPage
                    }
                }
            }
        """)
        return self.client.execute(query, variable_values={
            'filters': filters,
            'sort': sort,
            'pagination': pagination
        })

    def example_list_products(self):
        try:
            # Example: List first page of products
            products = self.list_products(pagination={"first": 10})
            print("First page of products:", products)

            # If there are more pages, get the next page
            if products['productComponentsPage']['pageInfo']['hasNextPage']:
                next_page = self.list_products(
                    pagination={
                        "first": 10,
                        "after": products['productComponentsPage']['pageInfo']['endCursor']
                    }
                )
                print("Next page of products:", next_page)
        except Exception as e:
            print(f"Error occurred: {str(e)}")
            raise

    def example_create_environment(self):
        try:
            # Example: Create a new environment
            new_env = {
                'name': 'staging1',
                'kind': 'NON_PROD',
                'labelPairs': [],  # Required field, can be empty array
                'clusters': [{
                    'name': 'in-cluster',
                    'namespaces': ['default'],
                    'runtimeName': 'codefresh',
                    'server': 'https://kubernetes.default.svc'
                }]
            }
            result = self.create_environment(environment=new_env)
            print("Created environment:", result)
        except Exception as e:
            print(f"Error occurred: {str(e)}")
            raise

    def example_list_applications(self):
        try:
            # Example: List all applications
            apps = self.list_applications()
            print("Applications:", apps)

            # Example with filters
            filtered_apps = self.list_applications(
                filters={"runtime": "codefresh"},
                sort={"field": "name", "order": "asc"}
            )
            print("Filtered applications:", filtered_apps)
        except Exception as e:
            print(f"Error occurred: {str(e)}")
            raise

if __name__ == "__main__":
    try:
        api = GitOpsAPI()
        api.example_list_applications()
    except Exception as e:
        print(f"Failed to execute: {str(e)}")