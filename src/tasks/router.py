from fastapi import APIRouter,Depends,status
from src.tasks import controller
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from src.utils.helpers import is_authenticated
from src.users.models import UserModel
from typing import List


task_routes=APIRouter(prefix='/api/v1')


@task_routes.post('/create-task',status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.create_task(body,db,user)


@task_routes.get('/all-tasks',response_model=List[TaskResponseSchema],status_code=status.HTTP_200_OK)
def get_all_tasks(db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.get_tasks(db,user)


@task_routes.get('/task/{task_id}',status_code=status.HTTP_200_OK)

def get_one_task(task_id:int,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.get_one_task(task_id,db)


@task_routes.put('/update-task/{task_id}',status_code=status.HTTP_200_OK)
def update_task(body: TaskSchema, task_id: int, db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.update_task(task_id, body, db,user)


@task_routes.delete('/delete-task/{task_id}',status_code=status.HTTP_200_OK)
def delete_task(task_id:int,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.delete_task(task_id,db,user)