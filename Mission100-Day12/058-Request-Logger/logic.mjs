export function logEntry(method,path,status,start,end) {
  return {method,path,status,durationMs:Math.max(0,end-start)};
}

