export interface CuentaLista {
  id: number;
  cuenta_mx: string;
  descripcion_mx: string;
  nivel_jerarquico?: string | null;
  estado_financiero: string | null;
  naturaleza: string | null;
  tipo_cuenta: string | null;
  moneda: string | null;
  centro_costo: string | null;
  codigo_agrupador_sat: string | null;
  cuenta_corporativa: string | null;
  descripcion_corporativa: string | null;
  clasificacion_corporativo: string | null;
  tipo_mapping: string | null;
  regla_mapping: string | null;
  gaap_corporativo: string | null;
  diferencia_contable: string | null;
  codigo_diferencia: string | null;
  ajuste_requerido: boolean;
  cuenta_ajuste: string | null;
  regla_fx: string | null;
  creado_en: string;
}