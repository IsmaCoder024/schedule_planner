//type alias

type TaskStatus  = "pending" | "in-progress" | "completed" ;

type Priority = "low" | "medium" | "high" ;

type Task = {
    readonly id : number,
    title : string,
    description : string,
    status : TaskStatus,
    priority : Priority,
    createdAt : string

}

type Tasklist = Task[];

