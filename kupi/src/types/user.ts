export interface User {
  customer_code: string;
  full_name: string;
  is_active: boolean;
  created_at?: string;
  telegram_id?: string | null;
}
