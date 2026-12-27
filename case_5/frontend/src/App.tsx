import { useMutation } from "@tanstack/react-query";
import { askQuestion, readPhoto, saveReceipt } from "./api";

const title = "font-title text-2xl";
const button = "min-h-11 rounded-md bg-ink px-5 font-medium text-white hover:bg-grey disabled:bg-mist disabled:text-ink";
const input = "block min-h-11 w-full rounded-md border border-mist p-2.5 focus:border-ink";
const file = "file:mr-3 file:rounded file:bg-wash file:px-3 file:py-1 file:font-medium";
const row = "flex justify-between border-b border-mist py-2.5";
const rupiah = (amount: number) => `Rp ${amount.toLocaleString("id-ID")}`;

function Upload() {
  const read = useMutation({ mutationFn: readPhoto });
  const save = useMutation({ mutationFn: saveReceipt, onSuccess: () => read.reset() });
  const receipt = read.data;

  return (
    <section>
      <h2 className={title}>Add a receipt</h2>
      <form action={(form) => read.mutate(form)} className="mt-5 space-y-3">
        <label htmlFor="photo" className="text-grey">Photo or screenshot</label>
        <input id="photo" name="photo" type="file" accept="image/*" required className={`${input} ${file}`} />
        <button disabled={read.isPending} className={button}>{read.isPending ? "Reading..." : "Read receipt"}</button>
      </form>

      {receipt && (
        <div className="mt-10">
          <p className="font-semibold">{receipt.shop}</p>
          <p className="text-grey">{receipt.day}</p>
          <ul className="mt-3 border-t border-ink">
            {receipt.items.map((item, i) => (
              <li key={i} className={row}><span>{item.name}</span><span>{rupiah(item.price)}</span></li>
            ))}
          </ul>
          <p className="flex justify-between py-3 font-semibold"><span>Paid</span><span>{rupiah(receipt.total)}</span></p>
          <button onClick={() => save.mutate(receipt)} disabled={save.isPending} className={button}>Save receipt</button>
        </div>
      )}
      <p role="status" className="mt-4">{read.error?.message ?? save.error?.message ?? (save.isSuccess && !receipt && "Receipt saved.")}</p>
    </section>
  );
}

function Ask() {
  const ask = useMutation({ mutationFn: askQuestion });

  return (
    <section>
      <h2 className={title}>Ask about your food</h2>
      <form action={(form) => ask.mutate(String(form.get("question")))} className="mt-5 space-y-3">
        <label htmlFor="question" className="text-grey">Your question</label>
        <input id="question" name="question" required placeholder="What food did I buy yesterday?" className={input} />
        <button disabled={ask.isPending} className={button}>{ask.isPending ? "Thinking..." : "Ask"}</button>
      </form>
      {ask.variables && <p className="mt-10 text-grey">{ask.variables}</p>}
      <p role="status" className="mt-2 max-w-prose text-lg whitespace-pre-line">{ask.error?.message ?? ask.data?.answer}</p>
    </section>
  );
}

export default function App() {
  return (
    <main className="px-6 py-10 font-sans text-ink md:px-16 md:py-14">
      <h1 className="font-title text-4xl md:text-5xl">My food receipts</h1>
      <div className="mt-12 grid gap-16 md:grid-cols-[24rem_minmax(0,36rem)] md:gap-24">
        <Upload />
        <Ask />
      </div>
    </main>
  );
}
