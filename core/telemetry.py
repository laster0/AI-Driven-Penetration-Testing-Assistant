"""
Telemetry tracking for Ultra Security — execution metrics, success rates,
and error history.
"""

import logging
import threading
from collections import deque
from datetime import datetime
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False


class Telemetry:
    """Track execution metrics and system health"""

    def __init__(self, max_errors: int = 10):
        self._lock = threading.Lock()
        self.commands_executed = 0
        self.successful = 0
        self.failed = 0
        self.total_time = 0.0
        self.last_errors: deque = deque(maxlen=max_errors)
        self._start_time = datetime.now()

    def record_execution(self, success: bool, duration: float,
                        tool: str = "", error: str = "", execution_id: str = ""):
        """Record a tool execution for telemetry"""
        with self._lock:
            self.commands_executed += 1
            self.total_time += duration
            if success:
                self.successful += 1
            else:
                self.failed += 1
                if error:
                    error_record = {
                        "tool": tool,
                        "error": error,
                        "timestamp": datetime.utcnow().isoformat(),
                        "execution_id": execution_id,
                    }
                    self.last_errors.append(error_record)

    def snapshot(self) -> Dict[str, Any]:
        """Get current telemetry snapshot"""
        with self._lock:
            success_rate = (self.successful / self.commands_executed * 100) if self.commands_executed else 0.0
            avg_time = (self.total_time / self.commands_executed) if self.commands_executed else 0.0
            uptime = (datetime.now() - self._start_time).total_seconds()

            metrics = {}
            if PSUTIL_AVAILABLE:
                try:
                    metrics = {
                        "cpu_percent": psutil.cpu_percent(),
                        "memory_percent": psutil.virtual_memory().percent,
                        "disk_percent": psutil.disk_usage("/").percent,
                    }
                except Exception as e:
                    logger.warning(f"Failed to get system metrics: {e}")
                    metrics = {"error": str(e)}

            return {
                "commands_executed": self.commands_executed,
                "successful_executions": self.successful,
                "failed_executions": self.failed,
                "success_rate": round(success_rate, 2),
                "average_execution_time": round(avg_time, 3),
                "total_execution_time": round(self.total_time, 3),
                "uptime_seconds": round(uptime, 2),
                "system_metrics": metrics,
                "last_errors": list(self.last_errors),
            }
