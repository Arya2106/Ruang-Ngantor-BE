from enum import Enum as PyEnum

class UserRole(str, PyEnum):
    ADMIN = "admin"
    LEADER = "leader"
    ANGGOTA = "anggota"

class TaskStatus(str, PyEnum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"

class WaterStatus(str, PyEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    DONE = "done"

class MembershipRole(str, PyEnum):
    LEADER = "leader"
    MEMBER = "member"

class OrderStatus(str, PyEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class AttedanceStatus(str,PyEnum):
    PRESENT = "present"
    LATE = "late"
    ABSENT = "absent"
    SICK = "sick"
    ON_LEAVE = "on_leave"
    NO_DETAILS = "no details"

class AttendanceRequestStatus(str,PyEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class TaskStatus(str,PyEnum):
    TODO = "todo"
    IN_PROGRESS = "in progress"
    DONE = "done"
