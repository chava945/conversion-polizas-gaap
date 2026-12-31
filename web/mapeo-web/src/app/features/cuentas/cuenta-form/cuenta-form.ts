import { Component,inject, output, signal } from '@angular/core';
import { FormBuilder,
  ReactiveFormsModule,
  Validators,} from '@angular/forms';
import { AsyncPipe} from '@angular/common';
import { Catalogos } from '../../../core/catalogos';
import { Cuentas } from '../../../core/cuentas';
import { CrearCuenta } from '../../../../models/cuenta-crear';
@Component({
  selector: 'app-cuenta-form',
  imports: [AsyncPipe,ReactiveFormsModule],
  templateUrl: './cuenta-form.html',
  styleUrl: './cuenta-form.css',
})
export class CuentaForm {
  private catalogos = inject(Catalogos);
  estadosF$ = this.catalogos.getEstadoFinanciero();
  monedas$ = this.catalogos.getMonedas();
  naturaleza$ = this.catalogos.getNaturaleza();
  reglaMapping$ = this.catalogos.getReglaMapping();
  tipoCuenta$ = this.catalogos.getTipoCuenta();
  tipoMapping$ = this.catalogos.getTipoMapping();
  nivelJerarquico$ = this.catalogos.getNivelJerarquico();

  private fb = inject(FormBuilder);
  form = this.fb.group({
    cuenta_mx: this.fb.nonNullable.control('', [
      Validators.required,
      Validators.maxLength(30),
    ]),
    descripcion_mx: this.fb.nonNullable.control('', [
      Validators.required,
      Validators.maxLength(200),
    ]),
    nivel_jerarquico_id: this.fb.control<number | null>(null),
    estado_financiero_id: this.fb.control<number | null>(null),
    naturaleza_id: this.fb.control<number | null>(null),
    tipo_cuenta_id: this.fb.control<number | null>(null),
    moneda_id: this.fb.control<number | null>(null),

    centro_costo: this.fb.control<string | null>(null, Validators.maxLength(50)),
    codigo_agrupador_sat: this.fb.control<string | null>(null, Validators.maxLength(50)),
    cuenta_corporativa: this.fb.control<string | null>(null, Validators.maxLength(50)),
    descripcion_corporativa: this.fb.control<string | null>(null, Validators.maxLength(200)),
    clasificacion_corporativo: this.fb.control<string | null>(null, Validators.maxLength(200)),
    tipo_mapping_id: this.fb.control<number | null>(null),
    regla_mapping_id: this.fb.control<number | null>(null),
    gaap_corporativo: this.fb.control<string | null>(null, Validators.maxLength(200)),
    diferencia_contable: this.fb.control<string | null>(null, Validators.maxLength(500)),
    codigo_diferencia: this.fb.control<string | null>(null, Validators.maxLength(50)),

    ajuste_requerido: this.fb.nonNullable.control(false),
    cuenta_ajuste: this.fb.control<string | null>(null, Validators.maxLength(50)),
    regla_fx: this.fb.control<string | null>(null, Validators.maxLength(200)),
  });

  private cuentas = inject(Cuentas);
  mensaje = signal<string | null>(null);
  guardada = output<void>();

  guardar() {
    if (this.form.invalid) return;
    
    this.cuentas.crearCuenta(this.form.getRawValue()).subscribe({
      next: () => {
        this.mensaje.set(null);
        this.form.reset();
        this.guardada.emit();
      },
      error: (e) => {
        const detalle = e.error?.detail;
        this.mensaje.set(
          typeof detalle === 'string' ? detalle : 'Revisa los datos del formulario'
        );
      },
    });
  }
}
