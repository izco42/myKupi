import api from "./axios";

export const createTicket = async (folio: string, total: number, phone: string) => {
  try {
    const response = await api.post("/tickets/ticket/manual", { folio, total, phone });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export const deleteTicket = async (phone: string, folio: string) => {
  try {
    const response = await api.delete("/tickets/ticket", { params: { phone, folio } });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export const getAllTickets = async () => {
    try {
        const response = await api.get("/tickets/tickets");
        return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}


export const getTicket = async (phone: string, folio: string) => {
    try {
        const response = await api.post("/tickets/ticket-q", { phone, folio} );
        return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}


