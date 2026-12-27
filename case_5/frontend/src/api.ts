export type Receipt = {
  shop: string;
  day: string;
  total: number;
  items: { name: string; price: number }[];
};

const API = "http://localhost:8000";

async function send(path: string, options: RequestInit) {
  const reply = await fetch(`${API}/api/${path}`, { method: "POST", ...options });
  if (!reply.ok) throw new Error(`The server said ${reply.status}`);
  return reply.json();
}

const json = (data: object) => ({
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(data),
});

export const readPhoto = (form: FormData): Promise<Receipt> => send("read", { body: form });
export const saveReceipt = (receipt: Receipt): Promise<Receipt> => send("receipts", json(receipt));
export const askQuestion = (text: string): Promise<{ answer: string }> => send("ask", json({ text }));
