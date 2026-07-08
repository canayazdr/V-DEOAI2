"""
DISTRIBUTED AI WORKER POOL
===========================
Manages multiple AI video generation providers in parallel.
Like having 20 professional video editors working simultaneously.
"""

from typing import Dict, List, Optional, Any, Callable
from pydantic import BaseModel
from enum import Enum
import asyncio
import logging
from datetime import datetime
import random

logger = logging.getLogger(__name__)


class AIProvider(str, Enum):
    SORA_2 = "sora-2"
    RUNWAY_GEN3 = "runway-gen3"
    RUNWAY_GEN3_TURBO = "runway-gen3-turbo"
    PIKA_15 = "pika-1.5"
    HAIPER = "haiper"
    KLING = "kling"
    LUMA = "luma"


class WorkerStatus(str, Enum):
    IDLE = "idle"
    GENERATING = "generating"
    DOWNLOADING = "downloading"
    VALIDATING = "validating"
    COMPLETE = "complete"
    ERROR = "error"
    RETRYING = "retrying"


class Worker(BaseModel):
    """Individual AI worker"""
    id: int
    provider: AIProvider
    status: WorkerStatus = WorkerStatus.IDLE
    current_scene: Optional[int] = None
    current_version: Optional[int] = None
    progress: float = 0.0
    started_at: Optional[datetime] = None
    estimated_completion: Optional[datetime] = None
    error_count: int = 0
    success_count: int = 0


class GenerationTask(BaseModel):
    """Video generation task"""
    scene_id: str
    scene_number: int
    version: int
    prompt: str
    duration: int
    size: str
    provider: AIProvider
    priority: int = 5  # 1-10, 10 = highest
    max_retries: int = 2
    retry_count: int = 0
    
    # Result
    video_path: Optional[str] = None
    video_url: Optional[str] = None
    success: bool = False
    error: Optional[str] = None


