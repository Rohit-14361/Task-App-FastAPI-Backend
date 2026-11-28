from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException
from src.users.models import UserModel

def create_task(body:TaskSchema,db:Session,user:UserModel):
    # print("Task",body.model_dump())
    data=body.model_dump()
    print("Received Data:", data)
    print("Available Keys:", data.keys())
       
    new_task=TaskModel(
        title=data['title'],
        description=data['description'],
        is_Completed=data['is_Completed'],
        user_id=user.id
    )
    
    db.add(new_task)
    db.commit() #when u write commmit the whole data stores in database.
    db.refresh(new_task)
    
    return{
        "status":"Task created successfully.",
        "data":new_task
    }
    

def get_tasks(db:Session,user:UserModel):
    tasks=db.query(TaskModel).filter(TaskModel.user_id==user.id).all()
    return tasks
    
    
def get_one_task(task_id:int,db:Session):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="Task id is incorrect.")
    
    return{
        "status":"Task fetched successfully.",
        "data":one_task
    }

def update_task(task_id:int,body:TaskSchema,db:Session,user:UserModel):
    one_task:TaskModel=db.query(TaskModel).get(task_id)
    
    if not one_task:
        raise HTTPException(status_code=404,detail="Task id is incorrect.")
    
    if one_task.user_id != user.id:
        raise HTTPException(status_code=400,detail="You are not authorized to update this task")
    # one_task.title=body.title
    # one_task.description=body.description
    # one_task.is_Completed=body.is_Completed
    
    body=body.model_dump()
    
    for field, value in body.items():
        setattr(one_task,field,value)
        
            
    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    
    return{
        "status":"Task updated successfully.",
        "data":one_task
    }
    
    

def delete_task(task_id:int,db:Session,user:UserModel):
    one_task=db.query(TaskModel).get(task_id)
    
    if not one_task:
        raise HTTPException(status_code=400,detail="Task  id is incorrect.")
    
    if one_task.user_id != user.id:
        raise HTTPException(status_code=400,detail="You are not authorized to delete the task.")
    db.delete(one_task)
    db.commit()
    
    return {
        "status":"Task Deleted Successfully."
        
    }