"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import * as z from "zod";
import { useForm } from "react-hook-form";
import { addPlayerToEvent } from "@/app/lib/api";
import { useRouter } from "next/navigation";

const CreatePlayerFormSchema = z.object({
  name: z
    .string()
    .min(1, { message: "Name is required" })
    .max(50, { message: "Name must be less than 50 characters" }),
});

type Props = {
  id: string;
};

const CreatePlayerForm = ({ id }: Props) => {
  const router = useRouter();
  const {
    register,
    handleSubmit,
    reset,
    setError,
    formState: { errors, isSubmitting },
  } = useForm({ resolver: zodResolver(CreatePlayerFormSchema) });

  const onSubmit = (data: { name: string }) => {
    addPlayerToEvent(id, {
      name: data.name.trim(),
    })
      .then(() => {
        reset();
        router.push(`/events/${id}`);
        router.refresh();
      })
      .catch((error) => {
        console.error("Error adding player:", error);
        setError("root", {
          type: "manual",
          message:
            "An error occurred while adding the player. Please try again.",
        });
      });
  };

  return (
    <form
      onSubmit={handleSubmit(onSubmit)}
      className="flex w-full max-w-md flex-col gap-6 rounded-2xl border border-slate-200 bg-white p-6 shadow-lg sm:p-8"
    >
      <header className="flex flex-col gap-2">
        <h1 className="text-2xl font-bold tracking-tight text-slate-900">
          Add a player
        </h1>
        <p className="text-sm text-slate-600">
          Enter the player&apos;s name to add them to your roster.
        </p>
      </header>
      <div className="flex flex-col gap-2">
        <label
          htmlFor="firstName"
          className="text-sm font-medium text-slate-700"
        >
          First name
        </label>
        <input
          id="firstName"
          autoComplete="given-name"
          {...register("name")}
          aria-invalid={!!errors.name}
          aria-describedby={errors.name ? "name-error" : undefined}
          className="rounded-lg border border-slate-300 px-3 py-2.5 text-slate-900 outline-none transition placeholder:text-slate-400 focus:border-blue-600 focus:ring-2 focus:ring-blue-600/20"
          placeholder="e.g. Alex"
        />
        {errors.name && (
          <p id="name-error" role="alert" className="text-sm text-red-600">
            {errors.name.message}
          </p>
        )}
      </div>
      <button
        type="submit"
        disabled={isSubmitting}
        className="rounded-lg bg-blue-700 px-4 py-3 font-semibold text-white transition-colors hover:bg-blue-800 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-700 focus-visible:ring-offset-2"
      >
        {isSubmitting ? "Adding..." : "Add Player"}
      </button>
    </form>
  );
};

export default CreatePlayerForm;