class AIWorkerPool:
    """
    Distributed AI Worker Pool Manager
    Handles load balancing, fallback, and parallel execution
    """
    
    def __init__(
        self,
        num_workers: int = 5,
        preferred_providers: Optional[List[AIProvider]] = None
    ):
        self.workers: Dict[int, Worker] = {}
        self.task_queue: List[GenerationTask] = []
        self.active_tasks: Dict[int, GenerationTask] = {}
        self.completed_tasks: List[GenerationTask] = []
        
        # Provider configuration
        self.provider_speeds = {
            AIProvider.RUNWAY_GEN3_TURBO: 30,  # seconds
            AIProvider.HAIPER: 45,
            AIProvider.PIKA_15: 60,
            AIProvider.RUNWAY_GEN3: 90,
            AIProvider.KLING: 90,
            AIProvider.LUMA: 100,
            AIProvider.SORA_2: 180,  # Sora 2 is slow but high quality
        }
        
        self.provider_quality = {
            AIProvider.SORA_2: 100,
            AIProvider.RUNWAY_GEN3: 95,
            AIProvider.KLING: 92,
            AIProvider.LUMA: 90,
            AIProvider.PIKA_15: 88,
            AIProvider.RUNWAY_GEN3_TURBO: 85,
            AIProvider.HAIPER: 82,
        }
        
        # Initialize workers
        if preferred_providers:
            providers = preferred_providers
        else:
            # Default: Mix of speed and quality
            providers = [
                AIProvider.RUNWAY_GEN3_TURBO,
                AIProvider.HAIPER,
                AIProvider.PIKA_15,
                AIProvider.RUNWAY_GEN3,
                AIProvider.SORA_2,
            ]
        
        for i in range(num_workers):
            provider = providers[i % len(providers)]
            self.workers[i] = Worker(
                id=i,
                provider=provider
            )
    
    def add_task(self, task: GenerationTask) -> None:
        """Add a new generation task to the queue"""
        self.task_queue.append(task)
        # Sort by priority (highest first)
        self.task_queue.sort(key=lambda t: t.priority, reverse=True)
    
    def get_available_worker(self) -> Optional[Worker]:
        """Get next available idle worker"""
        idle_workers = [w for w in self.workers.values() if w.status == WorkerStatus.IDLE]
        return idle_workers[0] if idle_workers else None
    
    async def process_tasks(
        self,
        generation_func: Callable,
        on_progress: Optional[Callable] = None
    ) -> List[GenerationTask]:
        """
        Process all tasks in the queue using available workers
        
        Args:
            generation_func: Async function to generate video
            on_progress: Callback for progress updates
        
        Returns:
            List of completed tasks
        """
        logger.info(f"[WorkerPool] Processing {len(self.task_queue)} tasks with {len(self.workers)} workers")
        
        # Process tasks until queue is empty
        while self.task_queue or self.active_tasks:
            # Assign tasks to idle workers
            while self.task_queue:
                worker = self.get_available_worker()
                if not worker:
                    break
                
                task = self.task_queue.pop(0)
                await self._assign_task_to_worker(worker, task, generation_func, on_progress)
            
            # Wait a bit before checking again
            await asyncio.sleep(1)
        
        logger.info(f"[WorkerPool] All tasks completed. Success: {sum(1 for t in self.completed_tasks if t.success)}/{len(self.completed_tasks)}")
        
        return self.completed_tasks
    
    async def _assign_task_to_worker(
        self,
        worker: Worker,
        task: GenerationTask,
        generation_func: Callable,
        on_progress: Optional[Callable]
    ) -> None:
        """Assign a task to a worker and start generation"""
        worker.status = WorkerStatus.GENERATING
        worker.current_scene = task.scene_number
        worker.current_version = task.version
        worker.progress = 0.0
        worker.started_at = datetime.now()
        
        self.active_tasks[worker.id] = task
        
        logger.info(f"[Worker {worker.id}] Starting Scene {task.scene_number} v{task.version} using {task.provider}")
        
        # Start generation in background
        asyncio.create_task(
            self._execute_task(worker, task, generation_func, on_progress)
        )
    
    async def _execute_task(
        self,
        worker: Worker,
        task: GenerationTask,
        generation_func: Callable,
        on_progress: Optional[Callable]
    ) -> None:
        """Execute the generation task"""
        try:
            # Simulate progress updates
            for progress in [10, 30, 50, 70, 90]:
                worker.progress = progress
                if on_progress:
                    await on_progress(worker, task)
                await asyncio.sleep(1)
            
            # Call the actual generation function
            result = await generation_func(
                prompt=task.prompt,
                duration=task.duration,
                size=task.size,
                provider=task.provider
            )
            
            # Process result
            if result and result.get('success'):
                task.success = True
                task.video_path = result.get('video_path')
                task.video_url = result.get('video_url')
                worker.success_count += 1
                worker.status = WorkerStatus.COMPLETE
                worker.progress = 100.0
                
                logger.info(f"[Worker {worker.id}] ✅ Scene {task.scene_number} v{task.version} completed successfully")
            else:
                raise Exception(result.get('error', 'Unknown error'))
        
        except Exception as e:
            error_msg = str(e)
            logger.error(f"[Worker {worker.id}] ❌ Scene {task.scene_number} v{task.version} failed: {error_msg}")
            
            task.error = error_msg
            task.retry_count += 1
            worker.error_count += 1
            
            # Retry logic
            if task.retry_count < task.max_retries:
                logger.info(f"[Worker {worker.id}] 🔄 Retrying Scene {task.scene_number} v{task.version} (attempt {task.retry_count + 1}/{task.max_retries})")
                worker.status = WorkerStatus.RETRYING
                await asyncio.sleep(5)  # Wait before retry
                
                # Try with fallback provider
                task.provider = self._get_fallback_provider(task.provider)
                self.task_queue.insert(0, task)  # High priority
            else:
                logger.error(f"[Worker {worker.id}] ❌ Scene {task.scene_number} v{task.version} failed after {task.max_retries} retries")
                task.success = False
                worker.status = WorkerStatus.ERROR
        
        finally:
            # Cleanup
            if worker.id in self.active_tasks:
                del self.active_tasks[worker.id]
            
            self.completed_tasks.append(task)
            
            # Reset worker
            worker.status = WorkerStatus.IDLE
            worker.current_scene = None
            worker.current_version = None
            worker.progress = 0.0
    
    def _get_fallback_provider(self, failed_provider: AIProvider) -> AIProvider:
        """Get fallback provider when current one fails"""
        # Fallback priority list
        fallbacks = {
            AIProvider.SORA_2: AIProvider.RUNWAY_GEN3,
            AIProvider.RUNWAY_GEN3: AIProvider.PIKA_15,
            AIProvider.RUNWAY_GEN3_TURBO: AIProvider.HAIPER,
            AIProvider.PIKA_15: AIProvider.KLING,
            AIProvider.HAIPER: AIProvider.LUMA,
            AIProvider.KLING: AIProvider.RUNWAY_GEN3_TURBO,
            AIProvider.LUMA: AIProvider.HAIPER,
        }
        
        return fallbacks.get(failed_provider, AIProvider.RUNWAY_GEN3_TURBO)
    
    def get_worker_stats(self) -> Dict[str, Any]:
        """Get current worker pool statistics"""
        total_workers = len(self.workers)
        idle = sum(1 for w in self.workers.values() if w.status == WorkerStatus.IDLE)
        generating = sum(1 for w in self.workers.values() if w.status == WorkerStatus.GENERATING)
        error = sum(1 for w in self.workers.values() if w.status == WorkerStatus.ERROR)
        
        total_success = sum(w.success_count for w in self.workers.values())
        total_errors = sum(w.error_count for w in self.workers.values())
        
        return {
            "total_workers": total_workers,
            "idle": idle,
            "generating": generating,
            "error": error,
            "queue_size": len(self.task_queue),
            "active_tasks": len(self.active_tasks),
            "completed_tasks": len(self.completed_tasks),
            "total_success": total_success,
            "total_errors": total_errors,
            "success_rate": (total_success / (total_success + total_errors) * 100) if (total_success + total_errors) > 0 else 0
        }
    
    def get_worker_details(self) -> List[Dict[str, Any]]:
        """Get detailed info for all workers"""
        return [
            {
                "id": w.id,
                "provider": w.provider,
                "status": w.status,
                "current_scene": w.current_scene,
                "current_version": w.current_version,
                "progress": w.progress,
                "success_count": w.success_count,
                "error_count": w.error_count
            }
            for w in self.workers.values()
        ]


