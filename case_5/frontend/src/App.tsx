import { useMutation } from "@tanstack/react-query";
import { askQuestion, readPhoto, saveReceipt } from "./api";

const card = "space-y-4 rounded-xl border border-neutral-200 bg-white p-6";
const button = "min-h-12 rounded-lg bg-orange-700 px-5 font-medium text-white hover:bg-orange-800 disabled:opacity-60";
const input = "block min-h-12 w-full rounded-lg border border-neutral-500 p-3";
const rupiah = (amount: number) => `Rp ${amount.toLocaleString("id-ID")}`;

function Upload() {
  const read = useMutation({ mutationFn: readPhoto });
  const save = useMutation({ mutationFn: saveReceipt, onSuccess: () => read.reset() });
  const receipt = read.data;

  return (
    <section className={card}>
      <h2 className="text-lg font-semibold">1. Upload a receipt</h2>
      <form action={(form) => read.mutate(form)} className="space-y-3">
        <label htmlFor="photo">Photo or screenshot</label>
        <input id="photo" name="photo" type="file" accept="image/*" required className={input} />
        <button disabled={read.isPending} className={button}>{read.isPending ? "Reading..." : "Read it"}</button>
      </form>

      {receipt && (
        <div className="space-y-3 border-t border-neutral-200 pt-4">
          <p><b>{receipt.shop}</b>, {receipt.day}</p>
          <ul>
            {receipt.items.map((item, i) => (
              <li key={i} className="flex justify-between"><span>{item.name}</span><span>{rupiah(item.price)}</span></li>
            ))}
          </ul>
          <p className="flex justify-between font-semibold"><span>Paid</span><span>{rupiah(receipt.total)}</span></p>
          <button onClick={() => save.mutate(receipt)} disabled={save.isPending} className={button}>Save</button>
        </div>
      )}
      <p role="status">{read.error?.message ?? save.error?.message ?? (save.isSuccess && !receipt && "Saved")}</p>
    </section>
  );
}

function Ask() {
  const ask = useMutation({ mutationFn: askQuestion });

  return (
    <section className={card}>
      <h2 className="text-lg font-semibold">2. Ask about your food</h2>
      <form action={(form) => ask.mutate(String(form.get("question")))} className="space-y-3">
        <label htmlFor="question">Your question</label>
        <input id="question" name="question" required placeholder="What food did I buy yesterday?" className={input} />
        <button disabled={ask.isPending} className={button}>{ask.isPending ? "Thinking..." : "Ask"}</button>
      </form>
      {ask.variables && <p className="text-neutral-600">{ask.variables}</p>}
      <p role="status" className="whitespace-pre-line">{ask.error?.message ?? ask.data?.answer}</p>
    </section>
  );
}

export default function App() {
  return (
    <main className="mx-auto min-h-dvh max-w-xl space-y-6 p-6 text-neutral-900">
      <h1 className="text-3xl font-bold">My food receipts</h1>
      <Upload />
      <Ask />
    </main>
  );
}
