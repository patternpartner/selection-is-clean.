for(const k of ['TASK_ASK','TASK_ASKB','TASK_ASKEV']) if(process.env[k]!==undefined)globalThis['__'+k]=+process.env[k];
