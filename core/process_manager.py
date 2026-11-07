"""
Process manager for Ultra Security — background execution and job tracking
for long-running tools (nmap, hydra, etc).
"""

import logging
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional

logger = logging.getLogger(__name__)


class ProcessManager:
    """Manage background tool execution with job tracking"""

    def __init__(self, max_workers: int = 4):
        self._executor = ThreadPoolExecutor(max_workers=max_workers)
        self._jobs: Dict[str, Dict[str, Any]] = {}
        self._lock = threading.Lock()

    def submit(self, tool_name: str, run_fn: Callable[[], Dict[str, Any]],
               parameters: Optional[Dict[str, Any]] = None) -> str:
        """Submit a tool for background execution"""
        job_id = str(uuid.uuid4())
        with self._lock:
            self._jobs[job_id] = {
                "status": "running",
                "tool": tool_name,
                "parameters": parameters or {},
                "result": None,
                "error": None,
                "submitted_at": datetime.utcnow().isoformat(),
                "started_at": None,
                "completed_at": None,
            }

        def _wrapped():
            start_time = datetime.utcnow()
            with self._lock:
                self._jobs[job_id]["started_at"] = start_time.isoformat()

            try:
                result = run_fn()
                with self._lock:
                    self._jobs[job_id]["status"] = "completed"
                    self._jobs[job_id]["result"] = result
                    self._jobs[job_id]["completed_at"] = datetime.utcnow().isoformat()
            except Exception as e:
                logger.error(f"Background job {job_id} failed: {e}")
                with self._lock:
                    self._jobs[job_id]["status"] = "failed"
                    self._jobs[job_id]["error"] = str(e)
                    self._jobs[job_id]["completed_at"] = datetime.utcnow().isoformat()

        self._executor.submit(_wrapped)
        logger.info(f"Submitted background job {job_id} for tool {tool_name}")
        return job_id

    def status(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific job"""
        with self._lock:
            return self._jobs.get(job_id)

    def list_jobs(self, status_filter: Optional[str] = None) -> Dict[str, Any]:
        """List all jobs, optionally filtered by status"""
        with self._lock:
            if status_filter:
                filtered = {
                    jid: {
                        "status": j["status"],
                        "tool": j["tool"],
                        "submitted_at": j["submitted_at"],
                    }
                    for jid, j in self._jobs.items()
                    if j["status"] == status_filter
                }
                return filtered
            return {
                jid: {
                    "status": j["status"],
                    "tool": j["tool"],
                    "submitted_at": j["submitted_at"],
                }
                for jid, j in self._jobs.items()
            }

    def terminate(self, job_id: str) -> bool:
        """Attempt to terminate a running job (note: actual termination depends on tool support)"""
        with self._lock:
            job = self._jobs.get(job_id)
            if not job:
                return False
            if job["status"] != "running":
                return False

            # Mark as cancelled - actual process termination would require
            # storing PIDs, which is a future enhancement
            job["status"] = "cancelled"
            job["completed_at"] = datetime.utcnow().isoformat()
            logger.warning(f"Job {job_id} marked as cancelled (actual termination not yet implemented)")
            return True

    def cleanup_old_jobs(self, max_age_hours: int = 24) -> int:
        """Remove completed jobs older than max_age_hours"""
        cutoff = datetime.utcnow().timestamp() - (max_age_hours * 3600)
        removed = 0

        with self._lock:
            to_remove = []
            for jid, job in self._jobs.items():
                if job["status"] in ["completed", "failed", "cancelled"]:
                    completed_at = job.get("completed_at")
                    if completed_at:
                        try:
                            if datetime.fromisoformat(completed_at).timestamp() < cutoff:
                                to_remove.append(jid)
                        except:
                            pass

            for jid in to_remove:
                del self._jobs[jid]
                removed += 1

        if removed > 0:
            logger.info(f"Cleaned up {removed} old jobs")
        return removed
