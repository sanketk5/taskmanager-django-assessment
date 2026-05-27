class TaskService:

    @staticmethod
    def complete(task):

        task.mark_complete()

        return task
