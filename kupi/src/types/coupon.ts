
export interface Coupon {
    id: number;
    code: string;
    phone: string;
    expiration_date: string; // ISO date string
    percentage_off: number;
    is_valid: boolean;
    created_at: string; // ISO date string
    updated_at: string; // ISO date string
    incentive_percentage: number;
    used_at: string | null; // ISO date string or null
    amount: number | null;
}