export interface CrearCuenta {
    cuenta_mx: string
    descripcion_mx: string

    nivel_jerarquico_id: number | null
    estado_financiero_id: number | null
    naturaleza_id: number | null
    tipo_cuenta_id: number | null
    moneda_id: number | null

    centro_costo: string | null
    codigo_agrupador_sat: string | null
    cuenta_corporativa: string | null
    descripcion_corporativa: string | null
    clasificacion_corporativo: string | null
    tipo_mapping_id: number | null
    regla_mapping_id: number | null
    gaap_corporativo: string | null
    diferencia_contable: string | null
    codigo_diferencia: string | null

    ajuste_requerido: boolean
    cuenta_ajuste: string | null
    regla_fx: string | null
}