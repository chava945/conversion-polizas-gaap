import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { AsyncPipe} from '@angular/common';
import { CuentasLista } from './features/cuentas/cuentas-lista/cuentas-lista';
import { ReactiveFormsModule } from '@angular/forms';
import { CuentaForm } from './features/cuentas/cuenta-form/cuenta-form';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet,AsyncPipe,CuentasLista, CuentaForm,ReactiveFormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {

}
