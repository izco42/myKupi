export interface RevenueMetric {
    id: number;
    phone: string;
    cluster: number;
    ticket_base_promedio: number;
    gasto_real: number;
    diferencia: number;
    fN: number;
    periodo_inicio: string; // ISO date string
    periodo_fin: string; // ISO date string
    created_at: string; // ISO date string
}