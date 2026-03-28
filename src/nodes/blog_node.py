from src.states.blogstate import BlogState
from src.states.blogstate import Blog

class BlogNode:
    """ 
    A class to represent he blog node
    """

    def __init__(self,llm):
        self.llm=llm

    
    def title_creation(self,state:BlogState):
        """
        create the title for the blog
        """

        if "topic" in state and state["topic"]:
            prompt="""
                   You are an expert blog content writer. Use Markdown formatting. Generate
                   a blog title for the {topic}. This title should be creative and SEO friendly

                   """
            
            sytem_message=prompt.format(topic=state["topic"])
            print(sytem_message)
            response=self.llm.invoke(sytem_message)
            print(response)
            return {"blog":{"title":response.content}}
        
    def content_generation(self,state:BlogState):
        if "topic" in state and state["topic"]:
            system_prompt = """You are expert blog writer. Use Markdown formatting.
            Generate a detailed blog content with detailed breakdown for the {topic}"""
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog": {"title": state['blog']['title'], "content": response.content}}
        
    def translation(self, state: BlogState):
        """Translate the blog content to the specified language"""

        if (
            "blog" in state
            and "content" in state["blog"]
            and "current_language" in state
        ):
            translation_prompt = """
You are an expert translator. Translate the following blog content to {current_language}.

- Maintain the original tone, style, and format.
- Adapt cultural references and idioms appropriately.

ORIGINAL CONTENT:
{blog_content}
"""
            system_message = translation_prompt.format(
                current_language=state["current_language"],
                blog_content=state["blog"]["content"]
            )

            response = self.llm.with_structured_output(Blog).invoke(system_message)

    def route(self, state: BlogState):
        """Route to the appropriate translation node based on the current language"""
        return {"current_languqage": state["current_language"]}
    
    def route_decision(self, state: BlogState):
        """Determine the route based on the current language"""
        language = state.get("current_language", "").lower()
        if language == "english":
            return "english_translation"
        elif language == "hindi":
            return "hindi_translation"
        else:
            return language