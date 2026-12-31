import { Component, inject,signal } from '@angular/core';
import { Cuentas } from '../../../core/cuentas';       // ajusta la ruta si la tuya difiere
import { CuentaLista } from '../../../../models/cuenta-lista';
@Component({
  selector: 'app-cuentas-lista',
  imports: [],                                // 2: la lista del componente
  templateUrl: './cuentas-lista.html',
  styleUrl: './cuentas-lista.css',
})
export class CuentasLista {
 
  private servicio = inject(Cuentas);
  cuentas = signal<CuentaLista[]>([]);

  constructor() {
    this.cargar();
  }

  cargar() {
    this.servicio.getCuentas().subscribe(datos => this.cuentas.set(datos));
  }
}