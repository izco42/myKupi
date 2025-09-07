import api from "./axios";

export const createTicket = async (folio: string, total: number, customer_code: string) => {
  try {
    const response = await api.post("/tickets/ticket/manual", { folio, total, customer_code });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export const deleteTicket = async (customer_code: string, folio: string) => {
  try {
    const response = await api.delete("/tickets/ticket", { params: { customer_code, folio } });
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

export const getTicket = async (customer_code: string, folio: string) => {
    try {
        const response = await api.post("/tickets/ticket-q", { customer_code, folio} );
        return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}


