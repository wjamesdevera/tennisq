import { NextResponse } from "next/server";

export async function POST(
  request: Request,
  { params }: { params: Promise<{ eventId: string }> },
) {
  let body;

  try {
    body = await request.json();
  } catch {
    return NextResponse.json({ message: "Invalid JSON body" }, { status: 400 });
  }

  const backendUrl = process.env.BACKEND_API_URL;
  if (!backendUrl) {
    console.error("BACKEND_API_URL is not configured");
    return NextResponse.json(
      { message: "Backend API URL is not configured" },
      { status: 500 },
    );
  }

  try {
    const { eventId } = await params;
    const res = await fetch(
      `${backendUrl.replace(/\/$/, "")}/v1/events/${eventId}/players`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(body),
      },
    );

    const data = await res.json().catch(() => null);

    if (!res.ok) {
      return NextResponse.json(
        {
          message:
            data?.message || data?.detail || "Failed to add player to event",
        },
        { status: res.status },
      );
    }

    return NextResponse.json(data, { status: 201 });
  } catch (error) {
    console.error("Failed to contact backend", error);
    return NextResponse.json(
      { message: "Unable to contact backend API" },
      { status: 502 },
    );
  }
}
