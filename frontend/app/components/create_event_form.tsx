"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import Button from "@mui/material/Button";
import TextField from "@mui/material/TextField";
import { Controller, useForm } from "react-hook-form";
import { DatePicker } from "@mui/x-date-pickers/DatePicker";
import { LocalizationProvider } from "@mui/x-date-pickers/LocalizationProvider";
import * as z from "zod";
import { AdapterDayjs } from "@mui/x-date-pickers/AdapterDayjs";
import dayjs from "dayjs";
import { createEvent } from "../lib/api";
import { useRouter } from "next/navigation";
import type { CreateEvent } from "../schemas/event";

const CreateEventFormSchema = z.object({
  name: z.string().min(1, { message: "Title is required" }),
  description: z.string().optional(),
  date: z
    .string()
    .min(1, { message: "Date is required" })
    .refine((value) => dayjs(value).isValid(), { message: "Date is required" })
    .transform((value) => dayjs(value).format("YYYY-MM-DD")),
});

type CreateEventFormInput = z.input<typeof CreateEventFormSchema>;

const CreateEventForm: React.FC = () => {
  const router = useRouter();
  async function onSubmit(data: CreateEvent) {
    try {
      const newEvent = await createEvent(data);
      router.push(`/events/${newEvent.id}`);
    } catch (error) {
      console.error("Failed to create event:", error);
    }
  }

  const {
    register,
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<CreateEventFormInput, undefined, CreateEvent>({
    resolver: zodResolver(CreateEventFormSchema),
  });
  return (
    <LocalizationProvider dateAdapter={AdapterDayjs}>
      <form
        onSubmit={handleSubmit(onSubmit)}
        className="flex flex-col gap-4 p-2 max-w-md mx-auto"
      >
        <TextField
          label="Title"
          {...register("name")}
          error={!!errors.name}
          helperText={errors.name?.message}
        />
        <TextField
          label="Description"
          {...register("description")}
          error={!!errors.description}
          helperText={errors.description?.message}
        />

        <Controller
          name="date"
          control={control}
          render={({ field }) => (
            <DatePicker
              label="Date"
              value={field.value ? dayjs(field.value) : null}
              onChange={(newValue) => {
                field.onChange(newValue ? newValue.format("YYYY-MM-DD") : "");
              }}
            />
          )}
        />
        {errors?.date && <p>{errors.date.message}</p>}

        <Button variant="contained" type="submit">
          Create Event
        </Button>
      </form>
    </LocalizationProvider>
  );
};

export default CreateEventForm;
