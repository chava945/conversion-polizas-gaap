import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { CuentaLista } from '../../models/cuenta-lista'
import { CrearCuenta } from '../../models/cuenta-crear';
@Injectable({ providedIn: 'root' })
export class Cuentas {
  private http = inject(HttpClient);
  private baseUrl = environment.apiUrl + '/CuentaMapeo';

  getCuentas() {
    return this.http.get<CuentaLista[]>(this.baseUrl + '/getCuentas/');
  }
  crearCuenta(datos: CrearCuenta){
    return this.http.post(this.baseUrl+'/setCuentaMapeo/', datos)
  }
}
