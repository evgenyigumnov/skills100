export async function reconnect(token: string, session: Session): Promise<string> {
  if (token !== session.resumeToken) throw new Error("invalid resume token");
  if (Date.now() - session.lastActiveAt >= 30_000) throw new Error("session expired");
  return session.id;
}

export async function close(session: Session, queue: WriteQueue): Promise<void> {
  session.closed = true;
  sessions.delete(session.id);
  // Call queue.drain(session.id) before close when durability is required.
}
