from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

class File(BaseModel):
    path: str = Field(description="Path to the file to be created or modified")
    purpose: str= Field(
        description="The purpose of the file, e.g. 'main application logic', 'data processing module', etc.")

class Plan(BaseModel):
    name: str = Field(description="the name of the app to be built")
    description: str = Field(description="the description of the app to be built, e.g. 'A web application for simple calculater")
    techStack: str = Field(description="the techStack of the app to be built, e.g. 'python', 'javascript', 'react', 'flask', etc")
    features: list[str] = Field(
        description="A list of features that the app should have, e.g. 'user authentication', 'data visualization', etc")
    files: list[File] = Field(description = "A list of files to be created, each with a 'path' and 'purpose'")

class ImplementationTask(BaseModel):
    filepath: str = Field(description="Path to the file to be created or modified")
    task_description: str = Field(description="A detailed description of the task to be created/modified")

class TaskPlan(BaseModel):
    implementation_steps: list[ImplementationTask] = Field(description="A list of implementations steps to be taken care of")
    model_config = ConfigDict(extra="allow")

class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The plan for the task to be implemented")
    current_step_idx: int = Field(0, description="The index of the current step in the implementation steps")
    current_file_content: Optional[str] = Field(None, description="The content of the file currently being edited or created")