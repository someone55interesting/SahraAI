from fastapi import APIRouter, Depends, Request
from arq.jobs import Job, JobResult, JobStatus
from src.api.deps import get_current_user
from src.models.user import User
from loguru import logger

router = APIRouter(prefix="/tasks", tags=["Background Tasks"])

@router.post("/submit")
async def submit_background_task(
    task_name: str,
    request: Request,
    current_user: User = Depends(get_current_user)
):
    """Отправляет тяжелую задачу в фоновый воркер и сразу возвращает ID задачи."""
    arq_pool = request.app.state.arq_pool
    
    # Отправляем задачу в очередь Redis
    job = await arq_pool.enqueue_job(
        "process_heavy_ai_task",
        task_name,
        current_user.id
    )
    
    logger.info(f"Юзер {current_user.email} поставил задачу {job.job_id} в очередь.")
    
    return {
        "message": "Задача принята в обработку.",
        "task_id": job.job_id,
        "status": "queued"
    }


@router.get("/status/{task_id}")
async def get_task_status(
    task_id: str,
    request: Request,
    current_user: User = Depends(get_current_user)
):
    """Проверяет статус исполнения фоновой задачи по ее ID."""
    arq_pool = request.app.state.arq_pool
    
    # Инициализируем объект задачи по её ID
    job = Job(task_id, redis=arq_pool)
    
    job_info = await job.info()
    if (
        job_info is None
        or job_info.function != "process_heavy_ai_task"
        or len(job_info.args) != 2
        or job_info.args[1] != current_user.id
    ):
        return {"task_id": task_id, "status": "not_found", "result": None}

    if isinstance(job_info, JobResult):
        return {
            "task_id": task_id,
            "status": "completed" if job_info.success else "failed",
            "result": job_info.result if job_info.success else None,
        }

    status = await job.status()
    # The job can complete between reading its metadata and checking queue status.
    if status == JobStatus.complete:
        result = await job.result_info()
        if result is not None:
            return {
                "task_id": task_id,
                "status": "completed" if result.success else "failed",
                "result": result.result if result.success else None,
            }
        status = JobStatus.not_found
    return {"task_id": task_id, "status": status.value, "result": None}
